# -*- coding: cp1252 -*-
from scipy.stats import bernoulli #Biblioteca que nos permite usar a distribuição de Bernoulli 
import numpy as np #O NumPy é uma biblioteca com funções para se trabalhar com computação numérica.
import matplotlib.pyplot as plt #Matplotlib é uma biblioteca de software para criação de gráficos e visualizações de dados em geral
import math #Este módulo fornece acesso às funções matemáticas definidas pelo padrão C
import random #Essa biblioteca nos permite usar valores aleatórios



p1 = random.uniform(0, 1)
valores1 = bernoulli.rvs(p1, size=10)

fig, grafico = plt.subplots(1,1,figsize=(5,5))
grafico.hist(valores1, bins = 2)
plt.xticks(range(len(valores1)))
plt.xlim(0,1)
grafico.set_title('p={:.2f}'.format(p1))
plt.tight_layout()
plt.show()

from scipy.stats import binom
import matplotlib.pyplot as plt
n = 10
pb1 = np.count_nonzero(valores1 == 1)/n

bin1 = binom.rvs(n, pb1, size=10)

fig2, grafico2 = plt.subplots(1,1,figsize=(8,5))
grafico2.hist(bin1)
grafico2.set_title('p={:.2f}'.format(pb1))
plt.tight_layout()

plt.show()

