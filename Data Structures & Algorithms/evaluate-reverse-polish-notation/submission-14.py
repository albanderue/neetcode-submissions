class Solution:
    def est_un_nombre(self, chaine: str) -> bool:
        try:
            int(chaine)
            return True
        except ValueError:
            return False 

    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        while len(tokens) > 0:
            x = tokens.pop(0)
            if self.est_un_nombre(x):
                stack.append(x)
            else:
                a = int(stack.pop())
                b = int(stack.pop())
                if x == "+":
                    stack.append(a + b)     
                elif x == "-":
                    stack.append(b - a)    
                elif x == "*":
                    stack.append(a*b)    
                elif x == "/":
                    stack.append(b/a)
            print(stack)      
        return int(stack.pop())  
  

