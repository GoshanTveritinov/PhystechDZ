class SparseTable:
    def __init__(self):
        self.t = None
        self.log = None

    def build(self, a):
        n = len(a)
        if n == 0:
            raise ValueError("Empty array")

        self.log = [0] * (n + 1)
        for i in range(2, n + 1):
            self.log[i] = self.log[i // 2] + 1

        k = self.log[n]
        self.t = [[0] * n for _ in range(k + 1)]
        self.t[0] = a.copy()

        for j in range(1, k + 1):
            length = 1 << (j - 1)
            for i in range(n - (1 << j) + 1):
                self.t[j][i] = min(
                    self.t[j-1][i],
                    self.t[j-1][i + length]
                )

    def query(self, l, r):
        k = self.log[r - l + 1]
        return min(
            self.t[k][l],
            self.t[k][r - (1 << k) + 1]
        )