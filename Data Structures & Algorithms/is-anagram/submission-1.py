class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d=dict()
        b=dict()
        n=len(s)
        for i in range(n):
            if s[i] not in d:
                d[s[i]]=1
            else:
                d[s[i]]+=1
        for i in range(n):
            if t[i] not in b:
                b[t[i]]=1
            else: b[t[i]]+=1
        if d == b: return True
        else: return False