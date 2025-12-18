import numpy as np
import matplotlib.pyplot as plt
from InterpolacionLagrange import InterpolacionLagrange

# La función InterpolacionLagrange calcula el polinomio interpolante que pasan por los puntos (xi, yi)

# a) Algoritmo de integración numérica mediante el método de Simpson 1/3:

def Simpson(f, a, b, N):
    if N % 2 == 0:
    # Aquí se asegura que la cantidad de nodos sea impar 
        N += 1   
    # Nodos y su evaluación en f    
    x = np.linspace(a, b, N)    
    y = f(x)
    
    h = (b - a) / (N - 1)
    # Índices de los tres grupos de puntos
    
    s = y[0] + y[-1]  # extremos

    # Puntos impares (1, 3, 5, ...)
    s += 4 * np.sum(y[1:-1:2])
    # Puntos pares internos (2, 4, 6, ...) 
    s += 2 * np.sum(y[2:-2:2])
    return (h / 3) * s

# Ahora, desarrollaremos la función que definirá al polinomio de Legendre, 
# dentro de este se resuelve la integral que está dentro del polinomio

def P_n(n, x, N=13):
    try:
        # Intentar iterar sobre x
        resultados = []
        for xi in x:
            # Función interna para xi escalar
            def integrando(phi):
                z = xi + 1j * np.sqrt(1 - xi**2) * np.cos(phi)
                return np.real(z**n)
            
            integral = Simpson(integrando, 0, 2*np.pi, N=N)
            resultados.append(integral / (2 * np.pi))
        return np.array(resultados)
    
    except TypeError:
        # x no es iterable (escalar)
        def integrando(phi):
            z = x + 1j * np.sqrt(1 - x**2) * np.cos(phi)
            return np.real(z**n)
        
        integral = Simpson(integrando, 0, 2*np.pi, N=N)
        return integral / (2 * np.pi)

#================ Gráficas de P_n(x) ================#

# Crear array de valores x para evaluar
x = np.linspace(-1, 1, 100)

# Lista de colores para diferenciar las curvas
colores = ['blue', 'red', 'green', 'orange', 'purple', 'brown']

# Bucle para calcular y graficar cada P_n(x)
for n in range(1, 7):  
    # Para cada x, se evalúa la integral con Simpson
    y = np.zeros(100)
    
    for i, xi in enumerate(x):
        # Evaluar P_n en este punto específico
        y[i] = P_n(n, xi)    
    # Grafica
    plt.plot(x, y, color=colores[n-1], linewidth=2, label=f'$P_{{{n}}}(x)$')


#=================================================

plt.xlabel('$x$', fontsize=16)
plt.ylabel('$P_n(x)$', fontsize=16)
plt.grid(True, alpha=0.3, linestyle='--')
plt.axhline(y=0, color='black', linewidth=0.8, alpha=0.5)
plt.axvline(x=0, color='black', linewidth=0.8, alpha=0.5)
plt.ylim(-1.1, 1.1)
plt.legend(loc='best', fontsize=16, ncol=2)
plt.tight_layout()
plt.show()



#=================================================

from scipy.special import legendre

# b) Interpolación de P_n(x)

def nodos(n, N=26):
    """
    Evalúa P_n(x) en 7 nodos equiespaciados.
    
    Parámetros:
    n: grado del polinomio de Legendre
    N: número de puntos para integración Simpson (default=13)
    
    Retorna:
    x: array de 7 nodos equiespaciados en [-1, 1]
    y: valores de P_n(x) evaluados en los nodos
    """
    # Generar 7 nodos fijos equiespaciados como especifica el problema
    x = np.linspace(-1, 1, 7)
    # Evaluar P_n(x) en cada nodo usando Simpson
    y = np.array([P_n(n, xi, N=N) for xi in x])
    return x, y

# Rango de grados del polinomio
n = range(1, 7)

# Listas para almacenar coeficientes
coef_interpolados = []  # Coeficientes de la interpolación de Lagrange
coef_exactos = []       # Coeficientes exactos de los polinomios de Legendre
polinomios_interpolados = []  # Para guardar los polinomios completos

# Calcular coeficientes para cada polinomio 
for i in n:
    # Obtener nodos y valores de P_n(x)
    x, y = nodos(i)
    
    # Interpolación de Lagrange con 7 nodos
    pol = InterpolacionLagrange(x, y)
    polinomios_interpolados.append(pol)  # Guardar polinomio completo
    
    # Obtener todos los coeficientes del polinomio de grado i
    # Si el polinomio tiene menos coeficientes que i+1, rellenar con ceros
    coef_actual = pol.coef
    if len(coef_actual) < i+1:
        coef_actual = np.pad(coef_actual, (0, i+1-len(coef_actual)), 'constant')
    coef_interpolados.append(coef_actual[:i+1])
    
    # Coeficientes exactos de Legendre (invertir orden para que coincida)
    coef_exacto = legendre(i).coef[::-1]
    # Asegurar que tenga i+1 coeficientes
    if len(coef_exacto) < i+1:
        coef_exacto = np.pad(coef_exacto, (0, i+1-len(coef_exacto)), 'constant')
    coef_exactos.append(coef_exacto[:i+1])

# Tabla comparativa de coeficientes
print("\n" + "=" * 92)
print("TABLA COMPARATIVA DE COEFICIENTES")
print("=" * 92)
print("n | Grado | Coeficiente Exacto | Coeficiente Interpolado | Error Absoluto")
print("-" * 92)

for idx, grado_polinomio in enumerate(n):
    print(f"\n--- Polinomio P_{grado_polinomio}(x) (todos los {grado_polinomio+1} coeficientes) ---")
    
    interp = coef_interpolados[idx]  # Coeficientes interpolados
    exact = coef_exactos[idx]        # Coeficientes exactos
    
    # Mostrar TODOS los coeficientes, incluyendo ceros
    for potencia in range(grado_polinomio + 1):
        coef_interp = interp[potencia] if potencia < len(interp) else 0.0
        coef_exact = exact[potencia] if potencia < len(exact) else 0.0
        error = abs(coef_exact - coef_interp)
        
        # Mostrar con formato, independientemente del valor
        print(f"{grado_polinomio:2d} | x^{potencia:<2} | {coef_exact:12.8f} | {coef_interp:12.8f} | {error:12.2e}")
