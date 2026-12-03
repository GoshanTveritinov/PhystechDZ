#Корневая декомпозиция

def root_decom(a):
        l = len(a)
        roots = []
        i = l
        s = int(round(l**0.5, 0))
        print(s)
        q = 1
        while i > s:
            dop = [a[ s*(q-1): s*q ]]
            roots += dop
            i -= s
            q += 1
            print(dop)
        else:
            dop = [a[s*(q-1) : l]]
            roots += dop
            print(dop)
        print(roots)

x = [1, 2, 3, 4, 5, 6, 7, 8]
root_decom(x)

#sparse table
