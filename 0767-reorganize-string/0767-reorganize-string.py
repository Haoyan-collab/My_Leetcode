from collections import Counter
class Solution:
    def reorganizeString(self, s: str) -> str:
        cnt = Counter(s)
        max_cnt = max(cnt.values())
        if max_cnt > len(s)-max_cnt+1:
            return ""
        ans = [0]*len(s)
        index = 0
        for char, count in cnt.most_common():
            for _ in range(count):
                if index >= len(s):
                    index = 1
                ans[index] = char
                index += 2

        return "".join(ans)
        
