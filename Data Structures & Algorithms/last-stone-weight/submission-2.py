class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) >= 2:
            stone_one, stone_two = heapq.heappop_max(stones), heapq.heappop_max(stones)
            heapq.heappush_max(stones, stone_one - stone_two) if stone_one != stone_two else None

        return stones[0] if stones else 0