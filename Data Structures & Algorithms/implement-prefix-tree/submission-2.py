class TrieNode:
    def __init__(self, char: str) -> None:
        self.char = char
        self.children = {}
        self.is_final = False


class PrefixTree:
    def __init__(self):
        self.root = TrieNode("")

    def insert(self, word: str) -> None:
        curr = self.root

        for char in word:
            if char in curr.children:
                curr = curr.children[char]
                continue
            
            new_child = TrieNode(char)
            curr.children[char] = new_child
            curr = new_child
        
        curr.is_final = True

    def search(self, word: str) -> bool:
        curr = self.root

        for char in word:
            if char not in curr.children:
                return False
            
            curr = curr.children[char]
        
        return curr.is_final

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for char in prefix:
            if char not in curr.children:
                return False
            
            curr = curr.children[char]
        
        return True
        