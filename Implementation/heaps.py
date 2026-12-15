"""Contain implementation for heap, min and max heap"""
"""
1. Use an array representation
2. Operations: Heappush, heapify, delete, popleft and right?
"""
import math
class Heap:
    def __init__(self):
        self.array = []
        self.size = 0 #Or just len(self.array)

    def get_left_child(self,index):
        #Get the index of the current node's left child
        return 2*index+1

    def get_right_child(self,index):
        # Get the index of the current node's right child
        return 2*index+2

    def get_parent(self,index):
        # Get the parent of the current node
        if index%2 == 0: #Right
            return (index-2)//2
        else:
            return (index-1)//2

    def sift_up(self, index):
        #O(logn)
        #Let's do min-heap first
        parent=self.get_parent(index)
        while self.array[parent]>self.array[index]:
            parent_holder=self.array[parent]
            self.array[parent]=self.array[index]
            self.array[index]=parent_holder
            index=parent
            if index == 0:
                break
            else:
                parent=self.get_parent(index)

    def sift_down(self, index):
        while True:
            left = self.get_left_child(index)
            right = self.get_right_child(index)
            cur_value = self.array[index]
            # No children
            if left >= self.size:
                break
            # Only left child exists
            if right >= self.size:
                if cur_value > self.array[left]:
                    self.array[index], self.array[left] = (
                        self.array[left], self.array[index]
                    )
                    index = left
                else:
                    break
            # Both children exist
            else:
                if self.array[left] < self.array[right]:
                    smallest = left
                else:
                    smallest = right
                if cur_value > self.array[smallest]:
                    self.array[index], self.array[smallest] = (
                        self.array[smallest], self.array[index]
                    )
                    index = smallest
                else:
                    break

    def heapify_array(self,given_array) -> Heap:
        cur=math.ceil(len(given_array)/2-1) #Last none leaf
        heap=Heap()
        heap.array=given_array
        heap.size=len(given_array)
        #still unsorted
        while cur>=0:
            heap.sift_down(cur)
            cur-=1
            print(heap.array)
        return heap

    def heappush(self,value):
        self.array.append(value)
        self.size+=1
        self.sift_up(self.size-1)


    def popleft(self):
        last=self.array[-1]
        self.array[-1]=self.array[0]
        self.array[0]=last
        self.array.pop()
        self.size-=1
        self.sift_down(0)

heap=Heap()
# heap.heappush(3)
# heap.heappush(4)
# heap.heappush(5)
# heap.heappush(1)
# heap.heappush(0)
# heap.heappush(2)
# print(heap.array)
# heap.popleft()
# print(heap.array)
heap_1=heap.heapify_array([3,4,5,1,0,2])
print(heap_1.array)