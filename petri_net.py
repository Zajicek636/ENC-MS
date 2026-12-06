"""Formální P/T Petriho síť balení a kontroly objednávek se střídavými pauzami.

Síť je definována jednou zde a stejná definice se používá
  * v simulaci (třída ``PetriNetMarking`` hlídá odpalování přechodů a invarianty),
  * při strukturální kontrole (incidenční matice, P-invarianty),
  * při kreslení diagramu (``draw_petri_net``).

Notace podle Skripta.pdf, s. 31–32 (S15-P031–P032): Σ = (P, T, F, W, C, M0);
prioritní přechody podle s. 32 (oddíl 3.6.3), konfliktní přechody s. 33 (3.6.5).
Vlastní konvence: kapacita ``OMEGA`` (= ω) znamená místo bez kapacitního omezení.

Pauzy: na každém pracovišti čerpá každý zaměstnanec jednu pauzu, nejvýše jeden
zaměstnanec pracoviště je na pauze současně (kapacita C(Pz_*) = 1). Bez pauz má
místo Pc_* v M0 nulu, přechody pauz pak nejsou nikdy proveditelné a síť se chová
jako původní model bez pauz.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

OMEGA = math.inf  # konvence ω: neomezené místo

# --- Množina míst P (pořadí určuje řádky incidenční matice) -----------------
PLACES = ["G", "Q_B", "S_B", "R_B", "Pc_B", "Pz_B", "Q_K", "S_K", "R_K", "Pc_K", "Pz_K", "D"]
PLACE_LABELS = {
    "G": "generátor objednávek (pomocné místo, 1 značka)",
    "Q_B": "objednávky čekající před balením",
    "S_B": "probíhající balení (= obsazený balič)",
    "R_B": "volní baliči",
    "Pc_B": "pauzy baličů, které je ještě třeba vyčerpat",
    "Pz_B": "balič na pauze",
    "Q_K": "objednávky čekající před kontrolou",
    "S_K": "probíhající kontrola (= obsazený kontrolor)",
    "R_K": "volní kontroloři",
    "Pc_K": "pauzy kontrolorů, které je ještě třeba vyčerpat",
    "Pz_K": "kontrolor na pauze",
    "D": "dokončené objednávky (po kontrole)",
}

# --- Množina přechodů T -------------------------------------------------------
TRANSITIONS = ["t_arr", "t_sB", "t_eB", "t_bsB", "t_beB", "t_sK", "t_eK", "t_bsK", "t_beK"]
TRANSITION_LABELS = {
    "t_arr": "vznik objednávky",
    "t_sB": "zahájení balení",
    "t_eB": "dokončení balení",
    "t_bsB": "zahájení pauzy baliče",
    "t_beB": "konec pauzy baliče",
    "t_sK": "zahájení kontroly",
    "t_eK": "dokončení kontroly",
    "t_bsK": "zahájení pauzy kontrolora",
    "t_beK": "konec pauzy kontrolora",
}
# Priority přechodů (Skripta s. 32, vyšší číslo = vyšší priorita, implicitně 0).
# t_bsB a t_sB jsou konfliktní (sdílejí R_B); splatná pauza má přednost před
# zahájením další objednávky – pracovník odejde na pauzu, jakmile dokončí rozpracovanou.
PRIORITY = {t: 0 for t in TRANSITIONS}
PRIORITY.update({"t_bsB": 1, "t_bsK": 1})

# --- Incidenční relace F a váhy W (všechny váhy = 1) -------------------------
# PRE[t]  = vstupní místa přechodu t (hrany P -> T) s vahou
# POST[t] = výstupní místa přechodu t (hrany T -> P) s vahou
PRE: dict[str, dict[str, int]] = {
    "t_arr": {"G": 1},
    "t_sB": {"Q_B": 1, "R_B": 1},
    "t_eB": {"S_B": 1},
    "t_bsB": {"Pc_B": 1, "R_B": 1},
    "t_beB": {"Pz_B": 1},
    "t_sK": {"Q_K": 1, "R_K": 1},
    "t_eK": {"S_K": 1},
    "t_bsK": {"Pc_K": 1, "R_K": 1},
    "t_beK": {"Pz_K": 1},
}
POST: dict[str, dict[str, int]] = {
    "t_arr": {"G": 1, "Q_B": 1},
    "t_sB": {"S_B": 1},
    "t_eB": {"Q_K": 1, "R_B": 1},
    "t_bsB": {"Pz_B": 1},
    "t_beB": {"R_B": 1},
    "t_sK": {"S_K": 1},
    "t_eK": {"D": 1, "R_K": 1},
    "t_bsK": {"Pz_K": 1},
    "t_beK": {"R_K": 1},
}


def capacities(n_packers: int, n_checkers: int) -> dict[str, float]:
    """Kapacitní funkce C: P -> N ∪ {ω}."""
    return {
        "G": 1,
        "Q_B": OMEGA, "S_B": n_packers, "R_B": n_packers, "Pc_B": n_packers, "Pz_B": 1,
        "Q_K": OMEGA, "S_K": n_checkers, "R_K": n_checkers, "Pc_K": n_checkers, "Pz_K": 1,
        "D": OMEGA,
    }


def initial_marking(n_packers: int, n_checkers: int, breaks: bool = False) -> dict[str, int]:
    """Počáteční značení M0 při prázdném startu: volní všichni pracovníci;
    s pauzami má každý pracovník jednu nevyčerpanou pauzu (Pc_B = B, Pc_K = K)."""
    m0 = {p: 0 for p in PLACES}
    m0.update({"G": 1, "R_B": n_packers, "R_K": n_checkers})
    if breaks:
        m0.update({"Pc_B": n_packers, "Pc_K": n_checkers})
    return m0


def arcs() -> list[tuple[str, str, int]]:
    """Seznam orientovaných hran F s vahami W (zdroj, cíl, váha)."""
    out = []
    for t in TRANSITIONS:
        out += [(p, t, w) for p, w in PRE[t].items()]
        out += [(t, p, w) for p, w in POST[t].items()]
    return out


def incidence_matrix() -> np.ndarray:
    """Incidenční matice C = Post − Pre (řádky = místa, sloupce = přechody)."""
    c = np.zeros((len(PLACES), len(TRANSITIONS)), dtype=int)
    for j, t in enumerate(TRANSITIONS):
        for p, w in POST[t].items():
            c[PLACES.index(p), j] += w
        for p, w in PRE[t].items():
            c[PLACES.index(p), j] -= w
    return c


# P-invarianty y (y·C = 0) – váhové vektory nad místy
P_INVARIANTS = {
    "R_B + S_B + Pz_B = B": {"R_B": 1, "S_B": 1, "Pz_B": 1},
    "R_K + S_K + Pz_K = K": {"R_K": 1, "S_K": 1, "Pz_K": 1},
    "G = 1": {"G": 1},
}
# Bilance objednávek není P-invariant (t_arr přidává značku), ale plyne ze stavové
# rovnice M = M0 + C·σ:  Q_B + S_B + Q_K + S_K + D = #odpálení(t_arr) = A.
ORDER_BALANCE = {"Q_B": 1, "S_B": 1, "Q_K": 1, "S_K": 1, "D": 1}


def check_structure() -> dict[str, object]:
    """Strukturální kontrola: bipartitnost, P-invarianty, bilance objednávek."""
    for src, dst, w in arcs():
        bip = (src in PLACES and dst in TRANSITIONS) or (src in TRANSITIONS and dst in PLACES)
        if not bip or w < 1:
            raise AssertionError(f"Neplatná hrana {src}->{dst} (w={w})")
    c = incidence_matrix()
    result = {}
    for name, y in P_INVARIANTS.items():
        vec = np.array([y.get(p, 0) for p in PLACES])
        result[name] = bool(np.all(vec @ c == 0))
    vec = np.array([ORDER_BALANCE.get(p, 0) for p in PLACES])
    effect = vec @ c  # efekt každého přechodu na počet objednávek v síti
    i_arr = TRANSITIONS.index("t_arr")
    result["bilance: jen t_arr mění počet objednávek o +1"] = bool(
        effect[i_arr] == 1 and np.all(np.delete(effect, i_arr) == 0)
    )
    # Pc_* se jen snižuje (každá pauza se vyčerpá nejvýše jednou)
    for st in ("B", "K"):
        row = c[PLACES.index(f"Pc_{st}")]
        result[f"Pc_{st} je nerostoucí"] = bool(np.all(row <= 0))
    return result


class TransitionNotEnabled(RuntimeError):
    """Pokus o odpálení přechodu, který při aktuálním značení není proveditelný."""


@dataclass
class PetriNetMarking:
    """Značení sítě během simulace; hlídá proveditelnost a invarianty.

    Simulační model volá ``fire(t)`` v okamžiku odpovídající události SimPy.
    Pravidlo odpálení dle Skripta.pdf, s. 32: přechod je proveditelný, má-li každé
    vstupní místo dost značek (≥ váha) a výstupní místa nepřekročí kapacitu.
    """

    n_packers: int
    n_checkers: int
    check: bool = True
    keep_log: bool = False
    breaks: bool = False

    def __post_init__(self) -> None:
        self.m = initial_marking(self.n_packers, self.n_checkers, self.breaks)
        self.cap = capacities(self.n_packers, self.n_checkers)
        self.fired = {t: 0 for t in TRANSITIONS}
        self.log: list[tuple[float, str, int, tuple[int, ...]]] = []

    def enabled(self, t: str) -> bool:
        if any(self.m[p] < w for p, w in PRE[t].items()):
            return False
        for p, w in POST[t].items():
            after = self.m[p] - PRE[t].get(p, 0) + w
            if after > self.cap[p]:
                return False
        return True

    def fire(self, t: str, time: float = math.nan, order_id: int = -1) -> None:
        if self.check and not self.enabled(t):
            raise TransitionNotEnabled(f"{t} není proveditelný při značení {self.m} (t={time})")
        for p, w in PRE[t].items():
            self.m[p] -= w
        for p, w in POST[t].items():
            self.m[p] += w
        self.fired[t] += 1
        if self.check:
            self.assert_invariants()
        if self.keep_log:
            self.log.append((time, t, order_id, tuple(self.m[p] for p in PLACES)))

    def assert_invariants(self) -> None:
        m = self.m
        if any(v < 0 for v in m.values()):
            raise AssertionError(f"Záporné značení {m}")
        if m["R_B"] + m["S_B"] + m["Pz_B"] != self.n_packers:
            raise AssertionError(f"Porušen invariant R_B+S_B+Pz_B=B: {m}")
        if m["R_K"] + m["S_K"] + m["Pz_K"] != self.n_checkers:
            raise AssertionError(f"Porušen invariant R_K+S_K+Pz_K=K: {m}")
        if m["G"] != 1:
            raise AssertionError(f"Porušen invariant G=1: {m}")
        if m["Pz_B"] > 1 or m["Pz_K"] > 1:
            raise AssertionError(f"Na pauze je současně více pracovníků jednoho pracoviště: {m}")
        if sum(m[p] for p in ORDER_BALANCE) != self.fired["t_arr"]:
            raise AssertionError(f"Porušena bilance objednávek: {m}, A={self.fired['t_arr']}")


# --- Diagram -------------------------------------------------------------------
def draw_petri_net(path_svg: str, path_png: str | None = None, B: str = "B", K: str = "K") -> None:
    """Nakreslí síť (kruhy = místa, obdélníky = přechody) do SVG/PNG.

    Diagram se kreslí ze stejných struktur PRE/POST jako simulace, takže hrany
    odpovídají formální specifikaci.
    """
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

    pos = {
        "G": (0.6, 3.0), "t_arr": (2.0, 3.0), "Q_B": (3.4, 3.0), "t_sB": (4.8, 3.0),
        "S_B": (6.2, 3.0), "t_eB": (7.6, 3.0), "Q_K": (9.0, 3.0), "t_sK": (10.4, 3.0),
        "S_K": (11.8, 3.0), "t_eK": (13.2, 3.0), "D": (14.6, 3.0),
        "R_B": (6.2, 1.2), "R_K": (11.8, 1.2),
        "t_bsB": (4.9, -0.4), "Pz_B": (6.2, -1.4), "t_beB": (7.5, -0.4), "Pc_B": (3.6, 0.6),
        "t_bsK": (10.5, -0.4), "Pz_K": (11.8, -1.4), "t_beK": (13.1, -0.4), "Pc_K": (9.2, 0.6),
    }
    tokens = {"G": "1", "R_B": B, "R_K": K, "Pc_B": B, "Pc_K": K}
    r, tw, th = 0.42, 0.22, 0.85
    below = {"R_B", "R_K", "Pz_B", "Pz_K", "Pc_B", "Pc_K"}

    fig, ax = plt.subplots(figsize=(15.5, 8.0))
    ax.set_xlim(-0.2, 15.4)
    ax.set_ylim(-3.0, 4.9)
    ax.set_aspect("equal")
    ax.axis("off")

    for p in PLACES:
        x, y = pos[p]
        if p in ("R_B", "R_K"):
            face = "#e8f1fb"
        elif p.startswith("P"):
            face = "#eef7ea"
        elif p == "G":
            face = "#f3f3f3"
        else:
            face = "white"
        ax.add_patch(Circle((x, y), r, fill=True, facecolor=face, edgecolor="black", lw=1.6))
        if p in ("R_B", "R_K"):
            ax.text(x + r + 0.12, y - 0.05, p, ha="left", va="center", fontsize=12, weight="bold")
        elif p in below:
            ax.text(x, y - r - 0.12, p, ha="center", va="top", fontsize=12, weight="bold")
        else:
            ax.text(x, y + r + 0.15, p, ha="center", va="bottom", fontsize=12, weight="bold")
        if p in tokens:
            ax.text(x, y, "●" if tokens[p] == "1" else tokens[p], ha="center", va="center",
                    fontsize=13 if tokens[p] != "1" else 11)
    for t in TRANSITIONS:
        x, y = pos[t]
        if t == "t_arr":
            face = "#fde9d9"
        elif t.startswith("t_bs"):
            face = "#cfe8c4"
        else:
            face = "#333333"
        ax.add_patch(Rectangle((x - tw / 2, y - th / 2), tw, th, facecolor=face, edgecolor="black", lw=1.4))
        lab = t + (" (p=1)" if PRIORITY[t] else "")
        if t.startswith("t_b"):
            ax.text(x, y - th / 2 - 0.1, lab, ha="center", va="top", fontsize=10, style="italic")
            right = t.startswith("t_bs")
            ax.text(x + (0.15 if right else -0.15), y - th / 2 - 0.45, TRANSITION_LABELS[t],
                    ha="right" if right else "left", va="top", fontsize=8, color="#444444")
        else:
            ax.text(x, y + th / 2 + 0.1, lab, ha="center", va="bottom", fontsize=11, style="italic")
            ax.text(x, y + th / 2 + 0.42, TRANSITION_LABELS[t], ha="center", va="bottom", fontsize=8.5,
                    color="#444444")

    def edge_point(node, toward):
        x, y = pos[node]
        tx, ty = toward
        dx, dy = tx - x, ty - y
        d = math.hypot(dx, dy)
        if node in PLACES:
            return x + dx / d * r, y + dy / d * r
        sx = (tw / 2) / abs(dx) if dx else math.inf
        sy = (th / 2) / abs(dy) if dy else math.inf
        s = min(sx, sy)
        return x + dx * s, y + dy * s

    def arrow(a, b, rad=0.0):
        p1 = edge_point(a, pos[b])
        p2 = edge_point(b, pos[a])
        ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=16, lw=1.4,
                                     connectionstyle=f"arc3,rad={rad}", color="black"))

    for src, dst, w in arcs():
        if {src, dst} == {"G", "t_arr"}:
            arrow(src, dst, rad=0.45)
        else:
            arrow(src, dst)

    ax.text(0.0, 4.85,
            "P/T Petriho síť Σ = (P, T, F, W, C, M0); všechny váhy W = 1; "
            f"M0: G = 1, R_B = {B}, R_K = {K}, Pc_B = {B}, Pc_K = {K} (bez pauz Pc = 0), ostatní 0; "
            "C(Pz_B) = C(Pz_K) = 1; C(Q_B) = C(Q_K) = C(D) = ω",
            fontsize=9.5, ha="left", va="top")
    ax.text(0.0, -2.9, "Legenda: ○ místo, ▮ přechod (světle oranžový = externě časovaný zdroj příchodů, "
            "zelený = zahájení pauzy podle plánu, s prioritou p = 1 před zahájením obsluhy), → orientovaná hrana;\n"
            "značka v S_B/S_K = obsluhovaná objednávka i obsazený pracovník; značka v Pz_B/Pz_K = pracovník na pauze.",
            fontsize=9, ha="left", va="bottom", color="#333333")
    fig.tight_layout()
    fig.savefig(path_svg)
    if path_png:
        fig.savefig(path_png, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    import json
    import os

    np.set_printoptions(linewidth=140)
    print("Incidenční matice C (řádky", PLACES, ", sloupce", TRANSITIONS, "):")
    print(incidence_matrix())
    print(json.dumps(check_structure(), ensure_ascii=False, indent=2))
    os.makedirs("results", exist_ok=True)
    draw_petri_net("petri_net.svg", "results/petri_net.png")
    print("Diagram uložen: petri_net.svg, results/petri_net.png")
