class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        pila = []
        parejas = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c not in parejas:
                pila.append(c)
            elif pila and pila[-1] == parejas[c]:
                pila.pop()
            else:
                return False

        return not pila