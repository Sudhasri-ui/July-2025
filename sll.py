

#code of sll which converts array[1 2 3 4] into linked list    
class Node:
    def __init__(self,val):
        self.data =val
        self.next =None
def createll(arr):
    head=None
    for val in arr:
        if(head==None):
            head =Node(val)
            temp=head
        else:
            temp.next=Node(val)
            temp=temp.next
    return head.data
arr=list(map(int, input("Enter numbers:").split()))# 1 2 3 4 5
print(createll(arr))


#dll array into linked list
'''class Node:
    def __init__(self,val):
        self.prev =None
        self.data =val
        self.next =None
def dll(arr):
    head=None
    for val in arr:
        if(head==None):
            head =Node(val)
            temp=head
        else:
            newNode=Node(val)
            temp.next=newNode
            newNode.prev = temp
            temp=temp.next
    
arr=list(map(int,input().split()))# 1 2 3 4 5
print(dll(arr))'''



    
