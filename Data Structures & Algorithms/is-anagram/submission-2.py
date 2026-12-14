class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq={}
        for i,ch in enumerate(s):
            if ch in freq:
                freq[ch]+=1
            else:
                freq[ch]=1
        freq2={}
        for i,ch in enumerate(t):
            if ch in freq2:
                freq2[ch]+=1
            else:
                freq2[ch]=1
        return freq==freq2

        