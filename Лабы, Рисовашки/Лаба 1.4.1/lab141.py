import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# Рассчет отклонений стандартного и среднего
def sigma(a, delta):
    sr = np.sum(a) / len(a)
    sigst = ( np.sum( (a-sr)**2 ) / (len(a)-1) ) **0.5
    sigsr = (sigst / (len(a)**0.5))
    pogpoln = (sigsr**2 + delta**2)**0.5
    return float(round(sr, 4)), float(round(sigst, 4)), float(round(sigsr, 4)), float(round(pogpoln, 4))
 
def nn(n):  #Квадрат
    nn = []
    for i in range(len(n)):
        nn += [n[i]**2]
    return nn

# Прямая зависимость по мнк и погрешностиогрешности
blokofpog = []
def pog1(x, y, pogx, pogy):
    # V*I = s1, V**2 = t1 I**2 = i1 
    xy = 0
    yy = 0
    xx = 0
    for i in range(len(x)):
        xy += x[i]*y[i]
        yy += y[i]**2
        xx += x[i]**2
    xy = xy/len(x)
    yy = yy/len(x)
    xx = xx/len(x)
    
    #R1 - значение отношения по МНК
    R1 = xy/yy
    print("(X/Y)ср =", round(R1, 3))
 
    #F1 - Случайная погрешнoсть вычисления x/y.
    F1 = (( (xx)/(yy) - R1**2 ) / (len(x)-1) )**0.5
    print("Случайная погрешнoсть =", round(F1, 3))
 
    #G1 - Систематическая погрешность
    G1 = R1* ( ( pogx/max(x) )**2 + ( pogy/max(y) )**2 )**0.5
    print("Систематическая погрешность =", round(G1, 3))
 
    #Q1 - Полная погрешность
    Q1 = (G1**2 + F1**2)**0.5
    print("Полная погрешность =", round(Q1, 3))
    print(" ") #Красота
 
    global blokofpog
    blokofpog = [R1, F1, G1, Q1]

#МНК для прямой с коэфом и ее погрешности
def pog2(y, x):  #Сначала все равно писать то, что по Ох, потом по Оу
    # y = bx + a
    print("При y = bx + a:")
    xy = 0
    yy = 0
    xx = 0
    for i in range(len(x)):
        xy += x[i]*y[i]
        yy += y[i]**2
        xx += x[i]**2
    xy = xy/len(x)
    xsr = sum(x) / len(x)
    yy = yy/len(x)
    ysr = sum(y) / len(x)
    xx = xx/len(x)
    b = (xy - xsr*ysr)/(xx - xsr*xsr)
    print("b ср =", round(b, 3))
    a = ysr - b*xsr
    print("a ср =", round(a, 3))
    
    #F1 - Случайная погрешнoсть вычисления b.
    F1 = (( (yy - ysr*ysr)/(xx - xsr*xsr) - b**2 ) / (len(x)-1) )**0.5
    print("Случайная погрешнoсть b =", round(F1, 3))
    
    #F2 - Случайная погрешнoсть вычисления a.
    F2 = F1 * (xx - xsr**2)**0.5
    print("Случайная погрешнoсть a =", round(F2, 3))
    print(" ") #Красота
    
    global blokofpog
    blokofpog = [b, a, F1, F2]


T1 = [30.84, 31.14, 31.08, 30.94, 30.91, 30.69, 31.01, 30.85, 31.06, 30.96]

print(sigma(T1, 0))

l = 1000
pi = 3.1415
mn = 0.0789
mc = 0.9012
a_mm = [239, 362, 111, 237, 295, 169, 330, 75]
x_mm = [200, 336, 102, 216, 274, 154, 307, 68]
tn2 = [26.38, 26.22, 31.6, 26.29, 26, 27.85, 26.28, 37.34]
T2 = [round(i/17, 2) for i in tn2]
print(T2)


g = [round( ((2*pi/T2[i])**2 * ( (l**2 /12 + a_mm[i]**2 ) / ((1 + mn/mc) * x_mm[i]) ))/1000, 2) for i in range(8)]
print(g)
print(sigma(g, 0))

#Art 1

fig, ax = plt.subplots(figsize=(12, 8))

plt.title(r"Зависимость периода колебаний Т от расстояния подвеса a")
plt.ylabel("Т, с")
plt.xlabel(r"а, мм")


for i in range(len(a_mm)):
    plt.plot(a_mm[i], T2[i], marker="s", color = "green", markersize = 5)
    plt.errorbar(a_mm[i], T2[i], xerr = 5, yerr = 0.13, color = "black", capsize = 8)


z = np.polyfit(a_mm, T2, 2)
p = np.poly1d(z)
print(p)
x1 = np.linspace(min(a_mm)-20, max(a_mm)+20)
plt.plot(x1, p(x1), color = "black")

x_min = round(- (p[1]) /  (2*p[2]), 2)
print(x_min, p(x_min), "Точка минимума")
ax.scatter(x_min, p(x_min), marker="s", color = "red", linewidths = 5, label = "Точка минимума ")

plt.legend(loc='upper right')      
#plt.show()



#The next one

u = [nn(T2)[i] *(x_mm[i]/1000) for i in range(len(a_mm))]  #m * s2
v = [(nn(a_mm)[i] /1000**2) for i in range(len(a_mm))]  #m2

#Art2

fig, ax = plt.subplots(figsize=(12, 8))

plt.title(r"Второй график")
plt.xlabel(r"$u = T^2 * x_c, м * с^2$")
plt.ylabel("$v = a^2, м^2$")


#ax.set_xlim(0, 400)
#ax.set_ylim(0, 800)


for i in range(len(u)):
    plt.plot(u[i], v[i], marker="s", color = "green", markersize = 5)
    #plt.errorbar(u[i], v[i], xerr = 7.5*max(u)/100, yerr=max(v)*0.12, color = "black", capsize = 8)
#ax.scatter(u[1], v[1], marker="s", color = "red", linewidths=5, label = "")

yerr = [0 for i in range(len(v))]
for i in range(len(v)):
    sigmaa = 5 #mm
    epsa = sigmaa / a_mm[i]
    epsy = 2*epsa
    sigmay = epsy * nn(a_mm)[i]
    yerr[i] = 1/sigmay
print(yerr)

z = np.polyfit(u, v, 1)
#print("Тут стандартные ошибки коэфициентов: ", np.sqrt(np.diag(covar)))
p = np.poly1d(z)
print(p)
x1 = np.linspace(0.3, 0.85)
plt.plot(x1, p(x1), color = "black")

pog2(v, u)





'''
def pog3(x, y, pogx, pogy):    # y = kx + b
    l = len(x)  
    xshtr = 0
    yshtr = 0
    xyshtr = 0
    xxshtr = 0

    Omegax = 0
    Omegay = 0
    Omegaxy = 0
    Omegaxx = 0

    xy = [x[i]*y[i] for i in range(l)]
    xx = nn(x)

    for i in range(l):
        omegaix = 1/ (pogx[i])**2
        omegaiy = 1/ (pogy[i])**2
        omegaixy = omegaix*omegaiy
        omegaixx = omegaix**2

        Omegax += omegaix
        Omegay += omegaiy
        Omegaxy += omegaixy
        Omegaxx += omegaixx

        xshtr += omegaix * x[i]
        yshtr += omegaiy * y[i]
        xyshtr += omegaixy * xy[i]
        xxshtr += omegaixx * xx[i]

    xshtr = xshtr / Omegax
    yshtr = yshtr / Omegay
    xyshtr = xyshtr / Omegaxy
    xxshtr = xxshtr / Omegaxx

    k = (xyshtr - xyshtr * yshtr) / (xxshtr - xyshtr**2)
    b = yshtr - k * xshtr

    global blokofpog
    blokofpog = [k, b, 0, 0]
'''

u = np.array(u)
v = np.array(v)
yerr = np.array(yerr)
covar = np.polyfit(u, v, deg = 1, w = yerr, cov = True, full=False)
print("Тут стандартные ошибки коэфициентов: ")
print(covar[0])

x2 = np.linspace(0.3, 0.85)
y2 = covar[0][0]*x2 + covar[0][1]
plt.plot(x2, y2, color = "red")



plt.show()