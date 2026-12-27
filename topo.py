import numpy as np  # type: ignore[import-not-found]
import matplotlib.pyplot as plt  # type: ignore[import-not-found]


# Métrica usual en los reales: d(x, y) = |x - y|
def d(x, y):
    return abs(x - y)


# Puedes cambiar estos valores
a, b, c = 1.0, 4.0, 6.0   # tres puntos de la recta
r = 2.0                   # radio de la bola abierta centrada en a

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# ---------- Gráfico 1: la recta real ----------
ax1.axhline(0, color="black", linewidth=1)
ax1.plot([a - r, a + r], [0, 0], color="orange", linewidth=10, alpha=0.5,
         label=f"Bola abierta B({a:g}, {r:g})")
# Círculos huecos: los extremos no pertenecen a la bola
ax1.plot([a - r, a + r], [0, 0], "o", markersize=10,
         markerfacecolor="white", markeredgecolor="orange")

for x, nombre in [(a, "a"), (b, "b"), (c, "c")]:
    ax1.plot(x, 0, "ko")
    ax1.text(x, -0.15, f"{nombre} = {x:g}", ha="center")

# Distancias entre los puntos
for x, y, altura, texto in [(a, b, 0.3, "d(a,b)"),
                            (b, c, 0.3, "d(b,c)"),
                            (a, c, 0.6, "d(a,c)")]:
    ax1.annotate("", xy=(y, altura), xytext=(x, altura),
                 arrowprops=dict(arrowstyle="<->"))
    ax1.text((x + y) / 2, altura + 0.04, f"{texto} = {d(x, y):g}", ha="center")

ax1.set_ylim(-0.5, 1)
ax1.set_yticks([])
ax1.set_title("Espacio métrico (R, |x - y|)")
ax1.legend(loc="upper left")

# ---------- Gráfico 2: en 2D, la "bola" depende de la métrica ----------
x = np.linspace(-1.5, 1.5, 400)
X, Y = np.meshgrid(x, x)

metricas = [
    ("Euclidiana", np.sqrt(X**2 + Y**2), "blue"),
    ("Manhattan", np.abs(X) + np.abs(Y), "red"),
    ("Máximo", np.maximum(np.abs(X), np.abs(Y)), "green"),
]

for nombre, distancia, color in metricas:
    ax2.contour(X, Y, distancia, levels=[1], colors=color)
    ax2.plot([], [], color=color, label=nombre)   # solo para la leyenda

ax2.plot(0, 0, "ko")
ax2.set_aspect("equal")
ax2.set_title("Puntos a distancia 1 del origen en R²")
ax2.legend(loc="upper right")

# Comprobación de la desigualdad triangular
print("Desigualdad triangular:", d(a, c), "<=", d(a, b) + d(b, c),
      "->", d(a, c) <= d(a, b) + d(b, c))

plt.tight_layout()
plt.show()