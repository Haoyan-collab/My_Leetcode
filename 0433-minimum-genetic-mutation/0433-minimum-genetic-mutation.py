from collections import deque
class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        q = deque()
        bank = set(bank)
        step = 0
        gene = 'ACGT'
        idx = []
        for i in range(8):
            if startGene[i] != endGene[i]:
                idx.append(i)
        
        q.append(startGene)
        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                if cur == endGene:
                    return step
                for i in range(8):
                    for ch in gene:
                        if ch == cur[i]:
                            continue

                        st = list(cur)
                        st[i] = ch
                        st = "".join(st)
                        if st in bank:
                            q.append(st)
                            bank.remove(st)
            step += 1
        
        return -1