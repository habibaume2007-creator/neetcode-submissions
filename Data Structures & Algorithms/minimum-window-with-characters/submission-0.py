class Solution:
    def minWindow(self, s: str, t: str) -> str:

        # Step 1: If the target string is empty,
        # return an empty string
        if t == "":
            return ""

        # Step 2: Create two dictionaries
        # countT stores the required frequency of characters in t
        # window stores character frequencies in the current window
        countT, window = {}, {}

        # Step 3: Count the frequency of each character in t
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        # Step 4: Initialize have and need
        # have = number of distinct characters whose required frequency is met
        # need = total number of distinct characters required
        have, need = 0, len(countT)

        # Step 5: Initialize the result
        # res stores the starting and ending indices of the best window
        # resLen stores the length of the smallest valid window
        res, resLen = [1, -1], float("infinity")

        # Step 6: Initialize the left pointer
        l = 0

        # Step 7: Move the right pointer through string s
        for r in range(len(s)):

            # Get the character at the right pointer
            c = s[r]

            # Add the character to the current window
            # or increase its frequency by 1
            window[c] = 1 + window.get(c, 0)

            # Step 8: Check whether the current character
            # has reached its required frequency
            if c in countT and window[c] == countT[c]:
                have += 1

            # Step 9: If all required character frequencies are met,
            # the current window is valid
            while have == need:

                # Step 10: Check whether the current window
                # is smaller than the previously recorded window
                if (r - l + 1) < resLen:

                    # Store the indices of the smallest window
                    res = [l, r]

                    # Update the minimum window length
                    resLen = (r - l + 1)

                # Step 11: Remove one occurrence of the leftmost
                # character from the current window
                window[s[l]] -= 1

                # Step 12: Check whether removing this character
                # makes its frequency less than required
                if s[l] in countT and window[s[l]] < countT[s[l]]:

                    # The window is no longer valid
                    have -= 1

                # Step 13: Move the left pointer forward
                # to shrink the window
                l += 1

        # Step 14: Retrieve the indices of the smallest valid window
        l, r = res

        # Step 15: Return the minimum window substring
        # If no valid window exists, return an empty string
        return s[l:r+1] if resLen != float("infinity") else ""
