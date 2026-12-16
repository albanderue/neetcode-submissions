class Solution:

    def encode(self, strs: List[str]) -> str:
        L = [len(i) for i in strs]
        s = ""
        for i in range(len(strs)):
            s += str(L[i]) + "#" + strs[i]
        return s
    def decode(self, s: str) -> List[str]:
        strs = []
        car = 0
        while car < len(s):
            if s[car:car+3].isdigit():
                nombre = int(s[car:car+3])
                strs.append(s[car+4:car+4+nombre])
                car = car + 4 + nombre
                continue
            if s[car:car+2].isdigit():
                nombre = int(s[car:car+2])
                strs.append(s[car+3:car+3+nombre])
                car = car + 3 + nombre
                continue
            if s[car].isdigit():
                nombre = int(s[car])
                strs.append(s[car+2:car+2+nombre])
                car = car + 2 + nombre
        return strs

