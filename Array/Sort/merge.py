def merge_sort(input_list):
    if(len(input_list)) > 1:
        mid = len(input_list) // 2
        left_list = input_list[:mid]
        right_list = input_list[mid:]
        merge_sort(left_list)
        merge_sort(right_list)
        
        i = 0
        j = 0
        k = 0
        
        while i < len(left_list) and j < len(right_list):
            if left_list[i] < right_list[j]:
                input_list[k] = left_list[i]
                i+=1
            else:
                input_list[k] = right_list[j]
                j+=1
            k+=1
        while i< len(left_list):
            input_list[k] = left_list[i]
            i+=1
            k+=1
        while j< len(right_list):
            input_list[k] = right_list[j]
            j+=1
            k+=1

my_list = [10,3,5,2,7]
merge_sort(my_list)
print(my_list) 
                