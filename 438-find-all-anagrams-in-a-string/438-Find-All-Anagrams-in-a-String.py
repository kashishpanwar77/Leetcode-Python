class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        start = 0
        end = 0
        freq = {}
        window_freq = {}
        result = []

        for ch in p:
            freq[ch] = freq.get(ch, 0) + 1

        while len(s) > end:
            window_freq[s[end]] = window_freq.get(s[end], 0) + 1

            if end - start + 1 == len(p):
                if window_freq == freq:
                    result.append(start)

                if window_freq[s[start]] == 1:
                    del window_freq[s[start]]
                else:
                    window_freq[s[start]] -= 1
                start += 1
            end += 1
        return result
        