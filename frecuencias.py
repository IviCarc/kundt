import matplotlib.pyplot as plt
import numpy as np

tabla = np.loadtxt("mediciones.txt", skiprows=1)
frecuencias = [300,400,500,600,700,800, 900,1000,1100]
x = [1,3,5,7,9,11,13,15]
x_err = [0,0,0,0,0,0,0,0]

fig, ax = plt.subplots()

ax.set_visible(True)


file = open("resultados.txt", "w")
texto_encabezado = ""
texto_mejor_pendiente = ""
texto_menor_pendiente= ""
texto_mayor_pendiente = ""

colors = ["red", "blue", "green", "brown", "purple", "black", "yellow", "pink", "orange"]
for i in range(len(tabla.T)):
    y = []
    y_err = []
    texto_encabezado += f"{frecuencias[i]:<4}\t"
    for j in range(len(tabla.T[i])):
       if tabla.T[i][j] != 0.0:
            y.append(tabla.T[i][j] / 100) # A metros
            y_err.append(0.005)
    print(x[:len(y)])
    print(y)
    # ax.scatter(x[:len(y)], y, s=10, c=colors[i])
    ax.errorbar(x[:len(y)], y, y_err,x_err[:len(y)], fmt='o', linewidth=1, capsize=6, ecolor="red")
    dominio = np.linspace(0,16)
    #  Ordenada y pendiente de la mejor aproximación lineal
    b, m = np.polynomial.polynomial.polyfit(x[:len(y)],y,1)
    ax.plot(dominio, b + m*dominio, color=colors[i], label=f"{(i+3)*100}Hz")


    x_menor_pendiente = np.array([x[0], x[len(y) - 1]])
    y_menor_pendiente = np.array([y[0] + y_err[0], y[-1] - y_err[-1]])

    x_mayor_pendiente = np.array([x[0], x[len(y) - 1 ]])
    y_mayor_pendiente = np.array([y[0] -y_err[0], y[-1] + y_err[-1]])

    menor_pendiente = (y_menor_pendiente[-1] - y_menor_pendiente[0]) / (x_menor_pendiente[-1] - x_menor_pendiente[0])
    mayor_pendiente = (y_mayor_pendiente[-1] - y_mayor_pendiente[0]) / (x_mayor_pendiente[-1] - x_mayor_pendiente[0])

    # Redondeos
    m = round(m, 3)* frecuencias[i] * 4
    menor_pendiente = round(menor_pendiente, 3) * frecuencias[i] * 4
    mayor_pendiente = round(mayor_pendiente, 3) * frecuencias[i] * 4
    
    texto_mejor_pendiente += f"{m:<4}\t"
    texto_menor_pendiente += f"{menor_pendiente:<4}\t"
    texto_mayor_pendiente += f"{mayor_pendiente:<4}\t"

    print("PENDIENTE: ", m)
    print("V-sonido: ", m * frecuencias[i] * 4)

file.write(f"{texto_encabezado}\n{texto_mejor_pendiente}\n{texto_menor_pendiente}\n{texto_mayor_pendiente}\n")
file.close()

ax.set(xlim=(0, 17), xticks=np.arange(0, 17, 1), xlabel="n",
       ylim=(-0.01, 1.3), yticks=np.arange(-0.01, 1.3, 0.1), ylabel="Longitud [m]", title="n vs L")


ax.axhline(y=0, color='black', linewidth=1)
ax.legend()

plt.savefig("n-L.png", dpi=fig.dpi)
plt.show()