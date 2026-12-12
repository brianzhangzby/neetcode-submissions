class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        res = []
        mapping = {2: "abc", 3:"def", 4:"ghi", 5:"jkl", 6:"mno",
        7: "pqrs", 8:"tuv", 9:"wxyz"}

        def backtrack(path, index):
            if len(path) == len(digits):
                res.append("".join(path[:]))
                return
            
            letters = mapping[int(digits[index])]
            for c in letters:
                path.append(c)
                backtrack(path, index+1)
                path.pop()
        
        backtrack([], 0)
        return res