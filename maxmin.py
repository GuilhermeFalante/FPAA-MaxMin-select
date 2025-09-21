def maxmin_select(arr, esq, dir):

    # Caso base: apenas um elemento
    if esq == dir:
        return arr[esq], arr[esq]

    # Caso base: dois elementos
    if dir == esq + 1:
        if arr[esq] < arr[dir]:
            return arr[esq], arr[dir]
        else:
            return arr[dir], arr[esq]

    # Divisão do problema
    mei = (esq + dir) // 2
    min1, max1 = maxmin_select(arr, esq, mei)
    min2, max2 = maxmin_select(arr, mei + 1, dir)

    # Combinação dos resultados
    return min(min1, min2), max(max1, max2)
