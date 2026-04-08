from typing import Self
from random import randint
from copy import deepcopy
from sys import stdout
from time import sleep


class llist:
    def __init__(self, *values, first=None, rest: Self = None):
        if first != None and rest != None:
            self.first, self.rest = first, rest
        elif len(values) == 0:
            self.rest = None
        else:
            first, *rest = values
            self.first, self.rest = first, llist(*rest)

    @property
    def isEmpty(self):
        return self.rest == None

    @property
    def size(self):
        if self.isEmpty:
            return 0
        return 1 + self.rest.size

    def __len__(self):
        return self.size

    def __getitem__(self, key: int | slice):
        if isinstance(key, slice):
            return llist(
                *[
                    self[i]
                    for i in range(key.start or 0, key.stop or len(self), key.step or 1)
                ]
            )
        else:
            idx = key
            if idx < 0 or idx >= self.size:
                raise IndexError(
                    f"Invalid index '{idx}' for list of size '{self.size}'"
                )
            if idx == 0:
                return self.first
            return self.rest[idx - 1]

    def __setitem__(self, idx: int, value):
        if idx < 0 or idx >= self.size:
            raise IndexError(f"Invalid index '{idx}' for list of size '{self.size}'")
        if idx == 0:
            self.first = value
        else:
            self.rest[idx - 1] = value
        return value

    def __add__(self, other: Self):
        if other.isEmpty:
            return self
        return self.append(other.first) + other.rest

    def __eq__(self, other: Self | list):
        if not isinstance(other, llist | list):
            return NotImplemented
        return len(self) == len(other) and all(
            self[i] == other[i] for i in range(len(self))
        )

    def __str__(self):
        llistStr = "["
        for i in range(self.size):
            llistStr += str(self[i]) + ", "
        if not self.isEmpty:
            llistStr = llistStr[:-2]
        return llistStr + "]"

    def insert(self, idx, value):
        if idx < 0 or idx > self.size:
            raise IndexError(f"Invalid index '{idx} for list of size '{self.size}'")
        if idx == 0:
            if self.isEmpty:
                self.first, self.rest = value, llist()
            else:
                self.first, self.rest = value, llist(first=self.first, rest=self.rest)
        else:
            self.rest.insert(idx - 1, value)
        return self

    def append(self, value):
        self.insert(self.size, value)
        return self

    def swap(self, i, j):
        if i < 0 or j >= self.size or j < 0 or j >= self.size:
            raise IndexError(
                f"Invalid indexes '{i}', '{j}' for list of size '{self.size}'"
            )
        self[i], self[j] = self[j], self[i]
        return (self[j], self[i])


def validateIntInput(message="Opción: ", min: int = None, max: int = None):
    while True:
        try:
            intInput = int(input(message))
            if (min != None and intInput < min) or (max != None and intInput > max):
                raise Exception
            return intInput
        except:
            print("ERROR: Entrada inválida.")


def overwriteConsole(message="\033[H\033[2J\033[3J"):
    stdout.write(message)
    stdout.flush()


def updatePreviousArr(arr):
    global previousArr
    previousArr = deepcopy(arr)


def drawHistogram(arr):
    global previousArr

    size = len(arr)
    maxLength = max(arr)

    frame = ["╔" + "═" * (2 * (size + 1)) + "╗"]
    for row in range(maxLength, 0, -1):
        line = "║ "
        for val in arr:
            line += "▮ " if val >= row else "  "
        line += " ║"
        frame.append(line)
    frame.append("╚" + "═" * (2 * (size + 1)) + "╝")

    output = "\n".join(frame)

    overwriteConsole(output + "\n\033[J")

    sleep(speedIntervals[speedOpt])


def updateDisplay(arr, force=False):
    global previousArr
    if arr != previousArr or force:
        overwriteConsole("\033[H\033[3J")
        stdout.write(headerInfo)
        drawHistogram(arr)
    updatePreviousArr(arr)


def merge(arr, l, m, r):
    n1 = m - l + 1
    n2 = r - m

    L = arr[l : m + 1]
    R = arr[m + 1 : r + 1]

    i = j = 0
    k = l

    moves = 0

    def whenMove():
        nonlocal moves
        moves += 1
        updateDisplay(arr)

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
        whenMove()

    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1
        whenMove()
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1
        whenMove()

    return moves


def quickSort(arr, startIdx=0, globalArr=None):
    if len(arr) <= 1:
        return arr, 0
    globalArr = globalArr or arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    combined = left + mid + right

    for i, val in enumerate(combined):
        globalArr[startIdx + i] = val

    updateDisplay(globalArr)

    sortedLeft, leftMoves = quickSort(left, startIdx, globalArr)
    sortedRight, rightMoves = quickSort(
        right, startIdx + len(left) + len(mid), globalArr
    )

    return sortedLeft + mid + sortedRight, leftMoves + len(arr) + rightMoves


methodNames = {1: "Bubble", 2: "Selection", 3: "Insertion", 4: "Merge", 5: "Quick"}
speedIntervals = {1: 0.75, 2: 0.3, 3: 0.05}

previousArr = llist()
headerInfo = ""
speedOpt = 0


def main():
    print("=== MÉTODOS DE ORDENAMIENTO ===\n")

    while True:

        global previousArr, headerInfo, speedOpt

        overwriteConsole()

        print("¿Qué método de ordenamiento desea usar?\n")
        print(
            *[f"{num}. {name}" for num, name in methodNames.items()],
            sep="\n",
        )
        methodOpt = validateIntInput(min=1, max=5)

        print("\n¿Cuántos datos se desean ordenar? (1-100)")
        size = validateIntInput("Cantidad: ", 1, 100)

        print("\n¿Cuál será la velocidad de ordenamiento?")
        print("1. Lenta", "2. Media", "3. Rápida", sep="\n")
        speedOpt = validateIntInput(min=1, max=3)

        nums = llist(*[randint(1, 20) for _ in range(size)])

        i = 1 if methodOpt in [3, 4] else 0
        isOrdered = False
        moves = 0

        def setHeaderInfo():
            global headerInfo
            headerInfo = f"Método de ordenación: {methodNames[methodOpt]}\nEstatus: {'Ordenado    ' if isOrdered else 'Ordenando...'}\n"

        setHeaderInfo()
        overwriteConsole()
        updateDisplay(nums)

        while i < size and not isOrdered:

            previousArr = deepcopy(nums)

            match methodOpt:

                case 1:
                    isOrdered = True

                    for j in range(size - i - 1):
                        if nums[j] > nums[j + 1]:
                            nums.swap(j, j + 1)
                            isOrdered = False

                case 2:
                    remains = [nums[j] for j in range(i, size)]
                    remainsMin = min(remains)
                    minIterIdx = remains.index(remainsMin) + i

                    if remainsMin < nums[i]:
                        nums.swap(i, minIterIdx)

                case 3:
                    n = nums[i]
                    m = i - 1

                    while m >= 0 and nums[m] > n:
                        nums[m + 1] = nums[m]
                        m -= 1

                    nums[m + 1] = n

                case 4:
                    for left in range(0, size, i * 2):
                        mid = min(left + i - 1, size - 1)
                        right = min(left + (i * 2) - 1, size - 1)
                        if mid < right:
                            moves += merge(nums, left, mid, right)

                    i *= 2

                case 5:
                    nums, moves = quickSort(nums)
                    isOrdered = True

            if (methodOpt == 4 and i >= size) or i == size - 1:
                isOrdered = True
            if methodOpt not in [4, 5]:
                if nums != previousArr:
                    moves += 1
                i += 1

            setHeaderInfo()
            updateDisplay(nums)

        updateDisplay(nums, True)

        if methodOpt not in [4, 5] and moves > 0:
            moves -= 1
        print(f"\nTotal de movimientos: {moves}", end="\n\n")

        print("¿Qué desea hacer?")
        print("1. Volver a menú", "2. Salir", sep="\n")

        if validateIntInput(min=1, max=2) == 1:
            overwriteConsole()
        else:
            break


if __name__ == "__main__":
    main()
