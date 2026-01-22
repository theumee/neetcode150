def twoSum(nums: List[int], target: int) -> List[int]:
    map = {}
    for i,n in enumerate(nums):
        diff = target - n
        if diff in map:
            return [map[diff], i]
        map[n] = i
    return []

print(twoSum([2,7,11,15], 9))
