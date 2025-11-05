def selection_sort(nums):
    nums_len = len(nums)
    i=0
    while i<nums_len:
        j = i+1
        while j<nums_len:
            if(nums[i]> nums[j]):
                nums[i], nums[j] = nums[j], nums[i]
            j+=1
        i+=1
    print(nums)
    
selection_sort([5,3,2,4,4,1,3])