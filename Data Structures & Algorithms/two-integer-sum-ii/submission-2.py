class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        izq = 0
        der = len(numbers) - 1

        while izq < der:
            suma_actual = numbers[izq] + numbers[der]
            if suma_actual > target:
                der -= 1
            elif suma_actual < target:
                izq += 1
            elif suma_actual == target:
                return [izq +1, der +1]
        return []
