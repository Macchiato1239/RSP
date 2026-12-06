"""Contains implementation for graph using adjacency list"""
class Node:
    def __init__(self, val):
        """Directional?"""
        self.val=val
        self.neighbors=[]

class Graph:
    def __init__(self):
        #Adjacency list itself is the graph, a representation
        #Adjacency lists are the right structure for most graphs
        self.__nodes=[]

    def add_node(self,val):
        node=Node(val)
        self.__nodes.append(node)
        return node

    def undirected_connection(self, node_1, node_2):
        """Undirected graph"""
        node_1.neighbors.append(node_2)
        node_2.neighbors.append(node_1)

    def directed_connection(self, node_1, node_2):
        """Directed graph"""
        #Node 2 does not consider node 1 a connection, but node 2 does for node 1
        node_1.neighbors.append(node_2)

    def get_graph(self):
        for i in self.__nodes:
            print(f"{i} : {i.neighbors}")

gr=Graph()
a=gr.add_node("A")
b=gr.add_node("B")
c=gr.add_node("C")
gr.undirected_connection(a,b)
gr.directed_connection(b,c)
gr.get_graph()
#how do I traverse a graph? Its not just visiting the vertex but also the edges