def selection_sort(array):
    for i in range(len(array)):
        min_index=i
        for j in range(i+1,len(array)):
            if array[min_index]>array[j]:
                min_index=j
        if min_index!=i:
            array[min_index],array[i]=array[i],array[min_index]
    return array

selection_sort([33, 1, 89, 2, 67, 245])
