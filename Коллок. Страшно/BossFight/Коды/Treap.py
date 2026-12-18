class Node:
  def __init__(self, x, y):
    self.x = x
    self.y = y
    self.left = None
    self.right = None


class Treap():
  def __init__(self):
    self.root = None

  def build(self, nodes):
    stack = []

    for node in nodes:
        last = None

        while stack and stack[-1].y < node.y:
            last = stack.pop()

        node.left = last

        if stack:
            stack[-1].right = node

        stack.append(node)

    self.root = stack[0] if stack else None

  def split(self,node,k):
    if node is None:
      return (None,None)
    if node.x > k:
      t1,t2 = self.split(node.left,k)
      node.left = t2
      return (t1,node)
    else:
      t1,t2 = self.split(node.right,k)
      node.right = t1
      return (node, t2)

  def merge(self,node1,node2):
    if node1 is None:
      return node2
    if node2 is None:
      return node1
    if node1.y > node2.y:
      node1.right = self.merge(node1.right,node2)
      return node1
    else:
      node2.left = self.merge(node1,node2.left)
      return node2

  def insert(self, node):
    t1, t2 = self.split(self.root, node.x)
    self.root = self.merge(self.merge(t1, node), t2)

  def remove(self,key):
    t1,t2 = self.split(self.root,key)
    a1,a2 = self.split(t1,key-1)
    self.root = self.merge(a1,t2)