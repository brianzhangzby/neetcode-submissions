class Trienode:
    def __init__(self):
        self.children = [None] * 26
        self.isleaf = False

class WordDictionary:
    def __init__(self):
        self.root = Trienode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            index = ord(c) - ord('a')
            if curr.children[index] is None:
                curr.children[index] = Trienode()
            curr = curr.children[index]
        curr.isleaf = True
        

    def search(self, word: str) -> bool:
        def dfs(i, curr):
            if i == len(word):
                return curr.isleaf
            
            if word[i] == '.':
                for child in curr.children:
                    if child and dfs(i+1, child):
                        return True
                return False

            index = ord(word[i]) - ord('a')
            if curr.children[index] is None:
                return False
            
            return dfs(i+1, curr.children[index])
                

 

        return dfs(0, self.root)
