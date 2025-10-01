def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        merge(arr, left_half, right_half)
    return arr

def merge(arr, left_half, right_half):
    i = j = k = 0

    # Mezcla los elementos de left_half y right_half en orden
    while i < len(left_half) and j < len(right_half):
        if left_half[i] < right_half[j]:
            arr[k] = left_half[i]
            i += 1
        else:
            arr[k] = right_half[j]
            j += 1
        k += 1

    # Copia los elementos restantes de left_half si hay
    while i < len(left_half):
        arr[k] = left_half[i]
        i += 1
        k += 1

    # Copia los elementos restantes de right_half si hay
    while j < len(right_half):
        arr[k] = right_half[j]
        j += 1
        k += 1

# Prueba
array = [7, 38, 27, 43, 3, 9, 82, 10]
sorted_arr = merge_sort(array)
print("Arreglo ordenado:", sorted_arr)
