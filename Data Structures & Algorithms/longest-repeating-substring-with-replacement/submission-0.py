class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        result = 0

        for right in range(len(s)):

            # Count the current character
            count[s[right]] = count.get(s[right], 0) + 1

            # Find the maximum frequency
            max_freq = max(max_freq, count[s[right]])

            # Check if replacements exceed k
            while (right - left + 1) - max_freq > k:

                # Remove the left character
                count[s[left]] -= 1

                # Move the left pointer
                left += 1

            # Update the longest valid window
            result = max(result, right - left + 1)

        return result