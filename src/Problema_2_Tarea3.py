import numpy as np
import matplotlib.pyplot as plt
from FindRoots import NewtonRaphson


def EulerImplicito(f, df, x0, t, h, tol=1e-10):
    """
    Resuelve dx/dt = f(x) usando método implícito de Euler con Newton-Raphson
    
    Parámetros:
    f: función f(x) de la EDO dx/dt = f(x).
    df: derivada de f(x).
    x0: condición inicial x(0) = x0.
    t: [t_inicial, t_final].
    h: paso de tiempo.
    tol: tolerancia para convergencia de Newton-Raphson.
   
    Retorna:
    tiempo: array de tiempos
    x: array de solución numérica
    """
    
    # Inicializar arrays de tiempo y solución
    t0, tf = t  # Caracterizando los valores inicial y final del tiempo
    n = int((tf - t0) / h) + 1  # Número de pasos en el intervalo de tiempo
    tiempo = np.linspace(t0, tf, n) # Intervalo de tiempo con el que trabajaremos
    x = np.zeros(n) # Arreglo de ceros que guardaran la solución final
    x[0] = x0   # Condición inicial del arreglo

    # Por cada iteración definimos las siguientes funciones:
    for i in range(n-1):
        # g(x) = x_n + h*f(x) - x
        def g(x_k):
            return x[i] + h * f(x_k) - x_k
    
        # g'(x) = h*f'(x) - 1
        def dg(x_k):
            return h * df(x_k) - 1
        
        # Valor actual del tiempo
        x_k = x[i]
        
        # Solución implícita usando Newton-Raphson
        x_k1 = NewtonRaphson(g, dg, x_k, tol=tol)

        # Aquí se guarda la solución por cada paso temporal
        x[i+1] = x_k1

    return tiempo, x

# Método explicito de Euler. Similar al esquema anterior pero sin necesidad de una búsqueda de ceros por cada iteración
def EulerExplicito(f, x0, t, h):
    """
    Método de Euler explícito para ecuaciones de la forma dx/dt = f(x)
    
    Argumentos
    ----------
    f  : (función) Función f(x) de la EDO dx/dt = f(x)
    x0 : (escalar) Condición inicial x(0) = x0
    t  : [t_inicial, t_final]
    h  : paso de tiempo
    
    Retorna
    -------
    tiempo : array de tiempos
    x : Solución para cada instante de tiempo
    """
    t0, tf = t
    n = int((tf - t0) / h) + 1
    tiempo = np.linspace(t0, tf, n)
    x = np.zeros(n)
    x[0] = x0
    
    # Iteración del método para cada paso temporal
    for i in range(n-1):
        x[i+1] = x[i] + h * f(x[i])
    
    return tiempo, x


# Funciones a trabajar del problema de decaimiento exponencial
def f(x):
    return -5*x

def df(x):
    return -5

# Resolver la EDO con ambos métodos
tiempo_imp, solucion_imp = EulerImplicito(f, df, x0=1, t=[0, 2], h=0.1)
tiempo_exp, solucion_exp = EulerExplicito(f, x0=1, t=[0, 2], h=0.1)


# Solución exacta para la comparación
def solucion_exacta(t):
    return np.exp(-5 * t)
exacta = solucion_exacta(tiempo_imp)
    

# Calculo de los errores de ambos métodos para su comparación
error_imp_vs_exacta = np.abs(solucion_imp - exacta)
error_exp_vs_exacta = np.abs(solucion_exp - exacta)

# Gráfica comparativa entre las 3 soluciones
plt.figure(figsize=(14, 10))
    
# Gráfica de las soluciones numéricas
plt.plot(tiempo_imp, solucion_imp, 'ro-', linewidth=2, markersize=8, label='Euler Implícito')
plt.plot(tiempo_exp, solucion_exp, 'gs-', linewidth=2, markersize=6, label='Euler Explícito')
    
# Gráfica de la solución exacta
t_fino = np.linspace(0, 2, 100)
exacta_fino = solucion_exacta(t_fino)
plt.plot(t_fino, exacta_fino, 'b-', linewidth=3, label='Solución Exacta')
    
plt.xlabel('Tiempo $(t)$', fontsize=20)
plt.ylabel('$x(t)$', fontsize=20)
plt.title('Comparación de Métodos: Solución de $dx/dt = -5x$', fontsize=22, pad=20)
plt.legend(fontsize=18)
plt.grid(True)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)
plt.tight_layout()
plt.show()
    
# Gráfica de los 2 métodos (Comparación de los errores absolutos con respecto a la solución analítica)
plt.figure(figsize=(14, 10))

plt.plot(tiempo_imp, error_imp_vs_exacta, 'r-', linewidth=3, marker='o', markersize=6, label='Error del Método Implícito vs Solución Exacta')
plt.plot(tiempo_exp, error_exp_vs_exacta, 'g-', linewidth=3, marker='s', markersize=6, label='Error del Método Explícito vs Solución Exacta')
plt.xlabel('Tiempo $(t)$', fontsize=20)
plt.ylabel('Error absoluto', fontsize=20)
plt.title('Error de Métodos Numéricos vs Solución Exacta', fontsize=22, pad=20)
plt.legend(fontsize=18)
plt.grid(True)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)

plt.tight_layout()
plt.show()