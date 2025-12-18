import numpy as np                  #   Librería de numpy, para trabajar con arreglos de datos. 
import matplotlib.pyplot as plt     #   Librería para trabajar con gráficas.


#======================== Primera definición de factorial ========================#

def factorial(N):
    
    """Retorna una lista de factoriales desde 0! hasta N!. Por ejemplo:
    factorial(5) -> [1, 1, 2, 6, 24, 120]
    """
    f = 1 # note el uso del operador walrus := a continuación
    return [1 if n==0 else (f:=f*n) for n in range(N+1)]


#======================= Segunda definición de factorial =========================#


def factorial_numpy(N, dtype=np.int32):
    
    """Retorna un arreglo de numpy de factoriales desde 0! hasta N!.
    El argumento ‘dtype‘ controla la precisión. Ejemplos:
    factorial_numpy(5) -> array([1, 1, 2, 6, 24, 120], dtype=int32)
    factorial_numpy(5, dtype=np.int64) -> array([1, 1, 2, 6, 24, 120], dtype=int64)
    """
    f = np.arange(N+1)
    f[0] = 1
    return f.cumprod(dtype=np.int32)

#=================================================================================#

#   Para el trabajo de las series ocuparemos las siguientes funciones que determinan los N primeros números de Catalán según la definición de factorial que quiera utilizar

def Catalan(N):
    """
    Retorna una lista con los primeros N números de Catalán usando la fórmula factorial.
    Esta función usa la primera definición de factorial, trabajando con Python nativo.
    
    Ejemplo:
    Catalan(4) -> [1, 1, 2, 5]
    
    Optimización: Calcula una sola vez la lista de factoriales hasta (2N)!
    """
    # Calcular UNA VEZ todos los factoriales necesarios
    factoriales = factorial(2*N)  # Lista: [0!, 1!, 2!, ..., (2N)!]
    
    Catalan_list = [0] * N  # Creación de lista para resultados
    
    for i in range(N):
        # Extraer los valores directamente de la lista precalculada
        numerador = factoriales[2*i]        # (2i)!
        denominador_1 = factoriales[i+1]    # (i+1)!
        denominador_2 = factoriales[i]      # i!
        
        Catalan_list[i] = numerador // (denominador_1 * denominador_2)
    
    return Catalan_list


def Catalan_numpy(N, dtype=np.int32):
    """
    Retorna un arreglo de NumPy con los primeros N números de Catalán.
    Esta función usa la segunda definición de factorial, trabajando con NumPy.
    
    Ejemplo:
    Catalan_numpy(4) -> array([1, 1, 2, 5], dtype=int32)
    
    Optimización: Calcula una sola vez el arreglo de factoriales hasta 2*(N-1)!
    Nota: dtype controla la precisión (16, 32, 64 bits)
    """
    # Calcular UNA VEZ todos los factoriales necesarios
    # Necesitamos factoriales hasta 2*(N-1) para calcular hasta C_{N-1}
    factoriales = factorial_numpy(2*(N-1), dtype=dtype)  # [0!, 1!, ..., 2*(N-1)!]
    
    Catalan_n = np.zeros(N, dtype=dtype)  # Creación de arreglo para resultados
    
    for i in range(N):
        # Extraer los valores directamente del arreglo precalculado
        numerador = factoriales[2*i]        # (2i)!
        denominador_1 = factoriales[i+1]    # (i+1)!
        denominador_2 = factoriales[i]      # i!
        
        Catalan_n[i] = numerador // (denominador_1 * denominador_2)
    
    return Catalan_n


def Catalan_r(N):

    """Retorna un arreglo de numpy, con los primeros N números de Catalán.
    Esta función usara la relación de recurrencia ya definida, trabajando
    con la librería de numpy. Ejemplo:
    Catalan_r(4) -> [1, 1, 2, 5]
    """

    catalan_r = np.zeros(N+1, dtype=np.int32)   #   Arreglo de ceros para efectuar los siguientes cálculos
    catalan_r[0] = 1            #   Definiendo la condición inicial de la serie
    
    for i in range(N):          #   Bucle for para efectuar el cálculo de la relación de recurrencia respectiva

        catalan_r[i+1] = ((4*i + 2)/(i + 2))*catalan_r[i]   #

    return catalan_r[:N]



#================================ Gráfica C_n vs n, usando las 2 funciones ya definidas =================================#

        
def grafica_Catalan(N):
    """Función que grafíca los números de Catalan vs n para un N dado"""
    
    n = np.arange(N)                # "Eje X" 
    C_n = np.array(Catalan(N))      # "Eje Y"    
    C_n_numpy = Catalan_numpy(N)

    plt.semilogy(n, C_n, "o", label="Usando la primera definición de factorial")       # Gráfico de puntos con el eje y en escala semi-logarítmica. Primera definición de factorial            

    plt.semilogy(n, C_n_numpy, "d", color='red', label="Usando la segunda definición de factorial")   # Segunda definición de factorial

    plt.xlabel('n') #   Etiqueta eje x

    plt.ylabel('$C_{n}$') # Etiqueta eje y

    plt.title('Números de Catalán vs n') # Titulo

    plt.grid(True) #    Grilla

    plt.legend() #  Leyenda, que significa cada punto

    plt.show()


#=============================== Gráfica comparativa, inciso b) del problema ============================================#

def grafica_Catalan_r(N):
    """
    Grafica los primeros N números de Catalan, comparando el método
    de recurrencia con el método de factoriales (usando enteros de 32 bits).
    """
    n = np.arange(N)  # EJE X CORREGIDO: Secuencia [0, 1, 2, ..., N-1]

    C_n_recurrence = Catalan_r(N)        # Método 1: Recurrencia
    C_n_factorial = Catalan_numpy(N, dtype=np.int32)  # Método 2: Factorial

    plt.figure(figsize=(10, 8))
    plt.semilogy(n, C_n_recurrence, "o", markersize=8, label="Relación de recurrencia")
    plt.semilogy(n, C_n_factorial, "d", markersize=8, color='red', label="Definición factorial - uso de dtype = np.int32")

    plt.xlabel('n', fontsize=22)
    plt.ylabel('$C_{n}$', fontsize=22)
    
    # AGREGAR ESTA LÍNEA PARA AGRANDAR LOS NÚMEROS DE LOS EJES:
    plt.tick_params(axis='both', which='major', labelsize=16)
    
    plt.grid(True)
    plt.legend(fontsize=18) 

    # Guardar la figura
    plt.savefig('grafica_2.pdf', format='pdf',
                bbox_inches='tight', dpi=300)
    plt.show()
#=============================== Verificación comportamiento asintótico, inciso c) del problema ============================================#

def asintótico(N):
    """
    Función que grafica los números de Catalan dados por la relación de recurrencia,
    junto con los dados por la expresión que modela el comportamiento 
    asintótico de la serie de Catalan.
    """
    
    n = np.arange(1, N)  # Rango en donde se gráfica la función, obviando el término n = 0.
            
    C_n = Catalan_r(N)[1:]  # Números de Catalan considerando la función usa la relación de recurrencia dada

    C_aproximación = (4**n) / (n**1.5 * np.sqrt(np.pi))  # Aproximación dada para comprobar comportamiento asintótico de C_n

    plt.figure(figsize=(10, 8))
    
    plt.semilogy(n, C_n, 'bo-', label='$C_n$ (Real)')  # Gráfica de C_n
    plt.semilogy(n, C_aproximación, 'ro--', label='$4^n/(n^{3/2}\sqrt{\pi})$ (Aproximación)')  # Gráfica de la aproximación 

    plt.xlabel('n', fontsize=22)  # Etiqueta eje x
    plt.ylabel('$C_{n}$', fontsize=22)  # Etiqueta eje y
    
    # AUMENTAR TAMAÑO DE LOS NÚMEROS EN LOS EJES
    plt.tick_params(axis='both', which='major', labelsize=16)
    
    plt.grid(True)  # Grilla
    plt.legend(fontsize=15)  # Leyenda, a que corresponde cada línea

    # Guardar la figura con el nombre solicitado
    plt.savefig('grafica_3.pdf', format='pdf', bbox_inches='tight', dpi=300)
    plt.show()



###################### Error relativo para la verificación del comportamiento asintótico de C_n ###################### 

#=============================== Cálculo del error relativo - Comportamiento asintótico ============================================#

def error_asintotico(N):
    """Función que calcula y gráfica el error relativo entre los números de Catalan
       calculados por la relación de recurrencia y la aproximación asintótica.
    """
    
    n = np.arange(1, N)  # Rango de valores de n, excluyendo n = 0
    
    # Valores reales de los números de Catalan (excluyendo C₀)
    C_real = Catalan_r(N)[1:]  
    
    # Aproximación asintótica de los números de Catalan
    C_aprox = (4**n) / (n**1.5 * np.sqrt(np.pi))
    
    # Cálculo del error relativo entre valores reales y aproximación
    error_relativo = np.abs(C_real - C_aprox)/C_real
    
    # Gráfica del error relativo en función de n

    plt.plot(n, error_relativo, 's-', 
                label='Error relativo')  # Gráfica del error relativo
    
    plt.xlabel('n')                         # Etiqueta eje x
    plt.ylabel('Error relativo')            # Etiqueta eje y  
    plt.grid(True)               # Grilla 
    plt.legend()                 # Leyenda
        
    plt.savefig('grafica_4.pdf', format='pdf', bbox_inches='tight', dpi=300)

    plt.show()
    

















# Trabajamos con funciones para poder separar y organizar mejor, cada inciso del problema.



#grafica_Catalan(15) # Descomentar esta linea de código para comprobar el inciso a) del problema. 


#grafica_Catalan_r(15) # Descomentar esta linea de código para comprobar el inciso b) del problema.


#asintótico(15)         # Descomentar estas linea de código para comprobar el inciso c) del problema.
error_asintotico(19)


# Pruebas de cada una de las funciones.

print(f"Prueba de que la función Catalán definida con herramientas nativas de python funciona : {Catalan(15)}")  
print(f"Prueba de que la función Catalán trabajada con numpy funciona (parcialmente): {Catalan_numpy(15)}") # OVERFLOW, aparentemente desde N = 12, N = 8 y N = 5. Dependiendo de la precisión utilizada
print(f"Prueba de que el cálculo de los números de Catalán por medio de la relación de recurrencia, funciona: {Catalan_r(15)}")
