import math

class SqrtDecomposition:
    def __init__(self, a):
        self.a = a.copy()
        self.n = len(a)
        self.bn = int(self.n ** 0.5)
        self.b = [0] * math.ceil(self.n / self.bn)

        for i in range(self.n):
            self.b[i // self.bn] += self.a[i]

    def update(self, i, x):
        self.b[i // self.bn] += x - self.a[i]
        self.a[i] = x

    def sum(self, l, r):
        res = 0

        while l <= r:
            if l % self.bn == 0 and l + self.bn - 1 <= r:
                res += self.b[l // self.bn]
                l += self.bn
            else:
                res += self.a[l]
                l += 1

        return res