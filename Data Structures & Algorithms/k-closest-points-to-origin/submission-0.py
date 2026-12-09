from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def calcdist(p, q):
            return sqrt((p)**2 + (q)**2)
        pairs = []
        for x, y in points:
            d = calcdist(x, y)              # squared distance, no sqrt needed
            pairs.append((d, [x, y]))

        pairs.sort()                   # sorts by d first
        return [point for d, point in pairs[:k]]        
        
