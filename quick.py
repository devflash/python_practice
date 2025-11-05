def sort(arr, low, high):
    pivot = arr[low]
    i = low
    j = high
    while(i<j):
        while(arr[i]<=pivot and i<j):
            i=i+1
        while(arr[j]>pivot and j>=i):
            j=j-1
        if(i<j):
            arr[j], arr[i] = arr[i], arr[j]
    arr[low], arr[j] = arr[j], arr[low]
    return j
    
        
    
def quick(arr, low, high):
    if(low<high):
        pivot =  sort(arr, low, high)
        quick(arr, low, pivot-1)
        quick(arr, pivot+1, high)
    
def quick_sort(arr):
    quick(arr, 0, len(arr)-1)
    print(arr)
quick_sort([9,3,4,5])