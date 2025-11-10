import numpy as np
import matplotlib.pyplot as plt
def f(x):
    r=np.cos(np.pi*x)
    return r
def xk(N):
    k=np.arange(1,N+1)
    s=np.cos(((2*k-1)/(2*N))*np.pi)
    return s
print(xk(10))
print(xk(10)[1:])
print(xk(10)[:-1])
def df(f,x):
    h=np.zeros(len(x)-2)
    h1=np.zeros(len(x)-2)
    #for i in np.arange(1,len(x)-1):
    #   h[i-1]=x[i]-x[i-1]
    #for i in np.arange(1,len(x)-1):
    #   h1[i-1]=x[i+1]-x[i]
    h=x[1:-1]-x[0:-2]
    h1=x[2:]-x[1:-1]
    f0=f(x[0:-2])
    f1=f(x[1:-1])
    f2=f(x[2:])
    return (h1*(f1-f0)/((h+h1)*h)+h*(f2-f1)/((h+h1)*h1))
dcos=df(f,xk(10))
mx=np.arange(-1,1,0.001)
plt.plot(mx,-np.pi*np.sin(np.pi*mx),label=r'Derivada analitica $-\pi \sin (\pi x)$')
plt.scatter(xk(10)[1:-1],dcos,color='green',label='Aproximacion de 3 puntos')
plt.title(r'Grafico de derivada de $\cos(\pi x)$ con N=10')
plt.xlabel(r'Valores en $x$')
plt.ylabel(r'Valores de $f(x)$')
plt.legend()
plt.show()
