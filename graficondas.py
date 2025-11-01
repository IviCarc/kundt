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
t_values = [0, (np.pi-phi/2) / omega]

# Malla espacial
x = np.linspace(0, L, 400)

# Crear figura
fig, axes = plt.subplots(2, 1, figsize=(8, 6))
axes = axes.flatten()

for i, t in enumerate(t_values):
    # Ondas
    incidente = A * np.cos(omega * t - k * x)
    reflejada = A * np.cos(omega * t + k * x + phi)
    estacionaria = incidente + reflejada

    # Gráfico
    ax = axes[i]
    ax.plot(x, incidente, 'b--', label='Incidente')
    ax.plot(x, reflejada, 'r--', label='Reflejada')
    ax.plot(x, estacionaria, 'k', linewidth=2, label='Estacionaria')
    ax.axvline(L, color='gray', linestyle='--')
    ax.set_xlabel("x (m)")
    ax.set_ylim(-2.5*A, 2.5*A)
    ax.grid()
    if i == 0:
        ax.legend(fontsize=12, loc="upper right")

plt.tight_layout()
plt.savefig("estacionarias.png")
plt.show()
