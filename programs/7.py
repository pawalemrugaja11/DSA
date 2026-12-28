class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def insert(root,data):
    if root is  None:
        return node(data)
    elif data<root.data:
        root.left=insert(root.left,data)
    else:
        root.right=insert(root.right,data)

    return root

def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)

root=None

root=insert(root,30)
insert(root,23)
insert(root,27)
insert(root,73)
insert(root,53)
insert(root,65)
insert(root,87)
insert(root,25)
insert(root,98)

inorder(root)
