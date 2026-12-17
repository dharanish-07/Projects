def quick_sort(array):

    if len(array) <= 1:
        return array

    pivot = array[0]

    less = []
    equal = []
    greater = []

    for num in array:
        if num < pivot:
            less.append(num)
        elif num == pivot:
            equal.append(num)
        else:
            greater.append(num)

    return quick_sort(less) + equal + quick_sort(greater)
