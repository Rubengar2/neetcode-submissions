class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums)):
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            izq = i + 1
            der = len(nums) - 1

            while izq < der:
                suma = nums[i] + nums[izq] + nums[der]

                if suma > 0:
                    der -= 1
                elif suma < 0:
                    izq += 1
                else:
                    res.append([nums[i], nums[izq], nums[der]])
                    izq += 1
                    der -= 1

                    while izq < der and nums[izq] == nums[izq - 1]:
                        izq += 1

        return res