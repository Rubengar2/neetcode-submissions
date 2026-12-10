class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        my_set = set(nums)
        maximo_largo = 0

        for n in my_set:
            if (n-1) not in my_set:
                largo_actual = 1
                while (n + largo_actual) in my_set:
                    largo_actual += 1
                maximo_largo = max(maximo_largo, largo_actual)
        
        return maximo_largo
        