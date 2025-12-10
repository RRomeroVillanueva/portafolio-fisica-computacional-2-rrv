#!/usr/bin/env python3

# Define lo que se importa al escribir: from RegresionLineal import *
__all__ = ["PolyFit", "GeneralLinealFit"]

import numpy as np
from numpy.polynomial import Polynomial


def PolyFit(X, Y, sigma=1.0, N=2):
    """
    Ajusta un polinomio de grado `N` a los datos (X[i], Y[i]) con desviación estandard `sigma[i]`.

    Parámetros
    ----------
    X : array, shape (n,)
        Coordenadas independientes de las observaciones.
    Y : array, shape (n,)
        Valores observados (dependientes) correspondientes a `X`.
    sigma : float o array, shape (n,), opcional
        Desviación estándar de cada observación. Si es un escalar se aplica a
        todas las observaciones. Por defecto 1.0 (pesos iguales).
    N : int, opcional
        Grado del polinomio interpolante. Por defecto `N=2`.

    Devuelve
    -------
    numpy.polynomial.Polynomial
        Objeto `Polynomial` con coeficientes en orden ascendente:
        `coef[0] + coef[1]*x + coef[2]*x**2 + ... + coef[N]*x**N`.

    Ejemplo
    -------
    >>> import numpy as np
    >>> X = np.array([0., 1., 2., 3.])
    >>> Y = np.array([1.0, 2.9, 6.1, 11.9])  # aproximadamente y = 1 + x + x^2
    >>> p = PolyFit(X, Y, sigma=1.0, N=2)    # polinomio grado 2
    >>> p.coef  # coeficientes aproximados
    [1.065, 0.665, 0.975]
    >>> p(2.0)  # evaluar polinomio en x=2
    6.295
    """
    sigma = np.asarray(sigma)

    # Matriz de Vandermonde de filas [1, X, X**2, ..., X**N]
    # cada fila es escalada por 1/sigma
    G = np.vander(X, increasing=True, N=N+1).T / sigma

    # G es una matriz de shape=(N, X.size)
    # La operación G@Y es una multiplicación matricial con el vector Y
    b = G @ (Y/sigma)

    # Resuelve la ecuación (G@G.T)@coef = b
    coef = np.linalg.solve(G@G.T, b)

    # Retorna el polinomio de coeficientes `coef`
    return Polynomial(coef)


class GeneralLinealFit:
    """Ajuste lineal generalizado sobre una base de funciones arbitrarias.

    Esta clase ajusta un modelo lineal de la forma

        y(x) ≈ sum_{j=0}^{m-1} a_j * phi_j(x)

    donde `phi_j` son `m` funciones base (callables) proporcionadas
    por el usuario y los coeficientes `a_j` se obtienen resolviendo
    las ecuaciones de mínimos cuadrados ponderados.

    Parámetros
    ----------
    X : array, shape (n,)
        Coordenadas independientes de las observaciones.
    Y : array, shape (n,)
        Valores observados correspondientes a `X`.
    base : secuencia de callables, shape (m,)
        Secuencia de m funciones base. Cada función `phi_j` debe poder
        evaluarse en un array `x` (de longitud n) y devolver un array de
        forma (n,) con los valores phi_j(x).  El orden de las
        funciones determina el orden de los coeficientes `self.coef`
        (coef[0] multiplica a base[0], etc.).
    sigma : float o array, shape (n,), opcional
        Desviación estándar (incertidumbre) de cada observación. Si es
        un escalar se aplica a todas las observaciones. Por defecto
        1.0 (pesos iguales).

    Atributos
    ---------
    base : list
        Lista de funciones base tal y como fue suministrada.
    coef : ndarray, shape (m,)
        Coeficientes ajustados `a_j` en el mismo orden que `base`. Son los
        coeficientes que minimizan la suma de cuadrados ponderada.

    Ejemplo
    -------
    >>> import numpy as np
    >>> # funciones base: 1, x, x^2
    >>> base = [lambda x: np.ones_like(x), lambda x: x, lambda x: x**2]
    >>> X = np.array([0., 1., 2., 3.])
    >>> Y = np.array([1.0, 2.9, 6.1, 11.9])
    >>> model = GeneralLinealFit(X, Y, base, sigma=1.0)
    >>> model.coef   # coeficientes aproximados para 1, x, x^2
    [1.065, 0.665, 0.975]
    >>> model(2.0)  # evaluar el ajuste en x = 2
    6.295
    """
    def __init__(self, X, Y, base, sigma=1.0):
        self.base  = base

        sigma = np.asarray(sigma)

        # matriz de columnas [f0(X)/sigma, f1(X)/sigma, ..., fN(X)/sigma]
        G = np.array([fj(X) for fj in base]) / sigma

        b = G @ (Y/sigma)

        self.coef = np.linalg.solve(G@G.T, b)

    def __call__(self, x):
        """
        Evalúa el modelo ajustado en `x`:
        y(x) ≈ sum_{j=0}^{m-1} a_j * phi_j(x)

        En esta etapa ya se conocen los coeficientes `a_j` o `self.coef`.

        Parámetros
        ----------
        x : escalar o array
            Punto(s) donde evaluar la combinación lineal de funciones base.

        Devuelve
        -------
        scalar or ndarray
            Valor(es) del polinomio lineal ajustado en `x`. Si `x` es un escalar
            se devuelve un escalar; si `x` es array se devuelve un array
            con la misma forma que `x`.
        """
        terms = [pj*fj(x) for pj,fj in zip(self.coef, self.base)]
        return np.sum(terms, axis=0)


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    N = 100
    xi = np.linspace(-1, 1, N)
    yi = 0.5 + 3 * xi - 4.9 * xi**2

    # add some noise
    rng = np.random.default_rng(42)
    eps = 5e-1
    xi += rng.uniform(-eps, eps, N)
    yi += rng.uniform(-eps, eps, N)

    plt.figure(dpi=200)
    plt.plot(xi, yi, "o", label="datos")

    p = PolyFit(xi, yi, N=4)
    print(p.coef)

    X = np.linspace(xi.min(), xi.max(), 20)
    plt.plot(X, p(X), label="PolyFit")



    base = [lambda x,n=n: x**n for n in range(5)]

    q = GeneralLinealFit(xi, yi, base)
    print(q.coef)

    plt.plot(X, q(X), "x", label="GeneralLinealFit")

    plt.legend()
    plt.xlabel("$X$")
    plt.ylabel("$Y$")
    plt.show()

