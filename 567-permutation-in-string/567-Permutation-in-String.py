class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        start = 0
        end = 0
        freq = {}
        window_freq = {}

        for ch in s1:
            freq[ch] = freq.get(ch, 0) + 1

        while end < len(s2):
            window_freq[s2[end]] = window_freq.get(s2[end], 0) + 1

            if end - start + 1 == len(s1):
                if freq == window_freq:
                    return True

                if window_freq[s2[start]] == 1:
                    del window_freq[s2[start]]
                else:
                    window_freq[s2[start]] -= 1
                start += 1
            end += 1
        return False
        