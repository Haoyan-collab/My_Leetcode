class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))
        n = len(digits)

        for i in range(n):
            mx = i
            for j in range(i+1,n):
                if digits[j] >= digits[mx]:
                    mx = j
            if digits[mx] > digits[i]:
                digits[mx], digits[i] = digits[i], digits[mx]
                return int("".join(digits))
        
        return num