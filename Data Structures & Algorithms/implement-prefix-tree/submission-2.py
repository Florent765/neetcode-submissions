class TreeNode:
    def __init__(self):
        self.children = [None] * 26
        self.EndOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TreeNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            index = ord('a') - ord(c)

            if not curr.children[index]:
                node = TreeNode()
                curr.children[index] = node
            curr = curr.children[index]
        curr.EndOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            index = ord('a') - ord(c)

            if not curr.children[index]:
                return False
            curr = curr.children[index]
        
        return curr.EndOfWord

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            index = ord('a') - ord(c)

            if not curr.children[index]:
                return False
            curr = curr.children[index]
        
        return True
        
        