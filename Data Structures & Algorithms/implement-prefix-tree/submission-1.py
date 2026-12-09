class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEndOfWord = False 

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            index = ord('a') - ord(c)

            if not curr.children[index]:
                node = TrieNode()
                curr.children[index] = node
            
            curr = curr.children[index]

        curr.isEndOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            index = ord('a') - ord(c)

            if not curr.children[index]:
                return False
            curr = curr.children[index]
        
        return curr.isEndOfWord

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            index = ord('a') - ord(c)

            if not curr.children[index]:
                return False
            curr = curr.children[index]
        
        return True
        