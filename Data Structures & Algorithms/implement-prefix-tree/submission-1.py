class Node:

    def __init__(self):
        self.children = dict()
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        currN = self.root
        for c in word:
            if c not in currN.children:
                currN.children[c] = Node()
            currN = currN.children[c]
        currN.endOfWord = True

    def search(self, word: str) -> bool:
        currN = self.root
        for c in word:
            if c not in currN.children:
                return False
            currN = currN.children[c]
        return currN.endOfWord

    def startsWith(self, prefix: str) -> bool:
        currN = self.root
        for c in prefix:
            if c not in currN.children:
                return False
            currN = currN.children[c]
        return True
        
        