class Solution:
    def maxArea(self, heights: List[int]) -> int:
        izq = 0
        der = len(heights) - 1  
        record_maximo = 0

        while izq < der:
            ancho = der - izq
            alto = min(heights[izq], heights[der])
            area_actual = ancho * alto
            record_maximo = max(record_maximo, area_actual)

            if heights[izq] < heights[der]:
                izq += 1
            else: 
                der -=1

        return record_maximo
        