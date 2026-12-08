def quicksort(array):
    if len(array) <= 1:
        return array
    else: 
        privot = array[0]

        less = [i for i in array[1:] if i <= privot]

        greater = [ i for i in array[1:] if i > privot ]

        return quicksort(less) + [privot] + quicksort(greater)

print(quicksort([8,2,6,36,8,9]))


print(quicksort([68,2,6,36,8,9]))


print(quicksort([]))