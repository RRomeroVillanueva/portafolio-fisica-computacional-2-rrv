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

def x(p):
    return np.log(p)
def y(d):
    return np.log(d)

def fx(y):
    return 1-np.exp(y)
def fy(x,mu):
    return mu*(np.exp(x)-1)
def saltorana(p0,d0,mu,taumax,h):
    x_0=x(p0)
    y_0=y(d0)
    yn=np.zeros(int(taumax/h)+1)
    xn=np.zeros(int(taumax/h)+1)
    t_adim=np.arange(0,taumax+h,h)
    p_adim=np.zeros(int(taumax/h)+1)# se agrega un +1 ya que la division seria la cantidad de pasos en taumax, y entre cada paso hay 2 puntos,entonces faltaria tomar en cuenta el punto mas.
    d_adim=np.zeros(int(taumax/h)+1)
    p_adim[0]+=p0
    d_adim[0]+=d0
    xn[0]=x(p0)
    yn[0]=y(d0)
    for n in np.arange(0,len(yn)-1):
        yhm=yn[n]+(h/2)*fy(x(p_adim[n]),mu)
        xh=xn[n]+h*fx(yhm)
        yh=yhm+(h/2)*fy(xh,mu)
        xn[n+1]=xh
        yn[n+1]=yh
   # print(len(p_adim))
   # print(len(xn))
        p_adim[n+1]=np.exp(xn[n+1])
        d_adim[n+1]=np.exp(yn[n+1])
    return (t_adim,p_adim,d_adim)
mulist=np.array([0.5,1.0,5.0])
########################3   figura 1 de poblacion vs tiempo normalizado
fig,axes=plt.subplots(1,3,figsize=(18,5),sharey=True,sharex=True)
fig.suptitle(r'Grafico de poblacion vs tiempo normalizado, con modelo salto de rana')
for i in np.arange(0,3):
    tau,p,d=saltorana(1.0,5.0,mulist[i],40,0.001)
    ax = axes[i]
    ax.plot(tau,p,label='Numero de presas(p)')
    ax.plot(tau,d,label='Numero de depredadores (d)')
    ax.set_title(r'Caso con $\mu=$'+str(mulist[i]))
    ax.set_xlabel(r'Tiempo normalizado ($\tau$)')
    ax.set_ylabel('Poblaciones')
    ax.legend()
plt.xlim(0,40)
plt.show()
######################################## SEGUNDO GRAFICO SIN SALTO DE RANA
#def C(p,d,mu):
#   return (np.log(d)-d+ mu*(np.log(p)-p))
#vali=np.array([(0.5,1.0),(3.2,4.0),(0.1,3.0),(2.7,2.2),(1.0,1.0),(4.2,2.3),(0.7,0.3),(2.8,4.8),(1.5,4.1),(3.0,3.0),(2.0,2.0)])
#fig,axes=plt.subplots(1,3,figsize=(18,5),sharex=True, sharey=True)
#fig.suptitle('Grafico de curvas de nivel de poblacion deperedadores vs presas')
#p_grid=np.linspace(0.0001,5.0,1000)
#d_grid=np.linspace(0.0001,5.0,1000)
#p,d=np.meshgrid(p_grid,d_grid)
#for i in np.arange(0,3):
#    ax = axes[i]
    #co=ax.contourf(p,d,C(p,d,mulist[i]))    #este para poner con fondo 
#    co=ax.contour(p,d,C(p,d,mulist[i]),levels=8)  #este es para poner curvas, solo use este para la que mande  
#    ax.set_title(r'Caso con $\mu=$'+str(mulist[i]))
#    ax.set_xlabel(r'Cantidad de presas($p$)')
#    ax.plot(0,0, markersize=8,marker='o' ,label='(0,0)',color='red')
#    ax.plot(1,1, markersize=8,marker='o', label='(1,1)')
#    ax.legend()
#    ax.set_xlim(0,5)
#    ax.set_ylim(0,5)
#    ax.grid(True, linestyle=':', alpha=0.6)
#axes[0].set_ylabel(r'Cantidad de depredadores$(d)$')
#cbar=fig.colorbar(co,ax=axes[2])
#cbar.set_label('Valores de C(p,d)')
#plt.tight_layout(rect=[0,0.03,1,0.95])
#plt.show()
############################################## TERCER GRAFICO CON SALTO DE RANA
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
