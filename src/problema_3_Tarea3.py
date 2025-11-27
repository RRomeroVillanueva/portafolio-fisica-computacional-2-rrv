import numpy as np
import matplotlib.pyplot as plt
from FindRoots import Biseccion, Secante

#================ Energía Potencial ================#

def u(theta, beta):
    return np.cos(theta) + beta*(np.sin(theta))**2

#================ Derivada Numérica ================#

def deriv_centrada(f, x, h=1e-3, **kwargs):
    return (f(x + h, **kwargs) - f(x - h, **kwargs)) / (2 * h)

#================ Gráficas de u'(theta) ================# a)

# Parámetros de la gráfica

theta_rango = np.linspace(0, np.pi/2, 100)  # 0 ≤ theta ≤ pi/2

betas = np.linspace(0, 0.9, 10)  # 10 valores de beta entre 0 y 1


plt.figure(figsize=(14, 10)) 
# Grafica de la derivada numérica para cada beta

for beta in betas:

    # Calcular la derivada numérica u'(theta)
    du = deriv_centrada(u, theta_rango, beta=beta)

    # Graficar cada una de las derivadas 

    plt.plot(theta_rango, du, linewidth=2.5, label=f'β = {beta:.1f}')

# Parámetros visuales de la gráfica 
plt.xlabel('$\\theta$', fontsize=18)  
plt.ylabel("$u'(\\theta)$", fontsize=18)   
plt.title('Derivada numérica del potencial $u(\\theta)$ para $0 \\leq \\theta \\leq \\pi/2$',fontsize=18) 
plt.legend(fontsize=18, loc='upper right')  
plt.grid(True, alpha=0.3)
plt.xlim(0, np.pi/2)
plt.axhline(y=0, color='black', linestyle='-', linewidth=3, alpha=0.7)
# Añadir etiquetas a los ejes en términos de pi
plt.xticks([0, np.pi/6, np.pi/4, np.pi/3, np.pi/2], 
           ['0', 'π/6', 'π/4', 'π/3', 'π/2'], fontsize=14)

plt.yticks(fontsize=14)  

plt.tight_layout()
plt.show()


#================ Búsqueda de ceros para  0.9 > Beta > 0.5  ================# b)

# Lista para guardar los ceros encontrados
ceros_numericos = []

for beta in [0.6, 0.7, 0.8, 0.9]:
    # Definir la función derivada para este beta específico
    def du_theta(theta):
        return deriv_centrada(u, theta, beta=beta) 
    
    # Búsqueda de ceros usando el método de la Bisección
    ceros = Biseccion(du_theta, 0, np.pi/2)

    print(f"Beta = {beta}: Ceros encontrados = {ceros}")
    
    #---------------------------------------------------------------------------
    
    # Aquí se guardan los ceros encontrados
    ceros_numericos.extend(ceros)
    #---------------------------------------------------------------------------

#================ Gráfica de raíces (Familia de puntos que cumplen la condición de raíz)  ================# c)




B = np.linspace(0.5, 1, 100)  # Notar que la gráfica de las raíces solo está bien definida para Beta > 0.5

def theta_nt(beta):
    return np.arccos(1/(2*beta))

plt.figure(figsize=(10, 6))

plt.plot(B, theta_nt(B), 'c-', linewidth=3, label='$\\theta_{nt}^{*} = \\arccos(1/2\\beta)$')
plt.plot([0.6, 0.7, 0.8, 0.9], ceros_numericos, 'ro', markersize=7, label='$\\theta_{nt}$ calculado para $\\beta = 0.6, 0.7, 0.8, 0.9$')

plt.xlabel('$\\beta$', fontsize=16)
plt.ylabel('$\\theta_{nt}^{*}$', fontsize=16)
plt.title('Relación: $\\theta_{nt}^{*}$ vs $\\beta$', fontsize=18)
plt.grid(True)

# Línea de referencia 
plt.axvline(x=0.5, color='m', linestyle='--', alpha=0.7, label='$\\beta$ = 0.5')

# Etiquetas en términos de pi
plt.yticks([0, np.pi/12, np.pi/6, np.pi/4, np.pi/3], 
           ['0', 'π/12', 'π/6', 'π/4', 'π/3'])

plt.legend(fontsize=16)
plt.xlim(0.45, 1.0)
plt.tight_layout()
plt.show()



#d
# Función para calcular la segunda derivada numérica usando el método de diferencias finitas centradas
def deriv_centrada_segunda(f, x, h=1e-5, **kwargs):
    """Segunda derivada numérica usando diferencias finitas centradas"""
    return (f(x + h, **kwargs) - 2 * f(x, **kwargs) + f(x - h, **kwargs)) / (h**2)

# CORRECCIÓN: Definir el rango completo de beta desde 0 hasta 1
betas = np.linspace(0.0, 1.0, 100)

# Listas para almacenar los resultados de las segundas derivadas
u_seg_0 = []   # Aquí guardaremos u''(0) para cada beta
u_seg_nt = []  # Aquí guardaremos u''(theta_nt) para cada beta

# Bucle principal que recorre todos los valores de beta
for beta in betas:
    # Calcular la segunda derivada en theta = 0 para el beta actual
    u0 = deriv_centrada_segunda(u, 0.0, beta=beta)
    u_seg_0.append(u0)
    
    # Solo buscamos theta_nt para beta > 0.5 porque solo existe en ese rango
    if beta > 0.5:
        # Definir la función derivada primera para este beta específico
        def du_theta(theta):
            return deriv_centrada(u, theta, beta=beta)
        
        # Encontrar los ceros de la derivada primera usando el método de bisección
        ceros = Biseccion(du_theta, 0.1, np.pi/2)
        
        # Si encontramos ceros, calculamos la segunda derivada en theta_nt
        if ceros:
            theta_nt = ceros[0]  # Tomamos el primer cero encontrado
            u_nt = deriv_centrada_segunda(u, theta_nt, beta=beta)
            u_seg_nt.append(u_nt)
        else:
            # Si no encontramos ceros, guardamos un valor NaN
            u_seg_nt.append(np.nan)
    else:
        # Para beta <= 0.5, theta_nt no existe, así que guardamos NaN
        u_seg_nt.append(np.nan)

plt.figure(figsize=(10, 6))

plt.plot(betas, u_seg_0, label='$u^{\prime\prime}(0)$', linewidth=2)

plt.plot(betas, u_seg_nt, label='$u^{\prime\prime}(\\theta_{nt})$', linewidth=2)

plt.axhline(y=0, color='black', linestyle='-', alpha=0.5)

plt.axvline(x=0.5, color='red', linestyle='--', alpha=0.7)

plt.xlabel('$\\beta$', fontsize=18)
plt.ylabel('$u^{\prime\prime}(\\theta)$', fontsize=18)

plt.title('Estabilidad de puntos de equilibrio: $u^{\prime\prime}(0)$ y $u^{\prime\prime}(\\theta_{nt})$', fontsize=18)

plt.legend(fontsize=18)

plt.grid(True)

plt.tight_layout()

plt.show()