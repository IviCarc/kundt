import matplotlib.pyplot as plt
import numpy as np

tabla = np.loadtxt("mediciones.txt", skiprows=1)
frecuencias = [300,400,500,600,700,800, 900,1000,1100]
antinodos = [1,3,5,7,9,11,13,15]

fig, ax = plt.subplots(figsize=(12,6))
ax.set_visible(True)

file = open("pendientes2.txt", "w")

colors = ["red", "blue", "green", "brown", "purple", "black", "yellow", "pink", "orange"]

x = []
y = []
y_err = []

for i in range(len(tabla.T)):

    for j in range(len(tabla.T[i])):
       if tabla.T[i][j] != 0.0:
            y.append(tabla.T[i][j] / 100) # A metros
            y_err.append(0.005)

            x.append(antinodos[j] / (frecuencias[i] * 4))


ax.errorbar(x, y, y_err, fmt='o', linewidth=1, capsize=6, ecolor="red")

#  Ordenada y pendiente de la mejor aproximación lineal
dominio = np.linspace(0,0.04)
b, m = np.polynomial.polynomial.polyfit(x,y,1)
ax.plot(dominio, b + m*dominio, color=colors[i], label=f"Mejor aproximación")

x_menor_m = np.array([x[0], x[len(y) - 1]])
y_menor_m = np.array([y[0] + y_err[0], y[-1] - y_err[-1]])

x_mayor_m = np.array([x[0], x[len(y) - 1 ]])
y_mayor_m = np.array([y[0] -y_err[0], y[-1] + y_err[-1]])

menor_m = (y_menor_m[-1] - y_menor_m[0]) / (x_menor_m[-1] - x_menor_m[0])
mayor_m = (y_mayor_m[-1] - y_mayor_m[0]) / (x_mayor_m[-1] - x_mayor_m[0])

# Redondeos
m = round(m, 3)
menor_m = round(menor_m, 3)
mayor_m = round(mayor_m, 3)

file.write(f"MEJOR: {m} ")
file.write(f"MENOR: {menor_m} ")
file.write(f"MAYOR: {mayor_m} ")

file.close()


ax.set(xlim=(0, 0.004), xticks=np.arange(0, 0.004, 0.001), xlabel="n/4f",
       ylim=(-0.01, 1.3), yticks=np.arange(-0.01, 1.3, 0.1), ylabel="Longitud [m]", title="L vs n/4f")


ax.axhline(y=0, color='black', linewidth=1)
ax.grid()
ax.legend()

plt.savefig("n4f-L.png")
plt.show()