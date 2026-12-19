class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter, defaultdict

        nums_dict = Counter(nums)
        nums_rev_dict = defaultdict(list)

        for key, value in nums_dict.items():
            nums_rev_dict[value].append(key)

        nums_rev_dict = {key: nums_rev_dict[key] for key in sorted(nums_rev_dict, reverse=True)}

        ans = []
        i = 0
        print(nums_rev_dict)

        for key, value in nums_rev_dict.items():
            if i>=k:
                break
            else:
                ans.extend(value)
                # print(ans)
                i+=len(value)

        return ans


        

            