class Solution:
    def isPalindrome(self, s: str) -> bool:
        izq = 0
        der = len(s)-1

        while izq < der:
            if not s[izq].isalnum():
                izq += 1
            elif not s[der].isalnum():
                der -= 1
            elif s[izq].lower() != s[der].lower():
                return False
            else:
                izq += 1
                der -= 1
        return True
        