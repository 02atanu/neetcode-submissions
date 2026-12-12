class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""
        
        # Storing frequencies in an array of length 26
        t_map = [0]*128
        t_distinct = 0
        for c in t:
            if t_map[ord(c)] == 0:
                t_distinct += 1
            t_map[ord(c)] += 1

        # A window and an array to keep track of the frequencies in the window
        win_map = [0]*128
        left = 0
        matched = 0

        min_length = float("inf")
        min_start = 0

        for right in range(len(s)):
            right_index = ord(s[right])
            win_map[right_index] += 1

            if t_map[right_index] > 0 and win_map[right_index] == t_map[right_index]:
                matched += 1

            while matched == t_distinct:
                if (right - left + 1) < min_length:
                    min_length = right - left + 1
                    min_start = left

                left_index = ord(s[left])
                win_map[left_index] -= 1

                if t_map[left_index] > 0 and win_map[left_index] < t_map[left_index]:
                    matched -= 1
                left += 1

        return "" if min_length == float("inf") else s[min_start: min_start + min_length]