class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        dict1 = Counter(s1)
        dict2 = {}
        #initilize window
        for i in range(len(s1)):
            dict2[s2[i]] = 1 + dict2.get(s2[i], 0)

        for i in range(len(s2) - len(s1)):
            print(dict1, dict2)
            if dict1 == dict2:
                return True
            dict2[s2[i]] -= 1
            if dict2[s2[i]] == 0:
                del dict2[s2[i]]
            print(dict1, dict2)
            dict2[s2[i+len(s1)]] = 1 + dict2.get(s2[i+len(s1)], 0)
        
        return dict1 == dict2


