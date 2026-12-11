
import matplotlib.pyplot as plt

layers = [
    ("Shale", 2),
    ("Sandstone", 20),
    ("Limestone", 12),
    ("Mudstone", 32)
]

colors = {
    "Shale": "slategray",
    "Sandstone": "khaki",
    "Limestone": "lightblue",
    "Mudstone": "red"
}

bottom = 0

for rock, thickness in reversed(layers):
    plt.bar(
        x=0,
        height=thickness,
        bottom=bottom,
        color=colors[rock],
        width=1
    )

    plt.text(
        0,
        bottom + thickness / 2,
        rock,
        ha="center",
        va="center"
    )

    bottom += thickness

plt.ylabel("Thickness (m)")
plt.title("Stratigraphic Column")
plt.xlim(-0.7, 0.7)
plt.xticks([])
plt.show()
