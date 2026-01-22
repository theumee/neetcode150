def findMin(nums: List[int]) -> int:
        i = 0
        j = len(nums) - 1
        while i < j:
            m = int(i+(j-i)/2)
            if nums[m] < nums[i]:
                j = m
            elif nums[m] > nums[j]:
                i = m
            else:
                j -= 1

        return nums[i]
print(findMin([3,4,5,1,2]))