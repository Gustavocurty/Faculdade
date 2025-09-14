import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erf

# Parâmetros
L = 1.0
u = 1.5
c0 = 1.5
valoresD = [1e-5, 1e-3, 1e-1]
valoresTempo = [0, 1, 2, 3, 4, 5]
valoresX = np.linspace(-2, 12, 600)


def adveccao(x, t, L, u, c0):
    #np.where(condition, value_if_true, value_if_false)
    return np.where((-L + u * t < x) & (x < L + u * t), c0, 0)

plt.figure(figsize=(8, 5))

for t in valoresTempo:
    solucaoAdveccao = adveccao(valoresX, t, L, u, c0)
    plt.plot(valoresX, solucaoAdveccao, label=f't={t}s')

plt.title("Solução Analítica da Equação de Advecção")
plt.xlabel("x")
plt.ylabel("c(x,t)")
plt.legend()
plt.grid(True)
plt.show()


def adveccaoDifusao(x, t, L, u, D, c0):
    return c0 / 2 * (erf((L + (x - u * t)) / np.sqrt(4 * D * t)) + erf((L - (x - u * t)) / np.sqrt(4 * D * t)))

for D in valoresD:
    plt.figure(figsize=(8, 5))
    # Usando 0.01 pra evitar divisão por zero
    for t in [0.01, 1, 2, 3, 4, 5]:  
        solucaoAdveccaoDifusao = adveccaoDifusao(valoresX, t, L, u, D, c0)
        plt.plot(valoresX, solucaoAdveccaoDifusao, label=f't={t}s')
    
    plt.title(f"Solução Analítica da Equação de Advecção-Difusão para D={D}")
    plt.xlabel("x")
    plt.ylabel("c(x,t)")
    plt.legend()
    plt.grid(True)
    plt.show()