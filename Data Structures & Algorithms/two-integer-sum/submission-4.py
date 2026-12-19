class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # first iteration to init dict with {int : index}
        elems = dict()

        for i in range(0, len(nums)):
            try:
                elems[f'{nums[i]}'].append(i)
            except:
                elems[f"{nums[i]}"] = [i]

        for i in range(0, len(nums)):
            offset = target - nums[i]

            try:
                # check for duplicate
                if elems[f'{offset}'][0] == i:
                    print("DUPLICATE VALUE")
                else:
                    res = []
                    res.append(i)
                    res.append(elems[f'{offset}'][0])
                    res.sort()
                    return res
            except:
                next

        return []