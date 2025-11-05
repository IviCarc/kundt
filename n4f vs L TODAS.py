import matplotlib.pyplot as plt
import numpy as np

tabla = np.loadtxt("mediciones.txt", skiprows=1)
frecuencias = [300,400,500,600,700,800, 900,1000,1100]
antinodos = [1,3,5,7,9,11,13,15]

fig, ax = plt.subplots()
ax.set_visible(True)

colors = ["red", "blue", "green", "brown", "purple", "black", "yellow", "pink", "orange"]

for i in range(len(tabla.T)):
    x = []
    y = []
    y_err = []
    for j in range(len(tabla.T[i])):
        if tabla.T[i][j] != 0.0:
            y.append(tabla.T[i][j] / 100) # A metros
            y_err.append(0.005)

            x.append(antinodos[j] / (frecuencias[i] * 4))

    ax.errorbar(x, y, y_err, fmt='o', linewidth=1, capsize=6, ecolor="red")
    #  Ordenada y pendiente de la mejor aproximación lineal
    dominio = np.linspace(0,0.04)
    b, m = np.polynomial.polynomial.polyfit(x,y,1)
    ax.plot(dominio, b + m*dominio, color=colors[i], label=f"{(i+3)*100}Hz")

ax.set(xlim=(0, 0.004), xticks=np.arange(0, 0.004, 0.001), xlabel="n/4f",
       ylim=(-0.01, 1.3), yticks=np.arange(-0.01, 1.3, 0.1), ylabel="Longitud [m]", title="L vs n/4f")


ax.axhline(y=0, color='black', linewidth=1)
ax.grid()
ax.legend()

plt.savefig("n4f-LTODAS.png", dpi=fig.dpi)
plt.show()