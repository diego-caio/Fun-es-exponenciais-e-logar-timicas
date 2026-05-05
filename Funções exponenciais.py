"""
#Preparando o ambiente:

import numpy as np
import matplotlib.pyplot as plt


#Definir os valores de x:
x = np.linspace(-2,4, 100)
print(x)

#Construção Gráfica
y = 2**x

plt.plot(x,
        y,
        label= 'f(x) = 2^x',
        color='blue')
plt.legend()
plt.grid()
plt.xlabel('Domínio da fução (Valores de x')
plt.ylabel('Imagem de Função (Valores de y)')
plt.title('Gráficos de funções exponenciais')
plt.show()"""

"""#Preparando o ambiente:

import numpy as np
import matplotlib.pyplot as plt


# a)
def v(t):
    return 5 * (2**t)

t = np.arange( 0,  11, 1)
volume = v(t)

# b)
print('t | V(t)')
for i in range(len(t)):
        print(t[i], '|', volume[i])

# c)
plt.plot(t, volume, marker='o', color='red')
plt.xlabel('Tempo (h)')
plt.ylabel('Volume (GB)')
plt.title('Crescimento do Volume')
plt.grid()
plt.show()"""


"""#Preparando o ambiente:

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.1, 5, 100)

# a)
y = np.log2(x)
plt.plot(x, y, label='y = log2(x)', color='blue')
plt.legend()
plt.grid()
plt.title('Gráficos de Funções Logarítmicas')
plt.show()"""


#Preparando o ambiente:

import numpy as np
import matplotlib.pyplot as plt

# a)
def T(n):
 return 10 * np.log2(n + 1)
n = np.arange(1, 21, 1)
tempo = T(n)

# b)
print('n | T(n) (ms)')
for i in range(len(n)):
     print(n[i], '|', round(tempo[i], 2))

# c)
plt.plot(n, tempo, marker='o', color='blue')
plt.xlabel('Número de consultas simultâneas')
plt.ylabel('Tempo de resposta (ms)')
plt.title('Crescimento do tempo de resposta em função do número deconsultas')
plt.grid()
plt.show()