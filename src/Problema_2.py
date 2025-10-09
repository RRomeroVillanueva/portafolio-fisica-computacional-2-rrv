import numpy as np
import matplotlib.pyplot as plt

#   Repaso comandos numpy:
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#   arange:"np.arange(inicio, fin, paso)" nos permite crear un arreglo con valores espaciados uniformemente en un intervalo concreto
#
#   array:"np.array(lista_o_iterable)" Convierte una lista en un arreglo de Numpy.
#
#   linspace:"np.linspace(inicio, fin, num_elemento)"Genera un arreglo en un intervalo concreto mediante una partición.
#
#   geomspace:"np.geomspace(inicio, fin, num_elementos) similar al comando 'arange', pero los elementos de este arreglo están espaciados logaritmicamente.
#
#   ones:"np.one(forma)" Se crea una matriz de unos. Podemos modificar filas y columnas.
#
#   zeros:"np.zeros(forma)" Lo mismo que el comando 'ones' pero se crea una matriz nula.
#
#   random.random:"np.random.random(forma)" genera números entre 0 y 1 con distribución uniforme (Bajo el parámetro forma, podemos generar arreglos de los valores aleatorios del comando).
#  
#   random.normal: "np.random.random()" genera números aleatorios a partir de una distribución normal. 
#
#   random.normal(loc=,scale=,size=):
#   
#   El parámetro 'loc' representa en donde se centra la distribución (media)
#   El parámetro 'scale' representa la desviación estándar de los datos a representar en el arreglo
#   El parámetro 'size' representa la dimensión del arreglo (tipo de matriz)
#
#   random.randint:"np.random.randint(bajo, alto, forma)" Genera números enteros aleatorios dentro de un rango en especifico. 
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


#=====================================================================================================#

# primer inciso del problema:
# Número de elementos del arreglo generado a partir de una distribución normal.

def grafica_distribución_normal(N):

    # Arreglo centrado en 0, con desviación estándar = 1 y N números de elementos.

    arreglo_n = np.random.normal(size=N) 
    
    # Arreglo de números aleatorios a partir de una distribución normal.  
    
    print(arreglo_n)
    
    # Creación de figura con gráfica e histograma. (Tuve la ayuda de la inteligencia artificial para la implementación de los siguientes comandos)

    fig, (ax1, ax2) = plt.subplots(1, 2)    #   Realización de la gráfica y el histograma
    
    x = np.arange(N)    #   Eje x de la gráfica
    y = arreglo_n       #   Eje y de la gráfica, resultados dados anteriormente
    
    
    # Gráfica
    ax1.plot(x, y, 'b-')
    ax1.set_title('Gráfica')
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.grid(True)
    
    
    # Histograma 
    ax2.hist(arreglo_n) #   Función de numpy que me permite realizar un histograma a partir de cierto arreglo de datos
    ax2.set_title('Histograma') #   Título del histograma
    ax2.set_xlabel('Valores')   #   Eje x
    ax2.set_ylabel('Frecuencia')    #   Eje y
    ax2.grid(True)  #   Grilla
    
    plt.tight_layout()
    
    plt.show()


#=====================================================================================================#



# Segundo inciso del problema
# Función que realiza lo descrito en este mismo

def Elementos_matriz():
    
    # matriz de 3 × 5 números complejos.

    matriz = np.array([
        [1+2j, 3+4j, 5+6j, 7+8j, 9+10j],
        [11+12j, 13+14j, 15+16j, 17+18j, 19+20j],
        [21+22j, 23+24j, 25+26j, 27+28j, 29+30j]
    ])
    
    # Primera fila completa
    print("Primera fila completa:")
    print(matriz[0, :])
    
    # Última columna
    print("\nÚltima columna completa:")
    print(matriz[:, -1])
    
    # Elemento segunda fila y primera columna
    print("\nElemento en segunda fila y primera columna:")
    print(matriz[1, 0])


#=====================================================================================================#


# Tercer inciso del problema
# Función que realiza lo descrito en este mismo

def generar_serie_diferencias(N):

    # Debemos generar la serie {x_i}_i=0,1,...,N de números enteros aleatorios.
    

    # Arreglo/sucesión de N elementos aleatorios (considerando cierto parámetro N)
    x_i = np.random.randint(0,N,N+1)               
                                                   
    print(f"Sucesión x_i:{x_i}")
    
    # Arreglo de ceros, para generar la diferencia de x_[i+1] y x_[i]
    

    y_i = np.zeros(N)      

    #Bucle for para determinar la diferencia de cada elemento consecutivo de x_{i}

    for t in range(0,N):                             
        y_i[t] = x_i[t+1] - x_i[t]
    
    #Haremos lo mismo pero esta vez considerando el comando "np.diff" de numpy para calcular la serie
    
    yi = np.diff(x_i)
    
    print(f"Diferencias de la serie x_[i+1] y x_[i]:{y_i}")
    print(f"Misma diferencia, pero usando el comando 'np.diff:{yi}")



#=====================================================================================================#

# Cuarto inciso del problema:
# Haciendo uso del comando linspace, generamos un arreglo desde el intervalo indicado, con 20 elementos equiespaciados entre si.

x = np.linspace(-2*np.pi, 2*np.pi, 20)


y = np.cos(x)   # Función coseno

plt.plot(x,y) # Gráfica

plt.xlabel("Eje X") # Etiqueta eje x

plt.ylabel("Eje Y") # Etiqueta eje y

plt.show()


# Python no tiene la capacidad de crear curvas como tal, solo puede unir puntos por rectas.
# Si mediante el comando 'np.linspace', generamos un arreglo con una partición muy grande,
# al momento de gráficar la "función", crearemos la ilusión de una curva suave, a pesar
# de que prácticamente no lo es.


#=====================================================================================================#


# grafica_distribución_normal(201) #    Descomentar esta linea de código para mostrar el resultado del inciso 1. Evaluar N > 200

# Elementos_matriz()               #    Descomentar esta linea de código para mostrar el resultado del inciso 2.

# generar_serie_diferencias(10)    #    Descomentar esta linea de código para mostrar el resultado del inciso 3. 