import numpy as np
import matplotlib.pyplot as plt
#FUNCIO PRESA
#P'(T)=aP-bPD
#funcion depredador
#D'(T)=-c D + de PD
#CONDICIONES INICIALES
#P(0)=P_0 D(0)=D_0
#a,b,c,de ctes postivas
#########################################################33
################ ITEM b
#tau=a*t
#d=(b/a)*D
#p=(de/c)*P
#mu=c/a
#dp=p-p*d
#dd=mu*d+mu*p*d

#x=np.ln(p)
#y=np.ln(d)
#x0=np.ln(p0)
#y0=np.ln(d0)

#fx=1-np.exp(y)
#fy=mu+mu*np.exp(x)
##########################################
#leapfrog

#yhm=y[:-1]+(h/2)*fy(x[:-1],mu)
#xh=x[:-1]+h*fx(yhm)
#yh=yhm+(h/2)*fy(xh,mu)
########################################

def x_log(p):
    return np.log(p)
def v_log(v):
    return np.log(v)
def fx(v_ev):
    return 1-np.exp(v_ev)
def fv(x_ev,mu):
    return mu*(np.exp(x_ev)-1)

def Cinvariante(p,v,mu):
	return np.log(v) - v + mu * (np.log(p)-p)


def saltorana(p0,v0,mu,taumax,h):
	N=int(taumax/h)+1 # se agrega un +1 ya que la division seria la cantidad de pasos en taumax, y entre cada paso hay 2 puntos,entonces faltaria tomar en cuenta el punto mas.
	t_adim=np.linspace(0,taumax,N)
	p_adim=np.zeros(N)
	v_adim=np.zeros(N)
	x_n=x_log(p0)
	y_n=v_log(v0)
	yn=np.zeros(N)
	xn=np.zeros(N)

	p_adim[0]+=p0
	v_adim[0]+=v0
	#xn[0]=x(p0)
	#yn[0]=y(d0)
	for n in np.arange(0,N-1):
		ymedio=y_n+(h/2)*fv(x_n,mu)

		x_n=x_n+h*fx(ymedio)
		y_n=ymedio+(h/2)*fv(x_n,mu)
   # print(len(p_adim))
   # print(len(xn))
		p_adim[n+1]=np.exp(x_n)
		v_adim[n+1]=np.exp(y_n)
	return (t_adim,p_adim,v_adim)

mulist=np.array([0.5,1.0,5.0])
h=0.001
taumax=40
########################3   figura 1 de poblacion vs tiempo normalizado
fig,axes=plt.subplots(1,3,figsize=(18,5),sharey=True,sharex=True)
#fig.suptitle(r'Grafico de poblacion vs tiempo normalizado, con modelo salto de rana')
for i,mu in enumerate(mulist):
    tau,p,v=saltorana(1.0,5.0,mu,taumax,h)
    ax = axes[i]
    ax.plot(tau,p,label='Numero de presas(p)')
    ax.plot(tau,v,label='Numero de depredadores (d)')
    ax.set_title(r'$\mu='+str(mulist[i])+'$')
    ax.set_xlabel(r'Tiempo normalizado ($\tau$)')
    if i ==0:
        ax.set_ylabel('Poblaciones')
    ax.legend()
plt.xlim(0,40)
plt.show()
######################################## SEGUNDO GRAFICO SIN SALTO DE RANA
#def C(p,d,mu):
#   return (np.log(d)-d+ mu*(np.log(p)-p))
#vali=np.array([(0.5,1.0),(3.2,4.0),(0.1,3.0),(2.7,2.2),(1.0,1.0),(4.2,2.3),(0.7,0.3),(2.8,4.8),(1.5,4.1),(3.0,3.0),(2.0,2.0)])

fig,axes=plt.subplots(1,3,figsize=(18,5),sharex=True, sharey=True)
#fig.suptitle('Grafico de curvas de nivel de poblacion deperedadores vs presas')
p_grid=np.linspace(0.1,5.0,100)
v_grid=np.linspace(0.1,5.0,100)
P_mesh,V_mesh=np.meshgrid(p_grid,v_grid)
p0_rango=np.linspace(0.5,4.0,10)
v0_rango=np.linspace(0.5,4.5, 5)
Pi,Vi=np.meshgrid(p0_rango,v0_rango)
condicioni=np.vstack([Pi.ravel(), Vi.ravel()]).T
for i,mu in enumerate(mulist):
    ax = axes[i]
    Z=Cinvariante(P_mesh,V_mesh,mu)
    #co=ax.contourf(p,d,C(p,d,mu))    #este para poner con fondo 
    ax.contour(P_mesh,V_mesh,Z,levels=15,colors='black',linestyles='--',linewidths=1,alpha=0.6,)  
#este es para poner curvas, solo use este para la que mande  
    for p0, v0 in condicioni:
        # Calcular trayectoria
        tau, p_trayec, v_trayec = saltorana(p0, v0, mu, taumax, h)
        # Graficar (linea solida para numerica)
        ax.plot(p_trayec, v_trayec, color='blue', linewidth=1, alpha=0.6)
    ax.set_title(r'$\mu='+str(mu)+'$')
    ax.set_xlabel(r'Presas($p$)')
    ax.plot(0,0, markersize=8,marker='o' ,label='(0,0)',color='red')
    ax.plot(1,1,'ro',markersize=6, label='(1,1)')
    if i == 0:
       ax.set_ylabel(r'Depredadores ($v$)')
    ax.legend()
    ax.set_xlim(0,5)
    ax.set_ylim(0,5)
    ax.grid(True, linestyle=':', alpha=0.4)

#cbar=fig.colorbar(co,ax=axes[2])
#cbar.set_label('Valores de C(p,d)')rect=[0,0.03,1,0.95]
plt.tight_layout()
plt.show()
############################################## TERCER GRAFICO CON SALTO DE RANA
plt.figure(figsize=(8, 4))
tau, p, v = saltorana(2.0, 2.0, 1.0, 100, 0.001)
valoresC = Cinvariante(p, v, 1.0)

plt.plot(tau,valoresC, label=r'$C(\tau)$ numérico')

plt.xlabel(r'Tiempo normalizado $\tau$')
plt.ylabel(r'Valor de $C$')
# Ajustar límites para mostrar la escala del error numérico (zoom extremo)
prom_c = np.mean(valoresC)
print(prom_c)
plt.ylim(prom_c - 0.0001, prom_c + 0.0001)
plt.grid(True)
plt.legend()
plt.tight_layout()
#plt.savefig('Fig3_ValidacionInvariante.png', dpi=300)
plt.show()






#########################################
#vali=np.array([(0.5,1.0),(3.2,4.0),(0.1,3.0),(2.7,2.2),(1.0,1.0),(4.2,2.3),(0.7,0.3),(2.8,4.8),(1.5,4.1),(3.0,3.0),(2.0,2.0)])
#fig,axes=plt.subplots(1,3,figsize=(18,5),sharex=True, sharey=True)
#fig.suptitle('Grafico de curvas de nivel de poblacion deperedadores vs presas, con modelo salto de rana')
#p_grid=np.linspace(0.0001,5.0,1000)
#d_grid=np.linspace(0.0001,5.0,1000)
#p,d=np.meshgrid(p_grid,d_grid)
#for i in np.arange(0,3):
#    ax = axes[i]
#    co=ax.contourf(p,d,C(p,d,mulist[i]))     
#    ax.contour(p,d,C(p,d,mulist[i]),levels=80,linestyles='--',colors='white')    
    #cbar=fig.colorbar(co,ax=ax)
#    for n in np.arange(0,len(vali)):
#        tau,pn,dn=saltorana(vali[n,0],vali[n,1],mulist[i],40,0.001)
#        ax.plot(pn,dn,label=r'$(p,d)= ($'+str(vali[n,0])+','+str(vali[n,1])+r'$)$') #curvas de salto de rana
#    ax.set_title(r'Caso con $\mu=$'+str(mulist[i]))
#    ax.set_xlabel(r'Cantidad de presas($p$)')
#   ax.plot(0,0, markersize=8,marker='o' ,label='(0,0)',color='red')
#    ax.plot(1,1, markersize=8,marker='o', label='(1,1)')
#    ax.legend()
#    ax.legend(fontsize='xx-small')
#    ax.set_xlim(0,5)
#    ax.set_ylim(0,5)
#    ax.grid(True, linestyle=':', alpha=0.6)
#axes[0].set_ylabel(r'Cantidad de depredadores$(d)$')
#cbar=fig.colorbar(co,ax=axes[2])
#cbar.set_label('Valores de C(p,d)')
#plt.tight_layout(rect=[0,0.03,1,0.95])
#plt.show()
