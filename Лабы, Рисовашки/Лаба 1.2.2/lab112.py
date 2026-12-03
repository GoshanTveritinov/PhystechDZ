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

#Пункт5
beta0up = [1.591, 1.58, 1.604, 1.579, 1.572, 1.563, 1.595, 1.569]
beta0upsigma = [0.011, 0.006, 0.0028, 0.0058, 0.006, 0.0051, 0.0059, 0.0052]


beta0down = [1.533, 1.445, 1.527, 1.532, 1.488, 1.482, 1.521, 1.509 ]
beta0downsigma = [0.0036, 0.0031, 0.0028, 0.0043, 0.0053, 0.0053, 0.003, 0.0047]

beta0sigma = beta0upsigma + beta0downsigma
deltabeta0 = sigma(beta0sigma, 0)[0]

beta0 = beta0up + beta0down
sigmabetasluch = sigma(beta0, 0)[3]

#              print(f'sigma_beta(случ) = {sigmabetasluch}')

#Пункт 9 (6)
beta1big = [1.539 , -1.527 , 1.542 ,  -1.456 , 1.171 , -1.173 , 1.54 , -1.438 ]
beta1small = [0.881, -0.8144, 0.8138, -0.7348, 0.6266,  -0.633, 0.8088, -0.7831 ]

m1=100.9 
m2=98.9 
m3=74 
m4=98.5 
m5=61
r = 0.9
R = 1.74


m = [m1, m2, m3, m4]
Mbig = []
Msmall = []


for i in range(len(m)):
    Mbigi = round(m[i] / 1000 * 10 * R / 100 * 1000, 3)
    Mbig += [Mbigi, Mbigi]
    Msmalli = round(m[-i-1] / 1000 * 10 * r / 100 * 1000, 3)
    Msmall += [Msmalli, Msmalli]

print(Mbig)
print(Msmall)


#Arts 9 (6)

fig, ax = plt.subplots(figsize=(6, 5))

plt.title(r"Зависимость начального углового ускорения от момента силы натяжения нити")
plt.ylabel("$M, 10^{-3}H$")
plt.xlabel("$\\beta$, мА")
#ax.yaxis.set_major_locator(ticker.MultipleLocator(base=100))
#ax.yaxis.set_minor_locator(ticker.MultipleLocator(base=20))
#ax.yaxis.set_major_locator(ticker.MultipleLocator(base=100))
#ax.xaxis.set_minor_locator(ticker.MultipleLocator(base=10))
#ax.spines['left'].set_position('zero')  
#ax.spines['bottom'].set_position('zero')  
#ax.set_xlim(0, 400)
#ax.set_ylim(0, 800)

for i in range(len(beta1big)):
    plt.plot(beta1big[i], Mbig[i], marker="s", color = "green", markersize = 5)
    plt.plot(beta1small[i], Msmall[i], marker="s", color = "red", markersize = 5)
    #plt.errorbar(a[i], b[i], yerr=3.75, color = "black", capsize = 8)
#ax.scatter(beta1big[0], Mbig[0], marker="s", color = "green", label = "")
beta1bigup = [beta1big[(2*i)] for i in range(4)]
Mbigup = [Mbig[(2*i)] for i in range(4)]
zbig = np.polyfit(beta1bigup, Mbigup, 1)
pbig = np.poly1d(zbig)
print(pbig)
plt.plot(beta1bigup, pbig(beta1bigup), color = "black")
#plt.legend(loc='lower right')       
plt.show()


#10