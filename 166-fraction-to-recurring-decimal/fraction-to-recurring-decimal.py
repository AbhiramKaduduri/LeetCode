class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        res = []
        if (numerator < 0) ^ (denominator < 0):
            res.append("-")

        num = abs(numerator)
        den = abs(denominator)

        q, r = divmod(num, den)
        res.append(str(q))

        if r == 0:
            return "".join(res)

        res.append(".")
        seen = {}

        while r != 0:
            if r in seen:
                res.insert(seen[r], "(")
                res.append(")")
                break

            seen[r] = len(res)
            q, r = divmod(r * 10, den)
            res.append(str(q))

        return "".join(res)
        