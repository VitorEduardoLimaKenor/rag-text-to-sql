"""English figures used in the repository README.

Usage: python scripts/figuras/readme.py resultados/confirmatorio/analise-test-a99f7394fedc945b.json docs/img

Every number comes from the analysis file. The keys C0-C4 only exist inside that file.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import estilo  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

STRATEGIES = {
    "C0": "No examples",
    "C1": "Fixed examples",
    "C2": "Question retrieval",
    "C3": "Masked question retrieval",
    "C4": "Structural reranking",
}
PT, EN = estilo.AZUL, estilo.LARANJA


def save(fig, out: Path, name: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.png", dpi=200, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def overview(out: Path) -> None:
    """How a question becomes a SQL query."""
    fig, ax = plt.subplots(figsize=(9.6, 3.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 31)
    ax.axis("off")
    boxes = [
        (0, "1. Question", "“How many allergies\nare there?”", "#ffffff"),
        (26.5, "2. Retrieval", "finds 4 similar questions\nalready solved in SQL", "#e8f1fc"),
        (53, "3. Prompt", "database schema +\n4 examples + question", "#ffffff"),
        (79.5, "4. Language model", "writes the\nSQL query", "#fdeee7"),
    ]
    for x, title, text, color in boxes:
        ax.add_patch(FancyBboxPatch((x + 0.5, 12), 19.5, 16, boxstyle="round,pad=0,rounding_size=1.4",
                                    facecolor=color, edgecolor=estilo.TINTA_3, linewidth=1.0))
        ax.text(x + 10.25, 24, title, ha="center", va="center", fontsize=10, fontweight="bold")
        ax.text(x + 10.25, 17.6, text, ha="center", va="center", fontsize=8.5, color=estilo.TINTA_2, linespacing=1.4)
    for x in (20.6, 47.1, 73.6):
        ax.add_patch(FancyArrowPatch((x, 20), (x + 5.8, 20), arrowstyle="-|>", mutation_scale=13,
                                     color=estilo.TINTA_2, linewidth=1.3))
    ax.add_patch(FancyArrowPatch((36.75, 6.2), (36.75, 11.6), arrowstyle="-|>", mutation_scale=13,
                                 color=estilo.TINTA_2, linewidth=1.3))
    ax.text(36.75, 3.6, "Example base (Qdrant)", ha="center", va="center", fontsize=9)
    ax.add_patch(FancyArrowPatch((89.75, 11.6), (89.75, 6.2), arrowstyle="-|>", mutation_scale=13,
                                 color=estilo.TINTA_2, linewidth=1.3))
    ax.text(89.75, 3.6, "SELECT count(DISTINCT allergy)\nFROM Allergy_type", ha="center", va="center",
            fontsize=8, family="monospace", linespacing=1.4)
    save(fig, out, "overview")


def accuracy(a: dict, out: Path) -> None:
    """Execution accuracy of the five strategies in both languages."""
    fig, ax = plt.subplots(figsize=(8.4, 4.0))
    h = 0.36
    for i, c in enumerate(STRATEGIES):
        for lang, dy, color in (("pt", -0.2, PT), ("en", 0.2, EN)):
            v = 100 * a["celulas"][f"{c}|{lang}"]["ex"]
            ax.barh(i + dy, v, height=h, color=color, zorder=2)
            ax.text(v + 0.8, i + dy, f"{v:.1f}%", va="center", fontsize=9)
    ax.set_yticks(range(5), STRATEGIES.values(), fontsize=10)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Correct queries (%)")
    ax.xaxis.grid(True, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    marks = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (PT, EN)]
    ax.legend(marks, ["Portuguese", "English"], ncol=2, loc="lower left", bbox_to_anchor=(0, 1.0), frameon=False)
    save(fig, out, "accuracy")


def translated_values(a: dict, out: Path) -> None:
    """Accuracy with and without values that were translated in the question."""
    groups = (("LT", "The question has a translated value"), ("SL", "No translated value"))
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.7), sharey=True)
    labels = ["No\nexamples", "Fixed\nexamples", "Question\nretrieval", "Masked\nquestion", "Structural\nreranking"]
    for ax, (key, title) in zip(axes, groups):
        b = a["literal_traduzido"]["por_estrato"][key]
        pt = [100 * b["ex"][f"{c}|pt"] for c in STRATEGIES]
        en = [100 * b["ex"][f"{c}|en"] for c in STRATEGIES]
        ax.fill_between(range(5), pt, en, color=estilo.CINZA_CLARO, zorder=0, linewidth=0)
        ax.plot(range(5), en, color=EN, marker="s", markersize=8, linewidth=2, label="English", zorder=3)
        ax.plot(range(5), pt, color=PT, marker="o", markersize=8, linewidth=2, label="Portuguese", zorder=3)
        for x in (0, 4):
            ax.text(x, en[x] + 3, f"{en[x]:.1f}", ha="center", va="bottom", fontsize=9)
            ax.text(x, pt[x] - 3, f"{pt[x]:.1f}", ha="center", va="top", fontsize=9)
        ax.set_xticks(range(5), labels, fontsize=8.5)
        ax.set_xlim(-0.4, 4.4)
        ax.set_ylim(0, 100)
        ax.set_title(f"{title} ({b['n']} questions)", loc="left", fontsize=10)
        ax.yaxis.grid(True, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    axes[0].set_ylabel("Correct queries (%)")
    axes[1].legend(loc="lower right", frameon=False)
    fig.tight_layout(w_pad=2)
    save(fig, out, "translated_values")


def main(source: Path, out: Path) -> None:
    a = json.loads(source.read_text(encoding="utf-8"))
    estilo.aplicar()
    overview(out)
    accuracy(a, out)
    translated_values(a, out)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
