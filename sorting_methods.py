from copy import deepcopy


def bubbleSort(arr):
    size = len(arr)
    moves = 0
    for i in range(size):
        isOrdered = True
        previousArr = deepcopy(arr)

        for j in range(size - i - 1):
            if arr[j] > arr[j + 1]:
                arr.swap(j, j + 1)
                isOrdered = False

        if arr != previousArr:
            moves += 1

        yield moves, isOrdered

        if isOrdered:
            break


def selectionSort(arr):
    size = len(arr)
    moves = 0
    for i in range(size):
        previousArr = deepcopy(arr)

        remains = [arr[j] for j in range(i, size)]
        remainsMin = min(remains)
        minIterIdx = remains.index(remainsMin) + i

        if remainsMin < arr[i]:
            arr.swap(i, minIterIdx)

        if arr != previousArr:
            moves += 1

        yield moves, False


def insertionSort(arr):
    size = len(arr)
    moves = 0
    for i in range(1, size):
        previousArr = deepcopy(arr)

        n = arr[i]
        m = i - 1

        while m >= 0 and arr[m] > n:
            arr[m + 1] = arr[m]
            m -= 1

        arr[m + 1] = n

        if arr != previousArr:
            moves += 1

        yield moves, False


def merge(arr, l, m, r):
    n1 = m - l + 1
    n2 = r - m

    L = arr[l : m + 1]
    R = arr[m + 1 : r + 1]

    i = j = 0
    k = l

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
        yield

    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1
        yield
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1
        yield


def mergeSort(arr):
    size = len(arr)
    moves = 0
    i = 1
    while i < size:
        previousArr = deepcopy(arr)

        for left in range(0, size, i * 2):
            mid = min(left + i - 1, size - 1)
            right = min(left + (i * 2) - 1, size - 1)
            if mid < right:
                for _ in merge(arr, left, mid, right):
                    moves += 1
                    yield moves, False

        i *= 2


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

    yield len(arr)

    sortedLeft = yield from quickSort(left, startIdx, globalArr)
    newStartIdx = startIdx + len(left) + len(mid)
    sortedRight = yield from quickSort(right, newStartIdx, globalArr)

    return sortedLeft + mid + sortedRight
