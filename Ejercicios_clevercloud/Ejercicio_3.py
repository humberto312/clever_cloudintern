def integerSort(inputArray):
    arr = inputArray[:]
    n = len(arr)

    for i in range(n):
        minimo = i

        for j in range(i + 1, n):
            if arr[j] < arr[minimo]:
                minimo = j

        arr[i], arr[minimo] = arr[minimo], arr[i]

    return arr

desordenados = input("Ingrese una lista de números separados por espacios: ")
inputArray = [int(x) for x in desordenados.split()]

resultado = integerSort(inputArray)

print("Lista original:", inputArray)
print("Lista ordenada:", resultado)
