import numpy as np
import matplotlib.pyplot as plt
plt.style.use('bmh')





#xn1=xn-((xn-xn_1)/(f(xn)-f(xn_1))*f(xn)

####################################################

def f(x):
    return x**3-5*x
x=np.linspace(-3,3,10)
#print(x)
def secante(f,x,minx=1e-5):
    fx=f(x)
    solus=[]
    for n in np.arange(0,len(x)-1): #probando en cada ciclo si los intervalos tienen raiz por teo.valor intermedio 
        if fx[n]*fx[n+1]<0:   #caso al cumplir teor.valor intermedio 
            print('en el intervalo de ['+str(x[n])+','+str(x[n+1])+'] hay almenos una raiz')
            x0=x[n]
            x1=x[n+1]
            f0=f(x0)
            f1=f(x1)
            inter=0
            while (not np.abs(x1-x0)<minx):#ciclo de aplicando la formula de aprox.secante 
                x0,x1=x1, x1-((x1-x0)/(f(x1)-f(x0)))*f(x1)
                f0,f1=f(x0),f(x1)
                inter+=1                
            solus.extend([x[n], x[n+1],x1,f1,inter]) #agregando los intervalos, el punto de la raiz, y su aproximacion al 0, en una lista
    #cosa=np.array(solus)
    a=solus[::5]
    b=solus[1::5]
    raiz=solus[2::5]
    aprosr=solus[3::5]
    iteraciones=solus[4::5]
    return solus[::5],solus[1::5],solus[2::5],solus[3::5],solus[4::5]
a,b,raiz,aprosr,iteraciones=secante(f,x)
ceros=[-(5)**(1/2),0,(5)**(1/2)]
errab=abs(ceros-raiz)
for i in np.arange(0,len(a)):
    print('La raiz en el punto '+str(raiz[i])+' con el valor '+ str(aprosr[i])+', con un error absoluto de '+str(errab[i])+' y con '+str(iteraciones[i])+' interacciones')
plt.plot(np.linspace(-3,3,10000),f(np.linspace(-3,3,10000)),label=r'funcion $\cos (x^3 - 5x) $')
plt.scatter(raiz,aprosr,color='red',label=r'raices aproximadas de $\cos (x^3 - 5x) $')
plt.xlabel(r'Valores en $x$')
plt.ylabel(r'Valores en $y$')
plt.axhline(0,color='gray')
#plt.title('grafico de funcion con raices aproximadas')#plt.plot(x,np.zeros(len(x)))
plt.legend()
plt.xlim(-3,3)
plt.show()

