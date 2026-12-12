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
        def dfs(j, root):
            curr = root
            for i in range(j, len(word)):
                if word[i] == '.':
                    for child in curr.children:
                         if child is not None and dfs(i + 1, child):
                            return True
                    return False

                else:
                    index = ord(word[i]) - ord('a')
                    if curr.children[index] is None:
                        return False
                    curr = curr.children[index]
            return curr.isleaf
        return dfs(0, self.root)
