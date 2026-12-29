class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        # vowels = set("aeiou")
        # max_count = 0
        # for i in range(len(s) - k + 1):
        #     curr_count = 0
        #     for j in range(i, i + k):
        #         if s[j] in vowels:
        #             curr_count += 1
        #     if curr_count > max_count:
        #         max_count = curr_count
        # return max_count

        c =0 
        for i in range(0,k):
            if s[i] in "aeiou":
                c+=1
        maxi= c
        for i in range(k,len(s)):
            if s[i] in "aeiou":
                c+=1
            if s[i-k] in "aeiou":
                c-=1
            maxi=max(maxi,c)
        return maxi