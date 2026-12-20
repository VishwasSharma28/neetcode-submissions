class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        sub = [(abs(x-a),a) for a in arr]

        sub.sort()

        res=[a for diff, a in sub[:k]]

        return sorted(res)
            
        
        
        