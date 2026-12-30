import heapq as hp
class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        trips = sorted(trips, key=lambda x:x[1])
        q = []
        for t in trips:
            cnt, start, end = t
            while q and q[0][0]<=start:
                _, num = hp.heappop(q)
                capacity += num
            hp.heappush(q,(end,cnt))
            capacity -= cnt
            if capacity < 0:
                return False
        return True
            