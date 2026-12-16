class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        L = []
        for i in range(len(strs)):
            found = False  # Variable pour vérifier si l'élément a été ajouté à une sous-liste
            for k in L:
                if strs[i] in k:
                    found = True  # Si l'élément est déjà dans une sous-liste, on marque `found` comme True
                    break
            if found:
                continue  # Si l'élément est déjà trouvé, on passe à l'itération suivante de `i`
    
            # Sinon, on crée une nouvelle sous-liste
            L.append([strs[i]])
            for j in range(i+1, len(strs)):
                if self.isAnagram(strs[i], strs[j]):
                    L[-1].append(strs[j])
        return L

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dic1 = {}
        dic2 = {}
        for i in range(len(s)):
            if s[i] in dic1:
                dic1[s[i]] += 1
            else :
                dic1[s[i]] = 1
            if t[i] in dic2:
                dic2[t[i]] += 1
            else :
                dic2[t[i]] = 1
        for cle in dic1:
            if cle not in dic2 or dic2[cle] != dic1[cle]:
                return False
        return True