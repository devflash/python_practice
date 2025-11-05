def bubble_sort(nums):
    nums_len = len(nums)
    i=0
    while i<nums_len:
        j=0
        while j<nums_len-1:
            if(nums[j]>nums[j+1]):
                nums[j], nums[j+1] = nums[j+1], nums[j]
            j = j + 1
        i = i + 1
    print(nums)
        
bubble_sort([6,4,5,3,2,3,4])