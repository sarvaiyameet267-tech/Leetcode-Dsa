class Solution:
    def frequencySort(self, s: str) -> str:
        ans=[]
        for ch,count in Counter(s).most_common():
            ans.append(ch*count)
        return "".join(ans)