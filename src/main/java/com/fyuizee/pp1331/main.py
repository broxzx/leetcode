class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        sorted_arr = sorted(set(arr))
        ranks = dict()

        for i in range(len(sorted_arr)):
            ranks[sorted_arr[i]] = i + 1
        
        print(ranks)
        res = []
        for i in range(len(arr)):
            res.append(ranks[arr[i]])
        
        return res

if __name__ == '__main__':
    sol = Solution()
    sol.arrayRankTransform([40,10,20,30])