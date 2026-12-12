class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        shabi = 0
        for i in range(len(digits)):
            shabi += digits[i]*(10**(len(digits)-i-1))
        shabi+=1
        print(shabi)
        results=[]
        length=len(str(shabi))
        for i in range(0,length):
            results.append(math.floor(shabi/(10**(length-i-1))))
            print(math.floor(shabi/(10**(length-i-1))))
            print((10**(length-i-1)))
            shabi=shabi-(math.floor(shabi/(10**(length-i-1)))*(10**(length-i-1)))
            print(shabi)
        return results
