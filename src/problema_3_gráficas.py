import numpy as np
import matplotlib.pyplot as plt

def factorial_numpy(N, dtype=np.int64):
    f = np.arange(N+1, dtype=dtype)
    f[0] = 1
    return f.cumprod(dtype=dtype)

def Catalan_numpy(N, dtype=np.int32):
    factoriales = factorial_numpy(2*(N-1), dtype=dtype)  # [0!, 1!, ..., 2*(N-1)!]
    Catalan_n = np.zeros(N, dtype=dtype)
    for i in range(N):
        numerador = factoriales[2*i]      # (2i)!
        denominador_1 = factoriales[i+1]  # (i+1)!
        denominador_2 = factoriales[i]    # i!
        Catalan_n[i] = numerador // (denominador_1 * denominador_2)
    return Catalan_n

def factorial(N):
    f = 1
    return [1 if n==0 else (f:=f*n) for n in range(N+1)]

def Catalan(N):
    factoriales = factorial(2*N)
    Catalan_list = [0] * N
    for i in range(N):
        numerador = factoriales[2*i]
        denominador_1 = factoriales[i+1]
        denominador_2 = factoriales[i]
        Catalan_list[i] = numerador // (denominador_1 * denominador_2)
    return Catalan_list

# Configuración
N = 15
n = np.arange(N)
C_lista = Catalan(N)

# Crear figura con subgráficas COMPARTIENDO EJES - TAMAÑO DE FIGURA AUMENTADO
fig, axes = plt.subplots(1, 3, figsize=(25, 8), sharex=True, sharey=True)

# Tipos de datos a comparar
dtypes = [np.int16, np.int32, np.int64]
titles = ['Enteros de 16 bits', 'Enteros de 32 bits', 'Enteros de 64 bits']

for idx, (dtype, title) in enumerate(zip(dtypes, titles)):
    ax = axes[idx]
    
    # Calcular valores con NumPy
    C_numpy = Catalan_numpy(N, dtype=dtype)
    
    # Graficar ambos métodos con marcadores más grandes
    ax.semilogy(n, C_lista, 'o', markersize=14, label="Primer método (enteros nativos)")
    ax.semilogy(n, C_numpy, 'd', markersize=12, color='red', 
                label=f"Segundo método ({dtype.__name__})")
    
    # Configurar ejes (solo el primero muestra etiquetas completas)
    if idx == 0:
        ax.set_ylabel('$C_{n}$', fontsize=26, fontweight='bold')
    ax.set_xlabel('n', fontsize=26, fontweight='bold')
    ax.set_title(title, fontsize=28, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=1.5)
    ax.legend(fontsize=20, loc='best', framealpha=0.9)  # DISMINUIDO de 22 a 20
    ax.tick_params(axis='both', which='major', labelsize=20)

# Ajustar diseño con más espacio
plt.tight_layout(pad=3.0)

# Guardar antes de mostrar
plt.savefig('grafica_1.pdf', format='pdf', bbox_inches='tight', dpi=300)

plt.show()
plt.show()
# Hecho con funciones desarrolladas por mi y las pedidas por el problema. Las gráficas estan hechas con inteligencia artificial para agilizar el trabajo.