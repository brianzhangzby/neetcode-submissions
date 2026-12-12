class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        maxfreq = max(freq.values())
        
        maxnum = 0
        for i in freq:
            if freq[i] == maxfreq:
                maxnum += 1
        
        return max((n+1)*(maxfreq-1)+maxnum, len(tasks))