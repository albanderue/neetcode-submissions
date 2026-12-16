class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 != 0:
            return False
        stack = []
        ref = ['()', '{}', '[]']
        for car in s:
            if car in ['(', '[', '{']:
                stack.append(car)
            if car in [')', ']', '}']:
                if stack == []:
                    return False
                else:
                    car_bis = stack.pop()
                    if car_bis+car not in ref:
                        return False
        if stack != []:
            return False
        return True