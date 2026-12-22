class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        sta = []
        for n in num:
            while sta and sta[-1]>n and k>0:
                sta.pop()
                k -= 1
            sta.append(n)
        
        while k>0:
            sta.pop()
            k -= 1
        
        if not sta:
            return '0'
        idx = 0
        while idx < len(sta) and sta[idx] == '0':
            idx += 1
        if idx < len(sta):
            return "".join(sta[idx:])
        return '0'