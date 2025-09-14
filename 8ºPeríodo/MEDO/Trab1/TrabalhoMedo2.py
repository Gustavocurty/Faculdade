import numpy as np
import matplotlib.pyplot as plt

# Parâmetros do problema
Ce = 20       # Condição de contorno em x=0
L = 150          # Comprimento do primeiro domínio
Lf = 80      # Comprimento do segundo domínio
D = 200        # Coeficiente de difusão
ka = 20       # Constante no primeiro domínio
kb = 80       # Constante no segundo domínio
n1 = 10       # Número de pontos no primeiro domínio
n2 = 5        # Número de pontos no segundo domínio
dx1 = L / (n1 - 1)      # Passo de malha no primeiro domínio
dx2 = Lf / (n2 - 1)     # Passo de malha no segundo domínio
tolerancia = 1e-6       # Critério de convergência
max_it = 10000          # Número máximo de iterações

# Malhas
x1 = np.linspace(0, L, n1)
x2 = np.linspace(L, L + Lf, n2)
x = np.concatenate((x1, x2[1:]))  # Unir as duas malhas

# Inicialização do vetor solução
C = np.zeros(n1 + n2 - 1)

# Condições de contorno
C[0] = Ce  # Condição em x = 0


def gauss_seidel(C, D, ka, kb, dx1, dx2, n1, n2, tol, max_it):
    for it in range(max_it):
        C_old = C.copy()
        
        # Atualização para o primeiro domínio (0 <= x < L)
        for i in range(1, n1-1):
            C[i] = (C[i+1] + C[i-1]) / (2 + dx1**2 * ka / D)
        
        # Atualização para o segundo domínio (L <= x < L + Lf)
        for i in range(n1, n1 + n2 - 2):
            C[i] = (C[i+1] + C[i-1]) / (2 + dx2**2 * kb / D)
        
        # Condição de contorno em x = L + Lf: derivada nula (fluxo zero)
        C[-1] = C[-2]  # dC/dx = 0 implica que C[n2] = C[n2-1]
        
        # Verificar convergência
        erro = np.linalg.norm(C - C_old, ord=np.inf)
        if erro < tol:
            print(f"Convergiu em {it+1} iterações.")
            break
    else:
        print("Não convergiu.")
    
    return C


# Executar o método de Gauss-Seidel
C = gauss_seidel(C, D, ka, kb, dx1, dx2, n1, n2, tolerancia, max_it)

# Plotar o perfil de concentração
plt.plot(x, C, marker='o', label='Perfil de Concentração')
plt.xlabel('x')
plt.ylabel('C(x)')
plt.title('Concentração em função da posição')
plt.legend()
plt.grid(True)
plt.show()
