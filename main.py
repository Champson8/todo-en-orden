from random import randint
from copy import deepcopy
from sys import stdout
from time import sleep
from llist import llist
from sorting_methods import (
    bubbleSort,
    selectionSort,
    insertionSort,
    mergeSort,
    quickSort,
)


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


def updateDisplay(arr):
    overwriteConsole("\033[H\033[3J")
    stdout.write(headerInfo)
    drawHistogram(arr)


methodNames = {1: "Bubble", 2: "Selection", 3: "Insertion", 4: "Merge", 5: "Quick"}
speedIntervals = {1: 0.75, 2: 0.3, 3: 0.05}

headerInfo = ""
speedOpt = 0


def main():
    print("=== MÉTODOS DE ORDENAMIENTO ===\n")

    while True:

        global headerInfo, speedOpt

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

        isOrdered = False
        moves = 0

        def setHeaderInfo():
            global headerInfo
            headerInfo = f"Método de ordenación: {methodNames[methodOpt]}\nEstatus: {'Ordenado    ' if isOrdered else 'Ordenando...'}\n"

        setHeaderInfo()
        overwriteConsole()
        updateDisplay(nums)

        match methodOpt:
            case 1:
                sorter = bubbleSort(nums)
            case 2:
                sorter = selectionSort(nums)
            case 3:
                sorter = insertionSort(nums)
            case 4:
                sorter = mergeSort(nums)
            case 5:
                sorter = quickSort(nums)

        if methodOpt == 5:
            for moveIncrement in sorter:
                moves += moveIncrement

                setHeaderInfo()
                updateDisplay(nums)
        else:
            for currMoves, isCurrentlyOrdered in sorter:
                moves = currMoves

                setHeaderInfo()
                updateDisplay(nums)

                if isCurrentlyOrdered:
                    break

        isOrdered = True
        setHeaderInfo()
        updateDisplay(nums)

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
