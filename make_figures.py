"""Построение рисунков статьи: fig_graph.pdf и fig_resource.pdf."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

plt.rcParams.update({"font.family": "serif",
                     "font.serif": ["Times New Roman", "Liberation Serif"],
                     "mathtext.fontset": "stix", "font.size": 10,
                     "pdf.fonttype": 42})

# Граф переходов одного кольца
fig, ax = plt.subplots(figsize=(5.4, 2.35))
ax.set_xlim(-0.9, 5.9)
ax.set_ylim(-0.55, 2.55)
ax.set_aspect("equal")
ax.axis("off")
nodes = {"(0,0)": (0.8, 2), "(1,0)": (4.2, 2), "(0,1)": (0.8, 0), "(1,1)": (4.2, 0)}
for name, (x, y) in nodes.items():
    ax.add_patch(Circle((x, y), 0.42, fc="#eaf0f8", ec="#1f4e8c", lw=1.2))
    ax.text(x, y, name, ha="center", va="center")

def arrow(a, b, color):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=color))

for y, rate in ((2, r"$(1-p_B)\lambda$"), (0, r"$p_B\lambda$")):
    arrow((1.28, y + 0.1), (3.72, y + 0.1), "#1f4e8c")
    arrow((3.72, y - 0.1), (1.28, y - 0.1), "#1f4e8c")
    ax.text(2.5, y + 0.18, rate, ha="center", va="bottom")
    ax.text(2.5, y - 0.18, r"$\mu$", ha="center", va="top")
for x in (0.8, 4.2):
    arrow((x + 0.1, 1.52), (x + 0.1, 0.48), "#a23b2a")
    arrow((x - 0.1, 0.48), (x - 0.1, 1.52), "#a23b2a")
    ax.text(x + 0.2, 1, r"$\mu p_{\mathrm{in}}$", ha="left", va="center")
    ax.text(x - 0.2, 1, r"$\mu p_{\mathrm{out}}$", ha="right", va="center")
fig.savefig("fig_graph.pdf", bbox_inches="tight", pad_inches=0.02)

# Распределение занятого ресурса (два кольца)
prob = [1/4, 3/20, 0, 2/11, 8/55, 3/11]
fig, ax = plt.subplots(figsize=(5.4, 2.1))
bars = ax.bar(range(6), prob, width=0.6, color="#1f4e8c")
ax.bar_label(bars, labels=[f"{p:.4f}".replace(".", ",") if p else "0" for p in prob],
             padding=2, fontsize=9)
ax.set_xlabel("Занятый ресурс $x$, ед. рес.")
ax.set_ylabel("Вероятность $g(x)$")
ax.set_ylim(0, 0.32)
ax.yaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
ax.set_yticks([0, 0.1, 0.2, 0.3])
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("fig_resource.pdf", bbox_inches="tight", pad_inches=0.02)
