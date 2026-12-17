class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        best = k

        for i in range(len(blocks) - k + 1):
            curr = blocks[i:i+k]
            best = min(best, curr.count('W'))
        
        
        return best