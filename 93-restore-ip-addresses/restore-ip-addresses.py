class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        res = []
        path = []

        def backtrack(start: int):
            if len(path) == 4:
                if start == n:
                    res.append(".".join(path))
                return

            remaining_parts = 4 - len(path)
            if not (remaining_parts <= n - start <= remaining_parts * 3):
                return

            for end in range(start + 1, min(start + 4, n + 1)):
                part = s[start:end]
                if (len(part) > 1 and part[0] == "0") or int(part) > 255:
                    break
                path.append(part)
                backtrack(end)
                path.pop()

        backtrack(0)
        return res