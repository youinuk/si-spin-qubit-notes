"""Generate the teaching models and schematic traces for Chapter 2."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

INK = "#19364b"
TEAL = "#137c79"
ORANGE = "#ac5b32"
GRAY = "#677680"
VIOLET = "#755b97"
GREEN = "#467447"
LIGHT = "#dce9ec"
STATE_COLORS = {"E": GRAY, "L": TEAL, "C": VIOLET, "R": ORANGE}
STATE_MARKERS = {"E": "s", "L": "o", "C": "D", "R": "^"}
U_POINTS = {"E": 64.0, "L": -12.0, "C": -90.0, "R": 6.0}
U_RIGHT = 80.0
EZ = 58.0
LEVER = np.array([[25.0, 5.0], [5.0, 25.0]])

plt.rcParams.update({
    "font.size": 11,
    "axes.labelsize": 11,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.titlepad": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.labelcolor": INK,
    "axes.edgecolor": "#667980",
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "legend.fontsize": 9.5,
    "legend.frameon": False,
    "mathtext.fontset": "stix",
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=235, facecolor="white", pad_inches=0.11)
    plt.close(fig)


def grid(ax, axis="both"):
    ax.grid(axis=axis, color="#d8e3e7", linewidth=0.65)
    ax.set_axisbelow(True)


def voltage(u_left, u_right=U_RIGHT):
    y, x = np.linalg.solve(LEVER, [-u_left, -u_right])
    return x, y


def energies(x, y):
    return -(25 * y + 5 * x), -(5 * y + 25 * x)


def point(ax, name, x, y, offset=(0, 0)):
    color = STATE_COLORS[name]
    ax.scatter(x, y, s=64, marker=STATE_MARKERS[name], color=color,
               edgecolor="white", linewidth=0.85, zorder=8)
    if offset != (0, 0):
        ax.annotate(name, (x, y), xytext=offset, textcoords="offset points",
                    ha="center", va="center", color=color, weight="bold", zorder=9)


def zeeman():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.7, 3.25), layout="constrained",
                               gridspec_kw={"width_ratios": (0.8, 1.45)})
    a.set(title="(a) Zeeman levels", xlim=(0, 1), ylim=(-44, 44), xticks=[],
          yticks=[-29, 0, 29], ylabel=r"Energy ($\mathrm{\mu eV}$)")
    a.hlines([EZ / 2, -EZ / 2], 0.10, 0.54, colors=[ORANGE, TEAL], linewidth=2.6)
    a.axhline(0, color=GRAY, linestyle=":", linewidth=0.9)
    a.text(0.13, 32, r"$|\uparrow\rangle$", color=ORANGE)
    a.text(0.13, -39, r"$|\downarrow\rangle$", color=TEAL)
    a.annotate("", (0.65, EZ / 2), (0.65, -EZ / 2),
               arrowprops=dict(arrowstyle="<->", color=INK, lw=1.5))
    a.text(0.71, 1, "$E_Z$", fontsize=13, va="center")
    a.spines["bottom"].set_visible(False)
    t = np.linspace(0, 2, 600)
    b.plot(t, np.cos(2 * np.pi * t), label=r"$\langle\sigma_x\rangle$", color=TEAL, linewidth=2)
    b.plot(t, np.sin(2 * np.pi * t), label=r"$\langle\sigma_y\rangle$", color=VIOLET, linewidth=1.9, ls="--")
    b.plot(t, t * 0 + 0.5, label=r"$P_\uparrow$", color=ORANGE, linewidth=1.9, ls="-.")
    b.set(title="(b) Free precession from +x", xlim=(0, 2), ylim=(-1.10, 1.32),
          xlabel=r"Time $t f_L$", ylabel="Spin component or probability")
    b.legend(ncol=2, loc="upper right", borderaxespad=0.2, columnspacing=0.85)
    grid(b)
    save(fig, "zeeman")


def gradients():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.7, 3.2), layout="constrained")
    displacement = 0.71
    a.axvspan(-displacement, displacement, color="#dcefeb")
    x = np.linspace(-1.5, 1.5, 100)
    a.plot(x, 0.50 * x, linewidth=2, label=r"$B_\perp$", color=TEAL)
    a.plot(x, 0.15 * x, linewidth=2, ls="--", label=r"$B_\parallel-B_0$", color=ORANGE)
    a.axvline(0, color=GRAY, ls=":", linewidth=1.2)
    a.annotate("", (displacement, -0.68), (-displacement, -0.68),
               arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
    a.text(0, -0.72, r"$2\,\delta X$", ha="center", va="top")
    a.set(title="(a) Static field near the dot", xlabel=r"Position $X-X_0$ (nm)",
          ylabel="Field relative to its center (mT)", ylim=(-0.98, 0.92))
    a.legend(loc="upper left")
    t = np.linspace(0, 2, 600)
    b.plot(t, 0.50 * displacement * np.cos(2 * np.pi * t), color=TEAL, linewidth=2,
           label="Transverse drive")
    b.plot(t, 0.15 * displacement * np.cos(2 * np.pi * t), color=ORANGE, linewidth=2,
           ls="--", label="Longitudinal modulation")
    b.set(title="(b) Field seen by the moving electron", xlabel=r"Time $t f_d$",
          ylabel="AC field (mT)", xlim=(0, 2), ylim=(-0.41, 0.55))
    b.legend(ncol=2, loc="upper center")
    grid(a)
    grid(b)
    save(fig, "edsr-gradient")


def bloch_axes(ax, title):
    t = np.linspace(0, 2 * np.pi, 240)
    zeros = np.zeros_like(t)
    for x, y, z in [
        (np.cos(t), np.sin(t), zeros), (np.cos(t), zeros, np.sin(t)),
        (zeros, np.cos(t), np.sin(t)),
    ]:
        ax.plot(x, y, z, color="#b7c6cd", lw=0.8, alpha=0.85)
    for axis in np.eye(3):
        ax.plot(*np.stack([-axis, axis], axis=-1), color="#b7c6cd", lw=0.65)
    ax.text(0, 0, 1.18, r"$|\uparrow\rangle$", color=ORANGE, ha="center")
    ax.text(0, 0, -1.32, r"$|\downarrow\rangle$", color=TEAL, ha="center")
    ax.set(xlim=(-1.02, 1.02), ylim=(-1.02, 1.02), zlim=(-1.18, 1.12), box_aspect=(1, 1, 1))
    ax.view_init(elev=17, azim=-62)
    ax.set_axis_off()
    ax.set_title(title)


def rotating():
    fig = plt.figure(figsize=(10.8, 3.15), layout="constrained")
    a = fig.add_subplot(131)
    b = fig.add_subplot(132, projection="3d")
    c = fig.add_subplot(133, projection="3d")
    a.set(title="(a) Two circular components", xlim=(-0.25, 1.68), ylim=(-0.95, 1.08),
          xlabel="x component", ylabel="y component", xticks=[], yticks=[], aspect="equal")
    a.axhline(0, color="#b7c6cd", lw=0.8)
    a.axvline(0, color="#b7c6cd", lw=0.8)
    v = np.array([0.56, 0.57])
    for sign, color, name in [(1, TEAL, "Co-rotating"), (-1, VIOLET, "Counter-rotating")]:
        target = v * [1, sign]
        a.annotate("", target, (0, 0), arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
        angle = np.linspace(0.1, 0.84, 45) * sign
        a.plot(0.39 * np.cos(angle), 0.39 * np.sin(angle), color=color, linestyle="--", lw=1.2)
        a.annotate("", (0.39 * np.cos(angle[-1]), 0.39 * np.sin(angle[-1])),
                   (0.39 * np.cos(angle[-7]), 0.39 * np.sin(angle[-7])),
                   arrowprops=dict(arrowstyle="->", color=color, lw=1.1))
        a.text(0.64, 0.65 * sign, name, color=color, va="center", fontsize=9.5)
    a.annotate("", (1.12, 0), (0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    a.text(1.14, -0.14, "Sum", color=ORANGE, fontsize=10)
    for axis, title in [(b, "(b) Laboratory frame"), (c, "(c) Drive frame")]:
        bloch_axes(axis, title)
    theta = np.linspace(0, np.pi, 800)
    for ax, azimuth in [(b, theta * 10), (c, np.zeros(theta.size))]:
        ax.plot(-np.sin(theta) * np.sin(azimuth), np.sin(theta) * np.cos(azimuth),
                -np.cos(theta), color=TEAL, lw=2.1)
        ax.scatter([0, 0], [0, 0], [-1, 1], c=[TEAL, ORANGE], s=25, depthshade=False)
    save(fig, "rotating-frames")


def rabi_probability(t_ns, detuning_mhz, rabi_mhz=5):
    generalized = np.hypot(rabi_mhz, detuning_mhz)
    return (rabi_mhz / generalized) ** 2 * np.sin(np.pi * 1e-3 * generalized * t_ns) ** 2


def rabi():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.8, 3.25), layout="constrained")
    t = np.linspace(0, 400, 700)
    a.plot(t, rabi_probability(t, 0), color=TEAL, lw=2, label="On resonance")
    a.plot(t, rabi_probability(t, 5), color=ORANGE, lw=2, ls="--",
           label="5 MHz detuning")
    a.axvline(100, color=GRAY, ls=":")
    a.scatter(100, 1, color=TEAL, zorder=5)
    a.set(title="(a) Rabi traces", xlim=(0, 400), ylim=(-0.03, 1.22),
          xlabel="Pulse duration (ns)", ylabel=r"$P_\uparrow$")
    grid(a)
    a.legend(ncol=2, loc="upper center")
    t = np.linspace(0, 300, 251)
    detuning = np.linspace(-16, 16, 201)
    probability = rabi_probability(t[None, :], detuning[:, None])
    im = b.pcolormesh(t, detuning, probability, cmap="viridis", shading="auto", vmin=0, vmax=1)
    b.scatter(100, 0, s=40, facecolor="white", edgecolor=INK, lw=0.7)
    b.set(title="(b) Pulse length and detuning", xlabel="Pulse duration (ns)",
          ylabel=r"$f_L-f_d$ (MHz)")
    fig.colorbar(im, ax=b, label=r"$P_\uparrow$", fraction=0.08)
    save(fig, "rabi")


def psb_csd():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 3.90), layout="constrained",
                               gridspec_kw={"width_ratios": [1.0, 1.2]})
    delta_st = 100.0

    # (a) Two-electron CSD including (1,2) and both triple points (13,7), (21,15)
    x = np.linspace(9, 27, 500)
    y = np.linspace(1.5, 18, 480)
    X, Y = np.meshgrid(x, y)
    u_l, u_r = energies(X, Y)
    charge = np.argmin([np.zeros_like(X), u_l, u_r, u_l + u_r + 240, 2 * u_r + 360,
                        u_l + 2 * u_r + 840], axis=0)
    a.pcolormesh(x, y, charge, cmap=ListedColormap(
        ["#ffffff", "#ebe9df", "#e9edf0", "#e4dbef", "#d8ede9", "#eee6dd"]),
        shading="auto", vmin=0, vmax=5, alpha=0.9)

    # In the (0,2) sector, the reservoir edges are u_r = -360 and u_l = -480.
    # The two detuning edges obey u_l - u_r = 120 + epsilon.
    # Intersect the edges in voltage space so the shading ends at the exact vertices.
    window = np.array([
        voltage(-240.0, -360.0),
        voltage(-240.0 + delta_st, -360.0),
        voltage(-480.0, -600.0 - delta_st),
        voltage(-480.0, -600.0),
    ])
    a.fill(*window.T, color=TEAL, alpha=0.25)
    a.plot(*window[[0, 3]].T, color=INK, lw=1.6)
    a.plot(*window[[1, 2]].T, color=ORANGE, ls="--", lw=1.6)
    a.scatter(*window[[0, 3]].T, color=INK, s=18, zorder=6)

    a.annotate("", (15, 7), (13, 9), arrowprops=dict(arrowstyle="->", color=VIOLET, lw=2.1))
    a.scatter(13, 9, color=TEAL, marker="o", s=54, edgecolor="white", lw=0.8, zorder=7)
    a.scatter(15, 7, color=ORANGE, marker="s", s=52, edgecolor="white", lw=0.8, zorder=7)
    a.annotate("D (Control)", (13, 9), xytext=(-8, 9), textcoords="offset points",
               ha="center", weight="bold", fontsize=8.8, color=TEAL)
    a.annotate("E (Readout)", (15, 7), xytext=(8, -6), textcoords="offset points",
               ha="left", va="center", weight="bold", fontsize=8.6, color=ORANGE)

    a.text(11.3, 14.8, "(1,1)", weight="bold", fontsize=10.5)
    a.text(10.3, 4.7, "(0,1)", weight="bold", fontsize=10.5)
    a.text(21.1, 4.3, "(0,2)", weight="bold", fontsize=10.5)
    a.text(23.0, 16.0, "(1,2)", weight="bold", fontsize=10.5)
    a.text(18.4, 9.9, "PSB window", color=TEAL, rotation=42, weight="bold", fontsize=9.0, ha="center", va="center")
    a.text(16.2, 11.5, r"$\varepsilon_2 = 0$", color=INK, rotation=42, fontsize=8.5, ha="center", va="center")
    a.text(22.2, 10.1, r"$\varepsilon_2 = \Delta_{\mathrm{ST}}^{(0,2)}$", color=ORANGE, rotation=42, fontsize=8.4,
           ha="center", va="center")
    a.set(title="(a) Two-electron charge map (CSD)", xlim=(9, 27), ylim=(1.5, 18),
          xlabel=r"Right plunger $\Delta V_R$ (mV)", ylabel=r"Left plunger $\Delta V_L$ (mV)")

    # (b) Coupled 2-electron levels with Zeeman-split T+, T0, T- (low-field example E_Z = 18 ueV)
    e = np.linspace(-60, 138, 500)
    tc = 10.0
    ez_psb = 18.0
    singlet_gap = 2 * np.sqrt(2) * tc
    gap = np.hypot(e, singlet_gap)
    s_ground = 0.5 * (-e - gap)
    s_excited = 0.5 * (-e + gap)

    b.axvspan(0, delta_st, color="#dcefeb", alpha=0.82)
    b.axvline(delta_st, color=ORANGE, ls="--", linewidth=1.1, zorder=1)
    b.axvline(0, color=INK, ls=":", linewidth=1.1, zorder=1)

    b.plot(e, np.full_like(e, ez_psb), color="#8d78ad", lw=1.4, ls="-")
    b.plot(e, np.zeros_like(e), color=VIOLET, lw=2.1, label=r"$T_0(1,1)$")
    b.plot(e, np.full_like(e, -ez_psb), color="#8d78ad", lw=1.4, ls="-", label=r"$T_\pm(1,1)$")

    b.plot(e, delta_st - e + ez_psb, color="#d08a62", lw=1.2, ls="--")
    b.plot(e, delta_st - e, color=ORANGE, lw=2.0, ls="--", label=r"$T_0(0,2)$")
    b.plot(e, delta_st - e - ez_psb, color="#d08a62", lw=1.2, ls="--", label=r"$T_\pm(0,2)$")

    b.plot(e, -e, color=GRAY, lw=1.15, ls=":", label=r"Bare $S(0,2)$")
    b.plot(e, s_ground, color=TEAL, lw=2.4, label=r"$S_-$")
    b.plot(e, s_excited, color=TEAL, lw=1.3, ls="-.", alpha=0.72, label=r"$S_+$")

    b.text(-58.5, ez_psb + 6, r"$T_+$", fontsize=8.3, color="#6d568f", weight="bold")
    b.text(-58.5, 4.5, r"$T_0$", fontsize=8.3, color=VIOLET, weight="bold")
    b.text(-58.5, -ez_psb - 13, r"$T_-$", fontsize=8.3, color="#6d568f", weight="bold")

    b.scatter(-40, 0, color=TEAL, marker="o", s=48, edgecolor="white", lw=0.7, zorder=6)
    b.scatter(40, 0, color=ORANGE, marker="s", s=46, edgecolor="white", lw=0.7, zorder=6)
    b.text(-40, 26, "D", ha="center", weight="bold", color=TEAL, fontsize=9.2)
    b.text(40, 26, "E", ha="center", weight="bold", color=ORANGE, fontsize=9.2)

    e_j = -20.0
    es_j = 0.5 * (-e_j - np.hypot(e_j, singlet_gap))
    b.annotate("", (e_j, 0), (e_j, es_j), zorder=5,
               arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.1,
                               shrinkA=0, shrinkB=0, mutation_scale=7))
    b.annotate(r"$J(\varepsilon_2)$", xy=(e_j, 0.5 * es_j), xytext=(-43, -55),
               ha="center", va="center", fontsize=8.8, color=TEAL, weight="bold",
               arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.0))

    g0 = singlet_gap / 2
    b.annotate("", (0, g0 - 0.5), (0, -g0 + 0.5),
               arrowprops=dict(arrowstyle="<->", color=INK, lw=1.1))
    b.annotate(r"$2\sqrt{2}|t_c|$", xy=(-0.5, -13), xytext=(-14, -85),
               ha="center", va="center", fontsize=8.6, color=INK,
               arrowprops=dict(arrowstyle="->", color=INK, lw=0.95))

    s_at_e = 0.5 * (-40.0 - np.hypot(40.0, singlet_gap))
    b.annotate("", (40, s_at_e), (40, 0), zorder=7,
               arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.9))
    b.text(44, -37, "$T_0\\!\\to\\!S_-$\nrelaxation", color=ORANGE,
           fontsize=8.1, va="center", weight="bold",
           bbox=dict(boxstyle="round,pad=0.14", facecolor="#dcefeb", edgecolor="none", alpha=0.88))

    # The intradot singlet-triplet gap uses the bare singlet as its reference.
    e_st_x = 115.0
    b.annotate("", (e_st_x, delta_st - e_st_x), (e_st_x, -e_st_x),
               arrowprops=dict(arrowstyle="<->", color=INK, lw=1.15))
    b.text(e_st_x + 3, delta_st / 2 - e_st_x, r"$\Delta_{\mathrm{ST}}^{(0,2)}$",
           ha="left", va="center", fontsize=9, color=INK)

    b.set(title=r"(b) Two-electron levels ($t_c=10\,\mu\mathrm{eV}$, $E_Z=18\,\mu\mathrm{eV}$)",
          xlim=(-60, 137), ylim=(-148, 185),
          xlabel=r"Two-electron detuning $\varepsilon_2$ ($\mathrm{\mu eV}$)",
          ylabel=r"Energy relative to $T_0(1,1)$ ($\mathrm{\mu eV}$)")
    b.legend(ncol=2, loc="upper right", fontsize=8.5, columnspacing=0.85, handlelength=1.7,
             frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")
    save(fig, "psb-csd")


def psb_timing():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.9, 3.45), layout="constrained")
    for offset, label, switch, color in [(2, "$S$", 0.12, TEAL),
                                         (1, "$T_0$", 0.7, ORANGE),
                                         (0, r"$T_\pm$", 9, VIOLET)]:
        t = np.linspace(0, 6, 500)
        v = offset + 0.65 * (1 - np.exp(-np.maximum(t - switch, 0) / 0.09))
        a.plot(t, v, color=color, lw=2)
        a.text(5.55, offset + 0.28, label, color=color, weight="bold")
    a.axvline(5, color=GRAY, ls=":")
    a.set(title="(a) Example charge records", xlim=(0, 6), ylim=(-0.18, 2.84), yticks=[],
          xlabel=r"Time at readout ($\mathrm{\mu s}$)", ylabel="Sensor level (offset)")
    t = np.geomspace(0.01, 3000, 550)
    b.axvspan(0.5 * np.log(100), -1000 * np.log(0.99), color="#dcefeb")
    for tau, label, color, style in [(0.5, "$T_0$", ORANGE, "-"), (1000, r"$T_\pm$", VIOLET, "--")]:
        b.plot(t, -np.expm1(-t / tau), color=color, lw=2.1, ls=style, label=label)
    b.axvline(5, color=GRAY, ls=":", label=r"$5\,\mathrm{\mu s}$")
    b.set(title="(b) Probability of charge transfer", xscale="log", xlim=(0.01, 3000),
          ylim=(-0.035, 1.15), xlabel=r"Time at readout ($\mathrm{\mu s}$)", ylabel="Transfer probability")
    b.legend(loc="center left", ncol=1)
    grid(b, "y")
    save(fig, "psb-timing")


def elzerman_csd():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.8, 3.45), layout="constrained",
                               gridspec_kw={"width_ratios": (1.25, 1)})
    x = np.linspace(-5.3, 1.4, 350)
    y = np.linspace(-3.6, 5.6, 350)
    X, Y = np.meshgrid(x, y)
    u_l, u_r = energies(X, Y)
    charge = np.argmin([np.zeros_like(X), u_l - EZ / 2, u_r - EZ / 2,
                        u_l + u_r - EZ + 240], axis=0)
    a.pcolormesh(x, y, charge, cmap=ListedColormap(["#f2eee8", "#dceeea", "#ded8ee", "#c6d7e4"]),
                 shading="auto", vmin=0, vmax=3)
    visible = np.ma.masked_where(u_r <= EZ / 2, u_l)
    a.contourf(x, y, visible, levels=[-EZ / 2, EZ / 2], colors=[ORANGE],
               alpha=0.15, corner_mask=False)
    a.contour(x, y, visible, levels=[-EZ / 2], colors=[ORANGE], linestyles=["--"], linewidths=[1.1])
    a.contour(x, y, visible, levels=[EZ / 2], colors=[INK], linestyles=["-"], linewidths=[1.3])
    xx, yy = np.array([voltage(u) for u in [85, -105]]).T
    a.plot(xx, yy, color=GRAY, lw=1.6, ls=":")
    offsets = {"E": (-16, 0), "L": (14, 3), "C": (-14, 1), "R": (-16, -3)}
    for key, u in U_POINTS.items():
        point(a, key, *voltage(u), offsets[key])
    a.text(-4.85, -2.55, "(0,0)", weight="bold")
    a.text(-4.95, 4.96, "(1,0)", weight="bold")
    a.text(0.16, -2.68, "(0,1)", weight="bold")
    a.set(title="(a) Plunger-voltage plane", xlim=(-5.3, 1.4), ylim=(-3.6, 5.6),
          xlabel=r"Right plunger $\Delta V_R$ (mV)", ylabel=r"Left plunger $\Delta V_L$ (mV)")
    b.axvspan(-29, 29, color="#f2e2d7")
    b.hlines(0, -102, 76, color=GRAY, ls=":", lw=1.25)
    b.axvline(-29, color=ORANGE, ls="--", lw=1.1)
    b.axvline(29, color=INK, linestyle="-", lw=1.2)
    b.text(-33, 0.39, r"$\mu_\uparrow=0$", ha="right", color=ORANGE, fontsize=9.8)
    b.text(33, 0.39, r"$\mu_\downarrow=0$", ha="left", color=INK, fontsize=9.8)
    b.text(0, -0.21, "Selective window", ha="center", color=ORANGE, fontsize=9.5)
    b.text(-70, 0.68, r"$(1,0)$ stable", ha="center", weight="bold", fontsize=10)
    b.text(57, 0.68, r"$(0,0)$ stable", ha="center", weight="bold", fontsize=10)
    for key, u in U_POINTS.items():
        point(b, key, u, 0, (0, 13))
    b.set(title=r"(b) Cut at $u_R=80\,\mathrm{\mu eV}$", xlim=(-105, 80), ylim=(-0.53, 0.92),
          yticks=[], xlabel=r"Mean left-dot addition energy $u_L$ ($\mathrm{\mu eV}$)")
    b.spines["left"].set_visible(False)
    save(fig, "elzerman-csd")


def elzerman_levels():
    fig, axes = plt.subplots(1, 4, figsize=(11.35, 3.3), sharey=True, layout="constrained")
    titles = {"E": "E  Empty", "L": "L  Load", "C": "C  Control", "R": "R  Read"}
    for name, ax in zip(U_POINTS, axes):
        down = U_POINTS[name] - EZ / 2
        up = U_POINTS[name] + EZ / 2
        ax.axhspan(-138, 0, xmin=0.67, color="#deebee")
        ax.axhline(0, color=GRAY, ls=":", linewidth=1.1)
        ax.hlines([down, up], 0.09, 0.59, colors=[TEAL, ORANGE], linewidth=2.2)
        ax.text(0.1, down - 14, rf"$\downarrow\ {down:+.0f}$", color=TEAL, fontsize=10)
        ax.text(0.1, up + 6, rf"$\uparrow\ {up:+.0f}$", color=ORANGE, fontsize=10)
        ax.text(0.97, -132, "Reservoir", fontsize=8.3, ha="right", color=GRAY)
        ax.set(title=titles[name], xlim=(0, 1), ylim=(-141, 124), xticks=[])
        ax.spines["bottom"].set_visible(False)
        if name in ("E", "R"):
            for level, color in ([(up, ORANGE), (down, TEAL)] if name == "E" else [(up, ORANGE)]):
                ax.annotate("", (0.92, level), (0.55, level),
                            arrowprops=dict(arrowstyle="->", color=color, lw=1.5))
        if name in ("L", "R"):
            ax.annotate("", (0.55, down), (0.92, down),
                        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.5))
        if name == "C":
            ax.axvline(0.65, ymin=0.14, ymax=0.83, color=VIOLET, lw=2, ls="--")
            ax.text(0.49, 35, "Barrier\nclosed", ha="center", va="center", color=VIOLET, fontsize=9)
    axes[0].set_ylabel(r"Addition energy ($\mathrm{\mu eV}$)")
    axes[0].text(0.97, 3, r"$\mu_{\rm res}=0$", ha="right", va="bottom", color=GRAY, fontsize=9)
    save(fig, "elzerman-levels")


def elzerman_pulse():
    fig = plt.figure(figsize=(11.1, 3.90), layout="constrained")
    spec = fig.add_gridspec(4, 2, width_ratios=(3.1, 1.35))
    axes = [fig.add_subplot(spec[i, 0]) for i in range(4)]
    zoom = fig.add_subplot(spec[1:, 1])
    edges = [0, 8, 28, 32, 62]
    points = np.array([voltage(u) for u in U_POINTS.values()])
    quantities = [points[:, 0], points[:, 1], [1, 1, 0, 0.61]]
    labels = [r"$\Delta V_R$ (mV)", r"$\Delta V_L$ (mV)", "Barrier", "Drive"]
    for i, ax in enumerate(axes):
        for j, name in enumerate(U_POINTS):
            ax.axvspan(edges[j], edges[j + 1], color=STATE_COLORS[name], alpha=0.10)
        ax.set(xlim=(0, 62))
        ax.set_ylabel(labels[i], fontsize=9.5)
        ax.grid(axis="y", color="#d8e3e7", linewidth=0.65)
        if i < 3:
            ax.stairs(quantities[i], edges, color=INK, linewidth=1.7, baseline=None)
        if i < 2:
            ax.set_yticks([-4, -3] if i == 0 else [-2, 1, 4])
        else:
            ax.set(ylim=(-0.12, 1.22), yticks=[0, 1])
        if i < 3:
            ax.tick_params(axis="x", bottom=False, labelbottom=False)
        else:
            ax.stairs([0, 1, 0], [0, 28.80, 28.90, 62], color=VIOLET, linewidth=1.7, baseline=None)
            ax.set(xlabel=r"Sequence time ($\mathrm{\mu s}$)", xticks=edges)
    axes[0].set_title("(a) Complete pulse sequence", loc="left", pad=13)
    for i, name in enumerate(U_POINTS):
        axes[0].text((edges[i] + edges[i + 1]) / 2, 0.94, name, color=STATE_COLORS[name], weight="bold",
                     transform=axes[0].get_xaxis_transform(), ha="center", va="top")
    zoom.axvspan(0.80, 0.90, color=VIOLET, alpha=0.16)
    zoom.stairs([0, 1, 0], [0.58, 0.80, 0.90, 1.12], color=VIOLET, linewidth=2, baseline=None)
    zoom.annotate("", (0.9, 1.11), (0.8, 1.11), arrowprops=dict(arrowstyle="<->", color=INK))
    zoom.text(0.85, 1.15, "100 ns", ha="center", va="bottom")
    zoom.set(title="(b) Inside C", xlim=(0.58, 1.12), ylim=(-0.11, 1.39),
             xlabel=r"Time since C began ($\mathrm{\mu s}$)", ylabel="Drive envelope",
             yticks=[0, 1], xticks=[0.60, 0.80, 0.90, 1.10])
    grid(zoom)
    fig.align_ylabels(axes)
    save(fig, "elzerman-pulse")


def sensor_pulse(t, start, stop, tau):
    after_start = -np.expm1(-np.maximum(t - start, 0) / tau)
    after_stop = -np.expm1(-np.maximum(t - stop, 0) / tau)
    return after_start - after_stop


def elzerman_traces():
    fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.15), sharey=True, layout="constrained")
    t = np.linspace(0, 20, 2500)
    for ax, title, color, start, stop in [
        (axes[0], "(a) Down stays", TEAL, 24, 25),
        (axes[1], "(b) Up blip detected", ORANGE, 5, 8),
        (axes[2], "(c) Short up blip missed", VIOLET, 5, 5.45),
    ]:
        ax.axhline(0.5, color=INK, linestyle=":", linewidth=1.3)
        ax.plot(t, ((t >= start) & (t < stop)).astype(int), color=GRAY, ls="--", lw=1.1)
        ax.plot(t, sensor_pulse(t, start, stop, 1.0), color=color, lw=2.1)
        ax.set(title=title, xlim=(0, 20), ylim=(-0.09, 1.15),
               xlabel=r"Time in R ($\mathrm{\mu s}$)", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.5, 1])
        grid(ax, "x")
    axes[0].set_ylabel("Normalized sensor signal")
    axes[0].text(18, 0.54, "Threshold", color=INK, ha="right", fontsize=9)
    axes[1].text(4.3, 1.03, "Out", ha="right", color=GRAY, fontsize=9)
    axes[1].text(8.35, 1.03, "In", ha="left", color=GRAY, fontsize=9)
    save(fig, "elzerman-traces")


if __name__ == "__main__":
    for make in (zeeman, gradients, rotating, rabi, psb_csd, psb_timing,
                 elzerman_csd, elzerman_levels, elzerman_pulse, elzerman_traces):
        make()
