import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

datos=np.genfromtxt('co2_mm_mlo.txt')
###################################################intento de automatizar para conseguir los datos:tomaba un dato demas
#t=datos[:,2]
#for n in np.arange(1,len(t)):
#	if t[-1]-t[-n]>5:
#		tmin=t[-n+1]
#		datosin=datos[-n+1:,:]
#		break
#######################################
datosin=datos[-60:,]
t=datosin[:,2]
tmx=max(t)       
tmn=min(t)
tmed=(tmn+tmx)/2
tau=2*(t-tmed)/(tmx-tmn)
#print(tau)
############################################33 fiteo con curvefit
#def f(t,p0,p1,p2,p3,c1,c2,c3,s1,s2,s3):
#	n1=p1*t + c1*np.cos(2*np.pi*t)+s1*np.sin(2*np.pi*t)	
#	n2=p2*(t**2) + c2*np.cos(4*np.pi*t)+s2*np.sin(4*np.pi*t)	
#	n3=p3*(t**3) + c3*np.cos(6*np.pi*t)+s3*np.sin(6*np.pi*t)	
#	return p0+n1+n2+n3
#coe_i=np.zeros(10)
#coe_i[0]=np.mean(datosin[:,3])
#a,b=curve_fit(f,tau,datosin[:,3])
#p0,p1,p2,p3,c1,c2,c3,s1,s2,s3=a
###############################################
#################################Fiteo de metodo de minimos con un class
class Fiteomcg:
    def __init__(self, X, Y, base):
        self.base = base
        
        A = np.column_stack([func(X) for func in base])
        
        
        self.coef, _, _, _ = np.linalg.lstsq(A, Y, rcond=None)

    def __call__(self, x):

        return sum(c * func(x) for c, func in zip(self.coef, self.base))
bases = [lambda t: np.ones_like(t)]
for n in range(1, 4):
    bases.append(lambda t, n=n: t**n)
    bases.append(lambda t, n=n: np.cos(2*np.pi*n*t))
    bases.append(lambda t, n=n: np.sin(2*np.pi*n*t))

modelo = Fiteomcg(tau, datosin[:,3], bases)
###coeficientes
cof=modelo.coef

print(cof)
##### Grafico en los 5 años
#plt.plot(tau,datosin[:,3],'o',label='Puntos de datos reales')
#plt.plot(tau, modelo(tau), label='Modelo ajustado')
#plt.xlabel(r'Tiempo normalizado ($\tau$)')
#plt.ylabel(r'Niveles de CO2($ppm$)')
#plt.legend()
#plt.show()
#########################
###residuo
residuo=datos[-60:,3]-modelo(tau)
################## graficando con curve_fit
#residuo=datosin[:,3]-f(tau,p0,p1,p2,p3,c1,c2,c3,s1,s2,s3)
#plt.plot(tau,residuo)
#plt.plot(t,datosin[:,3],'o',label='puntos de datos')
#plt.title('grafico niveles de CO2 vs el tiempo en los ultimos 5 años')
#plt.xlabel('Tiempo(años)')
#plt.ylabel(r'Niveles de CO2($ppm$)')
#plt.plot(t,f(tau,p0,p1,p2,p3,c1,c2,c3,s1,s2,s3),label='ajuste de curve_fit')
#plt.legend()
#plt.show()
###promedio error cuadrado
erpr=np.mean(residuo**2)
print(erpr)

######extrapolacion

t=datos[-660:,2]

tau1=2*(t-tmed)/(tmx-tmn)
plt.scatter(tau1,datos[-660:,3],marker='*',s=30,label='Puntos de datos reales')
plt.plot(tau1,modelo(tau1),color='orange',label='Extrapolacion de modelo ajustado')
#plt.title('Grafico de niveles de CO2 con respecto al tiempo(extrapolacion)')
plt.xlabel(r'Tiempo normalizado ($\tau$)')
plt.ylabel(r'Niveles de CO2($ppm$)')
plt.xlim(-22,2)
plt.ylim(300,500)
plt.legend()
plt.show()
