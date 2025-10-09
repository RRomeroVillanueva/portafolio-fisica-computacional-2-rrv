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


def factorial_numpy(N, dtype=np.int64):
    
    """Retorna un arreglo de numpy de factoriales desde 0! hasta N!.
    El argumento ‘dtype‘ controla la precisión. Ejemplos:
    factorial_numpy(5) -> array([1, 1, 2, 6, 24, 120], dtype=int32)
    factorial_numpy(5, dtype=np.int64) -> array([1, 1, 2, 6, 24, 120], dtype=int64)
    """
    f = np.arange(N+1, dtype=np.int64)
    f[0] = 1
    return f.cumprod(dtype=np.int64)

#=================================================================================#

#   Para el trabajo de las series ocuparemos las siguientes funciones que determinan los N primeros números de Catalán según la definición de factorial que quiera utilizar

def Catalan(N):

    """Retorna una lista, con los primeros N números de Catalán.
    Este función usara la primera definición de factorial, trabajando
    con instrucciones nativas de Python. Ejemplo:
    Catalan(4) -> [1, 1, 2, 5]
    """

    Catalan = [0] * N   # Creación de lista de N elementos.

    for i in range(N):  # Bucle for para realizar los cálculos de la serie.

    # Dado que al trabajar con listas no tenemos herramientas muy cómodas para efectuar cálculos, por medio de la primera 
    # definición de factorial, realizamos los cálculos respectivos por partes, considerando el ultimo elemento
    # de la lista generada por la función "factorial()" evaluada en la variable iterable "i".

        numerador = factorial(2*i)[-1]  # Numerador de la serie.

        denominador_1 = factorial(i+1)[-1]  # Factor parte del denominador de la serie.

        denominador_2 = factorial(i)[-1]     # Factor que también es parte del denominador de la serie.
        
        Catalan[i] = numerador // (denominador_1 * denominador_2)  # Calculo de la serie, generación de la lista que contiene los N primeros números de Catalán.
    return Catalan 

#   La división "//" corresponde a una división entera, el resultado obtenido del calculo anterior, retornara en una lista de números enteros. 

print(f"Prueba de que la función Catalán definida con herramientas nativas de python funciona : {Catalan(15)}")  #  Prueba.  :)


def Catalan_numpy(N):
   
    """Retorna un arreglo de numpy, con los primeros N números de Catalán.
    Esta función usara la segunda definición de factorial, trabajando
    con la librería de numpy. Ejemplo:
    Catalan_numpy(4) -> [1, 1, 2, 5]
    """
    Catalan_n = np.zeros(N, dtype=np.int64)  # Creación de arreglo para efectuar los siguientes cálculos. Comando dtype para ajustar el tipo de entero a trabajar
    
    for i in range(N):
    
    # Trabajando por separado el cálculo de la serie, debido a que debemos trabajar con el ultimo elemento del arreglo generado por la función "factorial_numpy"

        numerador = factorial_numpy(2*i)[-1]  # Numerador de la serie.

        denominador_1 = factorial_numpy(i+1)[-1]  # Factor parte del denominador de la serie.

        denominador_2 = factorial_numpy(i)[-1]     # Factor que también es parte del denominador de la serie.

        Catalan_n[i] = numerador // (denominador_1 * denominador_2)

    return Catalan_n  

print(f"Prueba de que la función Catalán trabajada con numpy funciona (parcialmente): {Catalan_numpy(15)}")     # Prueba


def Catalan_r(N):

    """Retorna un arreglo de numpy, con los primeros N números de Catalán.
    Esta función usara la relación de recurrencia ya definida, trabajando
    con la librería de numpy. Ejemplo:
    Catalan_r(4) -> [1, 1, 2, 5]
    """

    catalan_r = np.zeros(N+1, dtype=np.int64)   #   Arreglo de ceros para efectuar los siguientes cálculos
    catalan_r[0] = 1            #   Definiendo la condición inicial de la serie
    
    for i in range(N):          #   Bucle for para efectuar el cálculo de la relación de recurrencia respectiva

        catalan_r[i+1] = ((4*i + 2)/(i + 2))*catalan_r[i]   #

    return catalan_r[:N]


print(f"Prueba de que el cálculo de los números de Catalán por medio de la relación de recurrencia, funciona: {Catalan_r(15)}")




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

    """Función que grafíca los números de Catalan vs n para un N dado,
       comparando la relación de recurrencia definida con los números
       de Catalan calculados haciendo uso de la función "factorial_numpy"
    """
    
    n = np.arange(N)        # "Eje X" 
    C_n = Catalan_r(N)      # "Eje Y"    
    C_n_numpy = Catalan_numpy(N)

    plt.semilogy(n, C_n, "o", label="Usando la relación de recurrencia definida")       # Gráfico de puntos con el eje y en escala semi-logarítmica. Relación de recurrencia           

    plt.semilogy(n, C_n_numpy, "d", color='red', label="Usando la segunda definición de factorial")   # Segunda definición de factorial

    plt.xlabel('n') #   Etiqueta eje x

    plt.ylabel('$C_{n}$') # Etiqueta eje y

    plt.title('Números de Catalán vs n') # Titulo

    plt.grid(True) #    Grilla

    plt.legend() #  Leyenda, que significa cada punto

    plt.show()



#=============================== Verificación comportamiento asintótico, inciso c) del problema ============================================#

def asintótico(N):

    """Función que grafíca los números de Catalán dados por la relación de recurrencia,
    junto con los dados por la presunta expresión que modela el comportamiento 
    asintótico de la serie de Catalan dada.
    """
    
    n = np.arange(1, N) # Rango en donde se gráfica la función, obviando el termino n = 0.
            
    C_n = Catalan_r(N)[1:]  # Números de Catalán considerando la función usa la relación de recurrencia dada

    C_aproximación = (4**n) / (n**1.5 * np.sqrt(np.pi)) # Aproximación dada para comprobar comportamiento asintótico de C_n

    plt.semilogy(n, C_n, 'bo-', label='$C_n$ (Real)')   # Gráfica de C_n

    plt.semilogy(n, C_aproximación, 'ro--', label='$4^n/(n^{3/2}\sqrt{\pi})$ (Aproximación)') # Gráfica de la aproximación 

    plt.xlabel('n') #   Etiqueta eje x

    plt.ylabel('$C_{n}$') # Etiqueta eje y

    plt.title('Números de Catalán vs n') # Titulo

    plt.grid(True) #    Grilla

    plt.legend() #  Leyenda, a que corresponde cada linea

    plt.show()


# Trabajamos con funciones para poder separar y organizar mejor, cada inciso del problema.



# grafica_Catalan(15) # Descomentar esta linea de código para comprobar el inciso a) del problema. 


# grafica_Catalan_r(15) # Descomentar esta linea de código para comprobar el inciso b) del problema.


# asintótico(15) # Descomentar esta linea de código para comprobar el inciso c) del problema.


# Pruebas de cada una de las funciones.

print(f"Prueba de que la función Catalán definida con herramientas nativas de python funciona : {Catalan(15)}")  
print(f"Prueba de que la función Catalán trabajada con numpy funciona (parcialmente): {Catalan_numpy(15)}") # OVERFLOW, aparentemente desde N = 9
print(f"Prueba de que el cálculo de los números de Catalán por medio de la relación de recurrencia, funciona: {Catalan_r(15)}")
