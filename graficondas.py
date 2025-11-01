import numpy as np
import matplotlib.pyplot as plt

# Parámetros físicos
A = 1.0          # amplitud
f = 500          # frecuencia (Hz)
c = 340          # velocidad del sonido (m/s)
L = 1          # longitud del tubo (m)
k = 2 * np.pi * f / c  # número de onda
omega = 2 * np.pi * f  # frecuencia angular
phi = np.pi - 2 * k * L  # desfase por reflexión (extremo cerrado)

# Período y tiempos a graficar
T = 1 / f
print((np.pi-phi/2) / omega)
t_values = [0.003, (np.pi-phi/2) / omega]

# Malla espacial
x = np.linspace(0, L, 400)

# Crear figura
fig, axes = plt.subplots(2, 1, figsize=(8, 6))
axes = axes.flatten()

for i, t in enumerate(t_values):
    # Ondas
    incidente = A * np.sin(omega * t + k * x)
    reflejada = - A * np.sin(omega * t - k * x + phi)
    estacionaria = incidente + reflejada

    # Gráfico
    ax = axes[i]
    ax.plot(x, incidente, 'b--', label='Incidente')
    ax.plot(x, reflejada, 'r--', label='Reflejada')
    ax.plot(x, estacionaria, 'k', linewidth=2, label='Estacionaria')
    ax.axvline(L, color='gray', linestyle='--')
    ax.set_xlabel("x[m]")
    ax.set_ylabel("Desplazamiento")
    ax.set_ylim(-2.5*A, 2.5*A)
    # ax.set_xlim(0, L)
    ax.grid()
    if i == 0:
        ax.legend(fontsize=12, loc="upper right")
    m = 2
    n = 2
    for j in range(2):
        m += 1
        n += 1
        ax.axvline(x = (m * np.pi + phi / 2) / k, linestyle='-.', color='grey', label=f'Nodo')
        ax.text((m * np.pi + phi / 2) / k + 0.01, 2.1 ,  "Nodo")
        
        ax.axvline(x = (np.pi / 2 + n * np.pi + phi / 2) / k, linestyle='-.', color='grey', label=f'Antinodo')
        ax.text((np.pi / 2 + n * np.pi + phi / 2) / k + 0.01, 2.1 ,  "Antinodo")

plt.tight_layout()
plt.savefig("estacionarias.png")
plt.show()
