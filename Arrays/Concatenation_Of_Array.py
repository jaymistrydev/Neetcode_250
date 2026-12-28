class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans = []
        count = 0
        while count < 2:
            for i in range(len(nums)):
                ans.append(nums[i])
            count += 1
        return ans

    def getConcatenationOptimized1(self, nums: list[int]) -> list[int]:
        return nums + nums

    def returnConcatenationOptimized2(self, nums: list[int]) -> list[int]:
        ans=[0]* (2 * len(nums))
        for i in range(len(nums)):
            ans[i]=ans[i+len(nums)]=nums[i]
        return ans


def main() -> None:
    nums = [1, 2, 1]
    solution = Solution()
    result = solution.getConcatenation(nums)
    print(result)

    result_optimized = solution.getConcatenationOptimized1(nums)
    print(result_optimized)

    result_optimized2 = solution.returnConcatenationOptimized2(nums)
    print(result_optimized2)



if __name__ == "__main__":
    main()



# 3 different approaches to concatenate an array with itself in Python

# Time Complexity:
# - getConcatenation: O(n)
# - getConcatenationOptimized1: O(n)
# - returnConcatenationOptimized2: O(n)

# Space Complexity:
# - getConcatenation: O(n)
# - getConcatenationOptimized1: O(n)
# - returnConcatenationOptimized2: O(n)

# Space is always O(n) because we are creating a new array of size 2 * n.

# Best approach is to have the array initialized with 0's and of size 2 * n, and then find 
# the elements from the original array and place them in the correct positions. This avoids
# the overhead of repeated appends and is more efficient in practice.