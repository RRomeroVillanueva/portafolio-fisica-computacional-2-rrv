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
def intaños(t,datos,atras):
	inicio=max(t)-atras
	sca=t>=inicio
	return datos[sca,2] , datos[sca,3]
t,y=intaños(datos[:,2],datos,5)
#t=datosin[:,2]
tmx=max(t)       
tmn=min(t)
tmed=(tmn+tmx)/2
tau=2*(t-tmed)/(tmx-tmn)
#y=datosin[:,3]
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

#########################
def gcal(tau,N):
	g=np.zeros((len(tau),N*3+1))
	g[:,0]+=1
	for n in np.arange(1,N+1):
		npol=tau**n
		ncos=np.cos(2*np.pi*n*tau)
		nsin=np.sin(2*np.pi*n*tau)
		g[:,(n-1)*3+1]=npol
		g[:,(n-1)*3+2]=ncos
		g[:,(n-1)*3+3]=nsin
	return g
g=gcal(tau,3)
print(g.shape)
gtranspuesta=g.T
print(gtranspuesta.shape)
print((g @ gtranspuesta).shape)
inversa=np.linalg.inv(gtranspuesta @ g)
gy= gtranspuesta @ y
print(inversa.shape)
print(y.shape)
print(gy.shape)
coef= inversa @ gy
print(coef.shape)
p0,p1,c1,s1,p2,c2,s2,p3,c3,s3=coef
print(coef)
y_estim=g @ coef


##### Grafico en los 5 años
plt.plot(tau,y,'o',label='Puntos de datos reales')
plt.plot(tau, y_estim, label='Ajuste del modelo')
plt.xlabel(r'Tiempo normalizado ($\tau$)')
plt.ylabel(r'Niveles de CO2($ppm$)')
plt.legend()
plt.show()
#ggt=
#inversa=np.
##############################
###residuo
residuo=y-y_estim
################## graficando con curve_fit
#residuo=datosin[:,3]-f(tau,p0,p1,p2,p3,c1,c2,c3,s1,s2,s3)
#plt.plot(tau,residuo,'o')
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

t,y=intaños(datos[:,2],datos,55)

tau1=2*(t-tmed)/(tmx-tmn)
g_ext=gcal(tau1,3)
y_ext= g_ext @ coef
plt.scatter(tau1,y,marker='*',s=30,label='Puntos de datos reales')
plt.plot(tau1,y_ext,color='orange',label='Extrapolacion de modelo ajustado')

#plt.title('Grafico de niveles de CO2 con respecto al tiempo(extrapolacion)')
plt.xlabel(r'Tiempo normalizado ($\tau$)')
plt.ylabel(r'Niveles de CO2($ppm$)')
plt.xlim(-22,2)
plt.ylim(300,500)
plt.legend()
plt.show()
