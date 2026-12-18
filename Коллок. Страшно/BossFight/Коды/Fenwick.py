class Fenwick_tree_sum:
    def __init__(self):
        self.t = None
    def update(self,i,a):
        while i < len(self.t):
            self.t[i] += a
            i = (i | (i+1))
    def build(self, a):
      self.t = a.copy()
      for i in range(len(a)):
          j = i | (i + 1)
          if j < len(a):
              self.t[j] += self.t[i]
    def __sum(self, r):
        res = 0
        while (r>=0):
            res += self.t[r]
            r = (r & (r+1)) - 1
        return res
    def sum(self,l,r):
        return(self.__sum(r)-self.__sum(l-1))