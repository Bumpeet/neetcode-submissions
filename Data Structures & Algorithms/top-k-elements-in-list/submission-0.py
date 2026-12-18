class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = Counter(nums)
        # print("hashmap", hashmap)
        r_hashmap = defaultdict(list)
        for key, value in hashmap.items():
            r_hashmap[-value].append(key)
        # print("r_hashmap", r_hashmap)
        heap = list(r_hashmap.keys())
        heapq.heapify(heap)
        # print(heap, "heap")
        res = []
        while k>0:
            key = heapq.heappop(heap)
            # print("key", key)
            value = r_hashmap[key]
            # print("value", value)
            res.extend(value)
            # print("res", res)
            k-=len(value)
            # print("k", k)
        
        return res
