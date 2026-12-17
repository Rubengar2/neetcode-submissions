class Solution:
    def isValid(self, s: str) -> bool:
        pila = []
        parejas = { ")": "(", "]": "[", "}": "{" }

        for c in s:
            if c not in parejas:
                pila.append(c)
            else:
                if len(pila) > 0 and pila[-1] == parejas[c]:
                    pila.pop()
                else:
                    return False
        if len(pila) > 0:
            return False
        else:
            return True
        