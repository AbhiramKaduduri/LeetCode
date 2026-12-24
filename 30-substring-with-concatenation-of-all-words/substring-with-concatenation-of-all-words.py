class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []
        
        wlen = len(words[0])
        num_words = len(words)
        n = len(s)
        total_len = wlen * num_words
        
        if n < total_len:
            return []
            
        word_to_id = {}
        target = []
        for w in words:
            if w not in word_to_id:
                word_to_id[w] = len(word_to_id)
                target.append(0)
            target[word_to_id[w]] += 1
            
        res = []
        for offset in range(wlen):
            left = offset
            count = 0
            seen = [0] * len(target)
            
            for right in range(offset, n - wlen + 1, wlen):
                wid = word_to_id.get(s[right:right + wlen])
                
                if wid is None:
                    seen = [0] * len(target)
                    count = 0
                    left = right + wlen
                else:
                    seen[wid] += 1
                    count += 1
                    
                    while seen[wid] > target[wid]:
                        left_wid = word_to_id[s[left:left + wlen]]
                        seen[left_wid] -= 1
                        count -= 1
                        left += wlen
                        
                    if count == num_words:
                        res.append(left)
                        
        return res