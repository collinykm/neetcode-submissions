class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1
        
        counts = [[] for _ in range(len(nums) + 1)]

        for num, occ in freq.items():

            counts[occ].append(num)

        
        output = []

        for i in range(len(counts)-1, -1, -1):
            if k == 0:
                return output
            else:
                for j in range(len(counts[i])):
                    if k == 0:
                        return output
                    output.append(counts[i][j])
                    k -= 1
        return output