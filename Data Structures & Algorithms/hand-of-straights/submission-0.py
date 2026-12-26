from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        
        counts = Counter(hand)
        for start in sorted(counts):
            need = counts[start]
            if need == 0:
                continue
            for i in range(start, start+groupSize):
                if counts[i] < need:
                    return False
                counts[i] -= need
        return True
        