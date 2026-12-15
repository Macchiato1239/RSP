"""Contain implementation for the trie data structure."""
"""Assuming all inputs are string type"""
class TrieNode:
    def __init__(self, char):
        self.char=char
        self.children = {}
        self.parent = None
        self.is_end = False

    def insert(self, char):
        self.children[char] = TrieNode(char)
        self.children[char].parent=self
        return self.children[char]


class Trie:
    def __init__(self):
        self.root=TrieNode("Root")

    def insert(self, word):
        cur=self.root
        for i in word:
            if i in cur.children:
                cur=cur.children[i]
            else:
                new_node=cur.insert(i)
                cur=new_node
        cur.is_end=True


    def delete(self, word):
        """Delete nodes not shared by any other words."""
        """Assuming the word IS in the trie"""
        cur=self.root
        #travel to depth of the root first
        for i in word:
            cur=cur.children[i]
            cur.is_end=False
        while cur.parent:
            if len(cur.children)==0 and not cur.is_end:
                delete_cur=cur
                cur=cur.parent
                del cur.children[delete_cur.char]
            else:
                break
    def search(self, word):
        cur=self.root
        for i in word:
            if i in cur.children:
                cur=cur.children[i]
            else:
                return False
        return True

trie=Trie()
trie.insert("care")
trie.insert("cat")
trie.delete("cat")
print(trie.search("care"))
print(trie.search("cat"))
print(~13)