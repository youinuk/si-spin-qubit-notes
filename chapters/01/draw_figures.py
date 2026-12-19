"""Draw Chapter 1 schematics and model results (NumPy and Matplotlib)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

OUT = Path(__file__).with_name("figures")
OUT.mkdir(exist_ok=True)
INK = "#202d39"
TEAL = "#086d75"
BROWN = "#9b4b25"
BLUE = "#325885"
GRAY = "#697583"
PURPLE = "#724b83"

plt.rcParams.update({
    "font.size": 11,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": "#758191",
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "legend.framealpha": 0.95,
    "legend.fontsize": 9.4,
    "mathtext.fontset": "stix",
    "savefig.dpi": 250,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", facecolor="white", bbox_inches="tight", pad_inches=0.07)
    plt.close(fig)


def device():
    fig, (well, mos, plan) = plt.subplots(
        1, 3, figsize=(11.3, 3.25), layout="constrained",
        gridspec_kw={"width_ratios": [1, 1, 1.55]},
    )
    for ax in (well, mos):
        ax.set(xlim=(0, 5), ylim=(0, 1.23), yticks=[], xticks=[])
        ax.set_xlabel("Vertical position $z$")
    well.set_ylabel("Conduction-band edge")
    well.set_title("(a) Si/SiGe well", loc="left")
    well.axvspan(1.5, 3.5, color="#dcefeb")
    well.plot([0, 1.5, 1.5, 3.5, 3.5, 5], [.85, .85, .22, .22, .85, .85],
              color=TEAL, lw=2.2)
    for x, label in [(0.75, "SiGe"), (2.5, "Si"), (4.25, "SiGe")]:
        well.text(x, 1.08, label, ha="center")
    well.hlines(.37, 1.72, 3.28, colors=GRAY, linestyles=":", lw=1.15)
    z = np.linspace(1.56, 3.44, 140)
    well.fill_between(z, .37, .37 + .19 * np.sin(np.pi * (z - 1.56) / 1.88) ** 2,
                      color=TEAL, alpha=.55)
    well.text(2.5, .65, "Electron", ha="center", color=TEAL)
    well.hlines(.22, 3.5, 4.15, colors=GRAY, linestyles=":", lw=.9)
    well.annotate("", xy=(4.08, .85), xytext=(4.08, .22),
                  arrowprops={"arrowstyle": "<->", "color": GRAY, "shrinkA": 0, "shrinkB": 0})
    well.text(4.25, .53, r"$\Delta E_c$", color=GRAY, va="center")
    mos.set_title("(b) Si MOS interface", loc="left")
    mos.axvspan(0, 1.2, color="#f4e8d7")
    mos.axvspan(1.2, 5, color="#dcefeb")
    mos.plot([0, 1.2, 1.2, 5], [.98, .98, .22, .86], color=TEAL, lw=2.2)
    mos.text(.56, 1.08, "Oxide", ha="center")
    mos.text(3.17, 1.08, "Si", ha="center")
    z = np.linspace(1.2, 2.92, 140)
    density = (z - 1.2) ** 2 * np.exp(-4.15 * (z - 1.2))
    mos.hlines(.51, 1.2, 2.92, colors=GRAY, linestyles=":", lw=1.15)
    mos.fill_between(z, .51, .51 + .187 * density / np.max(density),
                     color=TEAL, alpha=.55)
    mos.text(2.28, .77, "Electron", ha="center", color=TEAL)
    plan.set(xlim=(0, 11), ylim=(0, 6.2), aspect="equal")
    plan.axis("off")
    plan.set_title("(c) Double dot, top view", loc="left")
    plan.add_patch(FancyBboxPatch((.15, 3.13), 10.7, .64, boxstyle="round,pad=0.04",
                                 fc="#e4edf2", ec="none"))
    for x, label in [(1.0, "Reservoir"), (10, "Reservoir")]:
        plan.text(x, 4.48, label, ha="center", fontsize=8.5, color=GRAY)
        plan.plot([x, x], [3.75, 4.24], color=GRAY, lw=.85)
    for x, label in [(2.4, "L"), (5.5, "M"), (8.6, "R")]:
        plan.add_patch(Rectangle((x - .21, 2.8), .42, 1.28, fc="#dea77d", ec=BROWN, lw=.6))
        plan.text(x, 4.42, fr"$B_{{\mathrm{{{label}}}}}$", ha="center", color=BROWN)
    for x, label in [(3.85, "L"), (7.15, "R")]:
        plan.add_patch(FancyBboxPatch((x - .67, 2.99), 1.34, 1.83, boxstyle="round,pad=0.04",
                                     fc="#c8e6df", ec=TEAL, lw=.6, alpha=.90))
        plan.add_patch(Circle((x, 3.45), .27, facecolor=TEAL, edgecolor="none"))
        plan.text(x, 3.45, label, ha="center", va="center", color="white", fontsize=9)
        plan.text(x, 5.02, fr"$P_{{\mathrm{{{label}}}}}$", ha="center", color=TEAL)
    plan.add_patch(Circle((5.5, 1.34), .48, fc="#e1d8eb", ec=PURPLE, lw=.9))
    for x in (3.85, 7.15):
        plan.plot([5.5, x], [1.7, 3.0], ":", color=PURPLE, lw=1.1)
    plan.text(5.5, .48, "Charge sensor", ha="center", color=PURPLE)
    save(fig, "device")


def degrees_of_freedom():
    fig, ax = plt.subplots(figsize=(10.9, 3.0), layout="constrained")
    ax.set(xlim=(0, 8.9), ylim=(-100, 1260), xticks=[],
           yticks=[0, 250, 500, 750, 1000, 1250], ylabel=r"Energy ($\mu$eV)")
    ax.spines["bottom"].set_visible(False)
    ax.grid(axis="y", lw=.55, color="#e1e6e9")
    ax.axhline(0, color="#aab7bf", ls=":", lw=1, zorder=2)
    ax.add_patch(FancyBboxPatch((.31, -48), 2.28, 151, boxstyle="round,pad=0.04",
                                fc="#daede9", ec="none", zorder=1))
    for x, offset, title, color in [
        (.54, 0, "Ground orbital and valley", TEAL),
        (3.43, 150, "Excited valley", BROWN),
        (6.24, 1000, "Excited orbital", BLUE),
    ]:
        ax.text(x + .8, 1200, title, ha="center", weight="bold", color=color)
        for shift, spin, alignment in [(0, r"\downarrow", "top"), (58, r"\uparrow", "bottom")]:
            y = offset + shift
            ax.hlines(y, x, x + 1.35, color=color, lw=2.3, zorder=3)
            ax.text(x + 1.48, y, rf"$|\!{spin}\rangle$", va=alignment, color=color)
    ax.text(1.42, 353, "Computational subspace", color=TEAL, ha="center")
    ax.annotate("", xy=(1.42, 125), xytext=(1.42, 295),
                arrowprops={"arrowstyle": "->", "color": TEAL})
    ax.annotate("", xy=(2.70, 58), xytext=(2.70, 0),
                arrowprops={"arrowstyle": "<->", "color": TEAL, "mutation_scale": 7,
                            "shrinkA": 0, "shrinkB": 0})
    ax.text(2.80, 38, r"$E_Z$", color=TEAL, va="center")
    ax.annotate("", xy=(5.36, 150), xytext=(5.36, 0),
                arrowprops={"arrowstyle": "<->", "color": BROWN})
    ax.text(5.55, 130, r"$E_{\mathrm{VS}}$", color=BROWN, va="center")
    ax.annotate("", xy=(8.03, 1000), xytext=(8.03, 0),
                arrowprops={"arrowstyle": "<->", "color": BLUE})
    ax.text(8.18, 513, r"$\Delta E_{\mathrm{orb}}$", color=BLUE, va="center")
    save(fig, "degrees-of-freedom")


def charge_energies(x, y):
    left = -25 * y - 5 * x
    right = -5 * y - 25 * x
    return left, right, left + right + 240


def charge_stability():
    fig, (csd, scan) = plt.subplots(
        1, 2, figsize=(10.7, 3.65), layout="constrained",
        gridspec_kw={"width_ratios": [1.05, 1.3]},
    )
    values = np.linspace(-4, 11, 600)
    x, y = np.meshgrid(values, values)
    left, right, pair = charge_energies(x, y)
    ground = np.argmin([np.zeros_like(x), left, right, pair], axis=0)
    csd.pcolormesh(x, y, ground, shading="auto",
                   cmap=ListedColormap(["#f1f2f4", "#dcefeb", "#faecdf", "#e8e5f3"]))
    for x_line, y_line in [
        (values, -.2 * values), (values, 9.6 - .2 * values),
        (-.2 * values, values), (9.6 - .2 * values, values),
    ]:
        energies = np.sort([np.zeros_like(x_line), *charge_energies(x_line, y_line)], axis=0)
        valid = np.isclose(energies[0], energies[1])
        csd.plot(x_line[valid], y_line[valid], color=GRAY, lw=1.15)
    csd.plot([0, 8], [0, 8], color=INK, lw=2.0)
    csd.scatter([0, 8], [0, 8], c=INK, s=14, zorder=4)

    # Path 1: A-M-B interdot
    csd.annotate("", xy=(6.50, 1.50), xytext=(1.50, 6.50),
                 arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.85})
    csd.scatter([1.5, 4, 6.5], [6.5, 4, 1.5], s=26, c=BLUE, zorder=5)
    # Path 2: O-L load
    csd.annotate("", xy=(-1.0, 2.0), xytext=(-3.0, 0.0),
                 arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 1.75, "ls": "--"})
    csd.scatter([-3.0], [0.0], s=26, c=TEAL, marker="o", zorder=5)
    csd.scatter([-1.0], [2.0], s=30, c=TEAL, marker="^", zorder=5)
    # Path 3: A-C right plunger only
    csd.annotate("", xy=(6.5, 6.5), xytext=(1.5, 6.5),
                 arrowprops={"arrowstyle": "->", "color": PURPLE, "lw": 1.75, "ls": "-."})
    csd.scatter([6.5], [6.5], s=30, c=PURPLE, marker="s", zorder=5)

    for xi, yi, label, col in [
        (.62, 6.15, "A", BLUE), (4.36, 4.22, "M", BLUE), (6.88, 1.75, "B", BLUE),
        (-3.65, -0.78, "O", TEAL), (-0.75, 2.38, "L", TEAL), (6.85, 6.18, "C", PURPLE),
    ]:
        csd.text(xi, yi, label, color=col, weight="bold", fontsize=9.5)
    for xi, yi, label in [(-1.55, -2.05, "(0,0)"), (.0, 9.25, "(1,0)"),
                          (9.1, 0.25, "(0,1)"), (9.55, 9.55, "(1,1)")]:
        csd.text(xi, yi, label, ha="center", va="center", weight="bold")

    csd.legend(handles=[
        Line2D([], [], color=BLUE, lw=1.8, label="A–M–B: interdot"),
        Line2D([], [], color=TEAL, lw=1.7, ls="--", label="O–L: load"),
        Line2D([], [], color=PURPLE, lw=1.7, ls="-.", label="A–C: right plunger only"),
    ], loc="lower right", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92)

    csd.set(title="(a) Three gate-voltage paths", xlim=(-4, 11), ylim=(-4, 11),
            xticks=[-2, 0, 2, 4, 6, 8, 10], yticks=[-2, 0, 2, 4, 6, 8, 10],
            xlabel=r"Right plunger $\Delta V_R$ (mV)",
            ylabel=r"Left plunger $\Delta V_L$ (mV)", aspect="equal")

    s = np.linspace(0, 1, 201)
    left, right, pair = charge_energies(1.5 + 5 * s, 6.5 - 5 * s)
    scan.plot(s, left, color=TEAL, lw=2.2, label=r"$E(1,0)$")
    scan.plot(s, right, color=BROWN, lw=2.2, label=r"$E(0,1)$")
    assert np.allclose(pair, 0)
    scan.axhline(0, color=GRAY, ls="--", lw=1.35, label=r"$E(0,0)=E(1,1)$")
    scan.axvline(.5, color=GRAY, ls=":", lw=.9)
    scan.scatter([.5], [-120], color=BLUE, zorder=4)
    scan.set(title="(b) Charge energies along A to B", xlim=(0, 1), ylim=(-190, 30),
             xticks=[0, .5, 1], xticklabels=["A", "M", "B"],
             xlabel="Progress along the pulse", ylabel=r"Energy ($\mu$eV)")
    scan.legend(loc="lower center", ncols=3)
    save(fig, "charge-stability")


def double_well():
    fig, axes = plt.subplots(1, 3, figsize=(11.1, 2.9), sharey=True, layout="constrained")
    x = np.linspace(-3.4, 3.4, 400)
    barrier = 86.0 * np.exp(-x ** 2 / 0.42)
    base_l = np.exp(-(x + 1.35) ** 2 / 0.44)
    base_r = np.exp(-(x - 1.35) ** 2 / 0.44)

    configs = [
        ("A: Left lower", -170, -70),
        ("M: Balanced", -120, -120),
        ("B: Right lower", -70, -170),
    ]
    for idx, (ax, (title, uL, uR)) in enumerate(zip(axes, configs)):
        # Smooth schematic potential well whose minima track uL, uR below the quantized lines
        V = -35.0 + barrier + (uL - 28.0) * base_l + (uR - 28.0) * base_r
        ax.axhline(0, color=GRAY, ls=":", lw=1.1)
        ax.plot(x, V, color=INK, lw=1.8)
        ax.hlines(uL, -1.75, -0.95, color=TEAL, lw=2.6)
        ax.hlines(uR, 0.95, 1.75, color=BROWN, lw=2.6)
        ax.text(-1.35, uL + 11, r"$u_L$", ha="center", va="bottom", color=TEAL, weight="bold", fontsize=10)
        ax.text(1.35, uR + 11, r"$u_R$", ha="center", va="bottom", color=BROWN, weight="bold", fontsize=10)
        ax.set(title=title, xlim=(-3.4, 3.4), ylim=(-255, 105), xticks=[],
               xlabel="Position along the double dot")
        if idx == 0:
            ax.set_ylabel(r"Energy ($\mu$eV)")
            ax.text(-3.25, 8, r"$\mu_{\mathrm{res}}=0$", ha="left", va="bottom", color=GRAY, fontsize=9)
    save(fig, "double-well")


def charge_eigenstates():
    fig, (levels, prob) = plt.subplots(1, 2, figsize=(11.1, 3.25), layout="constrained")
    detuning = np.linspace(-110, 110, 401)
    for tc, ls, lbl in [(10.0, "-", r"$t_c=10\,\mu\mathrm{eV}$"),
                        (20.0, "--", r"$t_c=20\,\mu\mathrm{eV}$")]:
        gap = np.hypot(detuning, 2 * tc)
        levels.plot(detuning, gap / 2, color=BROWN, ls=ls, lw=2.1)
        levels.plot(detuning, -gap / 2, color=TEAL, ls=ls, lw=2.1)
        right = .5 * (1 + detuning / gap)
        prob.plot(detuning, 1 - right, color=TEAL, ls=ls, lw=2.1,
                  label=r"Left $P_L^{(-)}$" if tc == 10.0 else None)
        prob.plot(detuning, right, color=BROWN, ls=ls, lw=2.1,
                  label=r"Right $P_R^{(-)}$" if tc == 10.0 else None)

    for sign in (1, -1):
        levels.plot(detuning, sign * detuning / 2, ":", color=GRAY, lw=1.15)
    levels.annotate("", xy=(0, 10), xytext=(0, -10),
                    arrowprops={"arrowstyle": "<->", "color": BLUE, "lw": 1.3})
    levels.text(6, 0, r"$2|t_c|$", color=BLUE, va="center", weight="bold")
    levels.set(title="(a) Energy eigenvalues", ylim=(-62, 70),
               ylabel=r"$E-\bar u$ ($\mu$eV)")
    levels.legend(handles=[
        Line2D([], [], color=INK, ls="-", lw=2.0, label=r"$t_c=10\,\mu\mathrm{eV}$"),
        Line2D([], [], color=INK, ls="--", lw=2.0, label=r"$t_c=20\,\mu\mathrm{eV}$"),
        Line2D([], [], color=GRAY, ls=":", lw=1.3, label=r"$t_c=0$"),
    ], loc="upper center", ncols=3, fontsize=8.8)

    prob.axvline(0, color=GRAY, ls=":", lw=.9)
    prob.plot(0, .5, "o", color=BLUE, ms=5)
    prob.set(title="(b) Ground-state charge probabilities", ylim=(-.04, 1.26),
             ylabel="Probability", yticks=[0, .25, .5, .75, 1])
    prob.legend(loc="upper center", ncols=1, fontsize=9.0)
    for ax in (levels, prob):
        ax.set(xlim=(-110, 110), xticks=[-100, -50, 0, 50, 100],
               xlabel=r"Detuning $\varepsilon$ ($\mu$eV)")
    save(fig, "charge-eigenstates")


def transfer():
    fig, (pulse, result, lz) = plt.subplots(
        1, 3, figsize=(11.3, 3.1), layout="constrained",
        gridspec_kw={"width_ratios": [1.05, 1.0, 1.05]},
    )
    time = np.linspace(0, 1.05, 250)
    for duration, color, label in [(1, TEAL, "Slow sweep"), (.28, BROWN, "Fast sweep")]:
        eps = np.minimum(time / duration, 1) * 200 - 100
        pulse.plot(time, eps, color=color, label=label, lw=2.2)
        pulse.scatter(duration / 2, 0, color=color, zorder=4, s=22)
    pulse.axhline(0, color=GRAY, ls=":", lw=.9)
    pulse.set(title="(a) Pulses along the same gate path", xlim=(0, 1.06), ylim=(-117, 138),
              xlabel="Time / slow-sweep duration",
              ylabel=r"Detuning $\varepsilon$ ($\mu$eV)")
    pulse.legend(loc="lower right", fontsize=8.6)

    right_ad = .5 * (1 + 100 / np.hypot(100, 20))
    ex_fast = 100 ** 2 / (100 ** 2 + 20 ** 2)
    for offset, heights, color, label in [
        (-.18, [right_ad, 0.0], TEAL, "Adiabatic limit"),
        (.18, [1 - right_ad, ex_fast], BROWN, "Sudden limit"),
    ]:
        locations = np.arange(2) + offset
        bars = result.bar(locations, heights, width=.33, color=color, label=label)
        result.bar_label(bars, labels=[f"{100 * p:.2f}%" if p else "0%" for p in heights],
                         padding=2, fontsize=8.5, color=color)
    result.set(title="(b) Just after arrival", xlim=(-.46, 1.46),
               ylim=(0, 1.28), xticks=[0, 1],
               xticklabels=["Right dot", "Excited state"],
               ylabel="Probability", yticks=[0, .25, .5, .75, 1])
    result.legend(loc="upper center", ncols=2, fontsize=8.2, columnspacing=0.8)

    # (c) Landau-Zener estimate for tc = 5, 10 ueV
    hbar = 0.6582119569
    rates = np.geomspace(75.0, 1500.0, 300)
    p5 = np.exp(-2 * np.pi * (5.0 ** 2) / (hbar * rates))
    p10 = np.exp(-2 * np.pi * (10.0 ** 2) / (hbar * rates))
    lz.loglog(rates, p5, color=BROWN, ls="--", lw=2.1, label=r"$t_c=5\,\mu\mathrm{eV}$")
    lz.loglog(rates, p10, color=TEAL, ls="-", lw=2.2, label=r"$t_c=10\,\mu\mathrm{eV}$")
    pts_r = np.array([100.0, 500.0])
    pts_p = np.exp(-2 * np.pi * (10.0 ** 2) / (hbar * pts_r))
    lz.scatter(pts_r, pts_p, color=TEAL, s=28, zorder=5)
    lz.set(title="(c) Landau–Zener estimate", xlim=(75, 1500), ylim=(2e-6, 1.6),
           xticks=[100, 500, 1000], xticklabels=["100", "500", "1000"],
           xlabel=r"Sweep rate $|\dot\varepsilon|$ ($\mu$eV/ns)", ylabel=r"$P_{\mathrm{ex}}$")
    lz.legend(loc="lower right", fontsize=8.5)
    save(fig, "transfer")


def two_electron_psb():
    fig, (csd, lvl) = plt.subplots(
        1, 2, figsize=(10.8, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.0, 1.28]},
    )
    vx = np.linspace(6, 18, 450)
    vy = np.linspace(2, 14, 450)
    X, Y = np.meshgrid(vx, vy)
    uL = -25 * Y - 5 * X
    uR = -5 * Y - 25 * X
    # Allowed states: (0,0), (1,0), (0,1), (1,1), (0,2), (1,2)
    E_stack = [np.zeros_like(X), uL, uR, uL + uR + 240, 2 * uR + 360, uL + 2 * uR + 840]
    g = np.argmin(E_stack, axis=0)
    csd.pcolormesh(vx, vy, g, shading="auto",
                   cmap=ListedColormap(["#f1f2f4", "#dcefeb", "#faecdf", "#e8e5f3", "#dbe9f6", "#f2ece4"]),
                   vmin=0, vmax=5)
    # Boundary line (1,1)-(0,2): uL - uR - 120 = 0 => 20(x - y) = 120 => y = x - 6
    x_seg = np.linspace(13, 18, 100)
    csd.plot(x_seg, x_seg - 6, color=INK, lw=1.8)
    # D=(13,9) -> E=(15,7)
    csd.annotate("", xy=(15, 7), xytext=(13, 9),
                 arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.85})
    csd.scatter([13, 15], [9, 7], color=BLUE, s=30, zorder=5)
    csd.text(12.35, 9.1, "D", color=BLUE, weight="bold", fontsize=9.8)
    csd.text(15.25, 7.2, "E", color=BLUE, weight="bold", fontsize=9.8)
    csd.text(7.8, 11.4, "(1,1)", ha="center", weight="bold")
    csd.text(7.3, 7.6, "(1,0)", ha="center", weight="bold")
    csd.text(11.1, 4.4, "(0,1)", ha="center", weight="bold")
    csd.text(16.1, 4.6, "(0,2)", ha="center", weight="bold")
    csd.set(title="(a) Two-electron interdot boundary", xlim=(6, 18), ylim=(2, 14),
            xticks=[6, 10, 14, 18], yticks=[2, 6, 10, 14],
            xlabel=r"$\Delta V_R$ (mV)", ylabel=r"$\Delta V_L$ (mV)", aspect="equal")

    e2 = np.linspace(-50, 135, 300)
    lvl.axvspan(0, 100, color="#dcefeb", alpha=0.82)
    lvl.axhline(0, color=GRAY, ls=":", lw=1.6, label=r"$S, T(1,1)$")
    lvl.plot(e2, -e2, color=TEAL, lw=2.2, label=r"$S(0,2)$")
    lvl.plot(e2, 100 - e2, color=BROWN, ls="--", lw=2.1, label=r"$T(0,2)$")
    lvl.scatter([-40, 40], [0, 0], color=BLUE, s=30, zorder=5)
    lvl.text(-40, 11, "D", ha="center", color=BLUE, weight="bold")
    lvl.text(40, 11, "E", ha="center", color=BLUE, weight="bold")
    lvl.text(50, 118, "PSB window", ha="center", color=TEAL, weight="bold", fontsize=10)
    lvl.set(title="(b) Uncoupled two-electron levels", xlim=(-50, 135), ylim=(-140, 165),
            xlabel=r"Two-electron detuning $\varepsilon_2$ ($\mu$eV)",
            ylabel=r"Energy relative to $(1,1)$ ($\mu$eV)")
    lvl.legend(loc="lower left", fontsize=8.8)
    save(fig, "two-electron")


if __name__ == "__main__":
    device()
    degrees_of_freedom()
    charge_stability()
    double_well()
    charge_eigenstates()
    transfer()
    two_electron_psb()
    print("Generated all 7 Chapter 1 figures.")
