class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        
        lengths = [len(i) for i in strs]

        min_length = min(lengths)

        for i in range(min_length):
            tmp_char = strs[0][i]

            for j, word in enumerate(strs):
                if word[i] != tmp_char: return prefix
            
            prefix += tmp_char
    

        return prefix