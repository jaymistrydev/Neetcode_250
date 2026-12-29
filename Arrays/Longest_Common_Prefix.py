from typing import Any


class Solution:
    def longestCommonPrefixBruteForce(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix=strs[0]
        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix

#Time Complexity: O(S) where S is the sum of all characters in all strings
#Space Complexity: O(1)

    def longestCommonPrefixVerticalScanning(self, strs: list[str]) -> str:
        if not strs:
            return ""
        for i in range(len(strs[0])):
            char = strs[0][i]
            for s in strs[1:]:
                if i >= len(s) or s[i] != char:
                    return strs[0][:i]
        return strs[0]

#Time Complexity: O(S) where S is the sum of all characters in all strings
#Space Complexity: O(1)
    




def main() -> None:
    input_data = ["flower","flow","flight"]  # Replace with test input.
    solution = Solution()

    # Expected output: "fl"
    result = solution.longestCommonPrefixBruteForce(input_data)
    print(result)

    # Expected output: "fl"
    result = solution.longestCommonPrefixVerticalScanning(input_data)
    print(result)


if __name__ == "__main__":
    main()
