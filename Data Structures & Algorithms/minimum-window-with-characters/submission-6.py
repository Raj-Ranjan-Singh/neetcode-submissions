class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        required = len(t)
        cnt = 0
        i = 0;j=0
        best_len = float('inf')
        best_start = 0

        while(j<len(s)):
            ch=s[j]
            # expand: take s[j] into the window
            if need.get(ch, 0) > 0:
                cnt += 1                       # a useful character
            need[ch] = need.get(ch, 0) - 1     # ALWAYS decrement (extras go negative)

            # shrink while the window is still valid
            while cnt == required:
                if j - i + 1 < best_len:
                    best_len = j - i + 1
                    best_start = i
                need[s[i]] += 1                # give s[i] back (+1, not -1)
                if need[s[i]] > 0:             # it was a required character
                    cnt -= 1
                i += 1
            j+=1
        return "" if best_len == float('inf') else s[best_start:best_start + best_len]