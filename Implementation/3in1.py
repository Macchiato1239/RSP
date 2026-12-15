"""Contains implementation for bfs,dfs and binary tree"""
from collections import deque
class Node:
    def __init__(self, val):
        self.val=val
        self.__left=None
        self.__right=None
    @property
    def left(self):
        return self.__left
    @left.setter
    def left(self, val):
        self.__left=val

    @property
    def right(self):
        return self.__right
    @right.setter
    def right(self, val):
        self.__right=val
class Binary_Tree:
    def __init__(self):
        self.__root=None
    @property
    def root(self):
        return self.__root
    @root.setter
    def root(self, node):
        self.__root=node
    def struct(self, list_of_node_val):
        #Using BFS, using a while loop
        queue=deque(list_of_node_val)
        nodes=deque([])
        while queue:
            node_val=queue.popleft()
            if not nodes:
                self.__root=Node(node_val)
                nodes.append(self.__root)
                continue
            if not nodes[0].left:
                nodes[0].left=Node(node_val)
            elif not nodes[0].right:
                filled_node=nodes.popleft()
                filled_node.right=Node(node_val)
                nodes.append(filled_node.left)
                nodes.append(filled_node.right)


class BST:
    def __init__(self):
        self.__root=None
    @property
    def root(self):
        return self.__root
    def struct(self, nlist):
        for i in nlist:
            if self.__root is None:
                self.__root=Node(i)
            else:
                node=self.__root
                while True:
                    left=node.left
                    right=node.right
                    if i>=node.val:
                        if not right:
                            node.right=Node(i)
                            break
                        else:
                            node=node.right
                    else:
                        if not left:
                            node.left=Node(i)
                            break
                        else:
                            node=node.left


def BFS(tree_root):
    queue=deque([tree_root])
    while queue:
        if queue[0].left:
            queue.append(queue[0].left)
        if queue[0].right:
            queue.append(queue[0].right)
        print(queue.popleft().val)

def DFS(node):
    """Traversing through every node using recursion"""
    a=node.val
    if node.left:
        DFS(node.left)
    if node.right:
        DFS(node.right)
    print(a)

#I manually assigned nodes before implementing the struct function
# tree=Binary_Tree()
# tree.struct([1,2,3,4,5,6,7])
# DFS(tree.root)
# BFS(tree.root)

bst=BST()
bst.struct([1,2,3,4,5,6,7])
BFS(bst.root)