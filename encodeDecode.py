def hasDuplicate(self, nums: List[int]) -> bool:
        map = Counter(nums)
        for key,val in map.items():
            if val > 1:
                return False
        return True