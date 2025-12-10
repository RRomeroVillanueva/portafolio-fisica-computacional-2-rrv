import matplotlib.pyplot as plt
import numpy as np


#------------- Método de Shu y Osher -------------#

def Shu_Osher(f, r0, t, *args, **kwargs):
    """
    Método de Shu-Osher para la resolución de ecuaciones de la forma y'(t) = f(t, y).
    Implementación autónoma que no requiere la función _condiciones_iniciales.

    Si y(t) está definida, esta función retorna:
        y(t+dt) = y(t) + (1/6) * (K1 + K2 + 4K3)

    donde
        K1 = f(t, r(t))
        K2 = f(t + h, y + K1)
        K3 = f(t + h/2, y + (1/4)K1 + (1/4)K2)

    Argumentos
    ----------
    f  : (función) Función de al menos dos argumentos, `f(r,t, ...)`.
    r0 : (escalar o iterable) Condición inicial `r(t0)=r0` a tiempo `t=t0`.
    t  : (iterable) Lista de tiempos.
    **kwargs : Otros argumentos que serán pasados a la función `f`.

    Retorna
    -------
    y : Solución para cada instante de tiempo 't'. Es un arreglo de tamaño (t.size, r0.shape)
    """
    
    # Convertir condición inicial a array de NumPy
    r0 = np.asarray(r0)
    
    # Inicializar array de solución
    y = np.zeros((t.size, *r0.shape))
    y[0] = r0  # Asignar condición inicial
    
    # Calcular pasos de tiempo
    h = np.diff(t)
    
    # Iteración principal del método
    for n in range(t.size - 1):
        K1 = h[n] * f(t[n], y[n], **kwargs)
        K2 = h[n] * f(t[n] + h[n], y[n] + K1, **kwargs)
        K3 = h[n] * f(t[n] + 0.5 * h[n], y[n] + 0.25 * (K1 + K2), **kwargs)
        y[n + 1] = y[n] + (K1 + K2 + 4 * K3) / 6.0
    
    return y

# Este método es solo un esquema de Runge-Kutta de orden 3, por lo que basta con ajustar ligeramente el método de Runge-Kutta 4

#----------------------------------------------------------

# Función que caracteriza la ecuación diferencial normalizada
def X(t, movimiento, mu):
    x, y, vx, vy = movimiento
    v = np.array([vx,vy])
    return np.array([vx, vy, -mu*np.linalg.norm(v)*vx, -1 - mu*np.linalg.norm(v)*vy])


#----------------------------------------------------------

# Parámetros para la resolución de la ecuación diferencial

t_max = 10 # Tiempo máximo

dt = 0.001  # Distancia entre tiempos

N = int(t_max / dt) # Número de pasos

t = np.linspace(0, t_max, N) # tiempo a evaluar en la función X previamente definida

mu = 0 # Constante que representa el roce del proyectil con el aire

#----------------------------------------------------------

plt.figure(figsize=(12, 12))

# lista de ángulos a trabajar

a = [10, 15, 30, 35]

# Bucle for encargado de gráficar la trayectoria de los proyectiles a distintos ángulos

for angulo in a:
    alpha = np.radians(angulo)
    movimiento = Shu_Osher(X, [0, 0, np.cos(alpha), np.sin(alpha)], t, mu=mu)

# Aquí se filtran todos los puntos donde y es mayor o igual que 0.
# Cada punto donde y >= 0 se le asigna un valor booleano "True", tal que al momento de gráficar la ecuación diferencial solo se consideren los valores donde y >= 0
    filtro = movimiento[:,1] >= 0    

# Valores de x e y que cumplen la condición anteriormente mencionada
    x_f = movimiento[filtro, 0]
    y_f = movimiento[filtro, 1]

# Gráfica de la trayectoria para distintos ángulos    
    plt.plot(x_f, y_f, label=f'{angulo}°', linewidth=2)

# Parámetros visuales de la gráfica
plt.xlabel('Distancia $\\tilde{x}$', size=16)
plt.ylabel('Altura $\\tilde{y}$', size=16)
plt.title(f'Solución Exacta ($\\tilde{{\\mu}} = ${mu})', fontsize=18)
plt.legend(fontsize=15)
plt.grid(True)

plt.show()

# GRÁFICA 2: Energía mecánica vs tiempo (COMPLEMENTARIA)
plt.figure(figsize=(12, 5))


