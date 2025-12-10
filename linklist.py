"""class Node:
    def __init__(self, data):
        self.data=data
        self.next=None

# Creating these Node as Objects
node1=Node(20)
node2=Node(30)
node3=Node(40)
node4=Node(50)

node1.next=node2
node2.next=node3
node3.next=node4
node4.next=None

temp=node1
while temp is not None:
        print(temp.data)
        temp=temp.next
print( "Null")"""





class Node:
    def __init__(self, val):
        self.val=val
        self.next=None
        self.pre=None

class doublelinklist:
        def __init__(self):
              self.head=None

        def append_head(self, data):
         new_node = Node(data)
         if not self.head:
            self.head = new_node
         else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        def append_last(self, data):
            new_node=Node(data)
            if not self.head:
                self.head=new_node
            else:
                temp=self.head
                while temp.next:
                    temp=temp.next
                    temp.next=new_node
                    new_node.pre=temp

        def display(self):
            current=self.head
            while current is not None:
                print(current.data, )
                current=current.next
            print("NULL")

st1=doublelinklist()

st1.append_head(10)

st1.display()