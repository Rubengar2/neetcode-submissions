class Solution:
    def maxArea(self, heights: List[int]) -> int:
        izq = 0
        der = len(heights) - 1
        record_maximo = 0

        while izq < der:
            ancho = der - izq
            if heights[izq] < heights[der]:
                area_actual = ancho * heights[izq]
                izq += 1
            else:
                area_actual = ancho * heights[der]
                der -= 1

            if area_actual > record_maximo:
                record_maximo = area_actual

        return record_maximo