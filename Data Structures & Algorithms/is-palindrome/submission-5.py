class Solution:
    def isPalindrome(self, s: str) -> bool:
        str = s.replace(" ", "")
        str = str.lower()
        # [^\w\s] veut dire : "Sélectionne tout ce qui n'est PAS une lettre/chiffre (\w) ni un espace (\s)"
        # Et on le remplace par du vide ''
        str = re.sub(r'[^\w\s]', '', str)
        for i in range(0, len(str)//2):
            if str[i] != str[len(str)-1-i]:
                return False
        return True