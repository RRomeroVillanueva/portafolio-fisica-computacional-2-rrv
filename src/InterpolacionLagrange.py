#!/usr/bin/env python3

r"""La interpolación de Lagrange es una forma eficiente de encontrar el polinomio más simple que pase por los puntos (xi,yi), es decir que p(xi)=yi. Si hay N de estos puntos, entonces el polinomio es de grado N-1 y es único. El polinomio se encuentra como:

p(x) = \sum_i yi Li(x)

donde la suma se hace sobre todos los valores de i, y Li son los polinomios base de Lagrange, dados por:

Li(x) = \prod_{j!=i} (x-xj)/(xi-xj)

donde la productoria se realiza sobre todos valores de j excepto j=i. Note que (x-xj) es un monomio (polinomio de grado 1) y la productoria (el producto de todos los monomios) resulta en un polinomio de grado N-1.


Una forma fácil de definir una función tipo polinomio en python es con numpy.polynomial.Polynomial, el cual acepta una lista de coeficientes:

p = Polynomial([p0, p1, ..., pN])

esto crea un objeto en python que, si es llamado como p(x), evalúa el polinomio de grado N en x:

p(x) = p0 + p1·x + p2·x^2 + ··· + pN·x^N 
"""

from numpy.polynomial import Polynomial
from numpy import prod

def InterpolacionLagrange(X, Y):
    """Encuentra el polinomio interpolante que pasa por los puntos (Xi, Yi) usando el método de Lagrange.

    [Entrada]
    X, Y: Lista de puntos (Xi, Yi) a interpolar.

    [Salida]
    numpy.polynomial.Polynomial: Objeto de numpy que representa el polinomio interpolante.
    """

    # El monomio (x-Xi) tiene coeficientes [-Xi,1]
    # Aqui pre-calculamos el monomio asociado a cada Xi
    m = [Polynomial([-Xi, 1]) for Xi in X]

    # p será el resultado de la interpolación
    p = Polynomial([0])

    # recorremos la suma
    for i in range(len(X)):
        # calcula el denominador de la productoria
        Li = prod(m[:i]) * prod(m[i+1:])

        # el numerador es simplemente el denominador evaluado en Xi
        Li = Li / Li(X[i])

        # agregamos un elemento de la suma
        p = p + Y[i] * Li

    return p


if __name__ == "__main__":
    """Esta parte se usa para pruebas (testing):
    - Esta parte se ejecuta si llama a este script directamente, por ejemplo

      python3 InterpolacionLagrange.py

    - Si usted `importa` este script, esta parte es ignorada

      from InterpolacionLagrange import InterpolacionLagrange

    Aquí vamos a probar la interpolación de Lagrange con un muestra de puntos de una función conocida (una gaussiana). Si la interpolación es buena, este debería pasar los suficientemente cerca de la función original.
    """


    import matplotlib.pyplot as plt
    import numpy as np

    def gaussiana(x, sigma=0.2):
        return np.exp(-(x/sigma)**2)
    

    # Puntos a interpolar
    N = 15
    xi = np.linspace(-1, 1, N)
    yi = gaussiana(xi)

    # creamos un polinomio interpolante
    p = InterpolacionLagrange(xi, yi)

    
    # La idea es llenar de información entre puntos (xi,yi), por eso creamos una lista X donde evaluamos p(X).
    X = np.linspace(min(xi), max(xi), 20*N)
    
    Yreal = gaussiana(X)
    Yinterp = p(X)

    plt.figure(dpi=200)
    plt.plot(X, Yreal, label="función real")
    plt.plot(X, Yinterp, label="polinomio interpolado")
    plt.scatter(xi, yi, label="nodos")

    plt.legend()
    plt.show()


    # Pruebe aumentando N hasta N=15:
    # - La interpolación será relativamente buena en el centro de la distribución
    # - En los extremos observará el fenómeno de Gibbs.
    # - Si cambia la distribución `xi` (por ejemplo, usando nodos de Chebyshev) puede que el fenómeno de Gibbs se reduzca.
