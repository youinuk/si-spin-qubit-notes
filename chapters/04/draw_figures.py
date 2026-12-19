"""Generate the teaching figures and numerical simulations for Chapter 4 (v2)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
import numpy as np
from scipy.linalg import expm

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

INK = "#19364b"
TEAL = "#137c79"
ORANGE = "#ac5b32"
GRAY = "#677680"
VIOLET = "#755b97"
GREEN = "#467447"
LIGHT = "#dce9ec"

SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
KET_UP = np.array([1, 0], dtype=complex)
KET_DN = np.array([0, 1], dtype=complex)

plt.rcParams.update({
    "font.size": 10.5,
    "axes.labelsize": 10.5,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.titlepad": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.labelcolor": INK,
    "axes.edgecolor": "#667980",
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "legend.fontsize": 8.6,
    "legend.frameon": False,
    "mathtext.fontset": "stix",
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=240, facecolor="white", pad_inches=0.10)
    plt.close(fig)


def grid(ax, axis="both"):
    ax.grid(axis=axis, color="#d8e3e7", linewidth=0.65)
    ax.set_axisbelow(True)


def Rn(nx, ny, nz, theta):
    return expm(-1j * (theta / 2.0) * (nx * SX + ny * SY + nz * SZ))


def shuttling_modes():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.3, 3.65), layout="constrained",
        gridspec_kw={"width_ratios": [1.0, 1.25]},
    )

    # (a) Bucket-brigade 3-dot sequential transfer (3 stacked potential snapshots)
    x = np.linspace(0, 10, 500)
    def pot_3dot(d1, d2, d3, b12, b23):
        w1 = d1 * np.exp(-((x - 2.0) / 0.72) ** 2)
        w2 = d2 * np.exp(-((x - 5.0) / 0.72) ** 2)
        w3 = d3 * np.exp(-((x - 8.0) / 0.72) ** 2)
        bar1 = b12 * np.exp(-((x - 3.5) / 0.36) ** 2)
        bar2 = b23 * np.exp(-((x - 6.5) / 0.36) ** 2)
        return w1 + w2 + w3 + bar1 + bar2

    snaps = [
        (3.4, -1.05, -0.55, -0.45, 0.55, 0.65, 2.0, r"Step 1: $D_1$"),
        (1.7, -0.50, -1.05, -0.50, 0.25, 0.55, 5.0, r"Step 2: $D_1\to D_2$"),
        (0.0, -0.45, -0.55, -1.05, 0.65, 0.25, 8.0, r"Step 3: $D_2\to D_3$"),
    ]
    for off, d1, d2, d3, b12, b23, ex, lbl in snaps:
        V = off + pot_3dot(d1, d2, d3, b12, b23)
        a.plot(x, V, color=INK, lw=1.7)
        a.scatter(ex, off - 0.72, color=TEAL, s=60, zorder=5)
        a.text(0.15, off + 0.55, lbl, fontsize=8.4, color=INK, weight="bold")
    # Hopping arrows
    a.annotate("", (4.7, 1.25), (2.3, 2.55),
               arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.4, ls="--"))
    a.annotate("", (7.7, -0.45), (5.3, 0.85),
               arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.4, ls="--"))
    for xi, dlbl in [(2.0, "$D_1$"), (5.0, "$D_2$"), (8.0, "$D_3$")]:
        a.text(xi, -1.38, dlbl, ha="center", weight="bold", color=GRAY, fontsize=9.2)
    a.set(title="(a) Bucket-brigade (dot-to-dot)", xlim=(0, 10), ylim=(-1.55, 4.35),
          xticks=[], yticks=[], xlabel="Position along dot array", ylabel="Potential energy (offset)")

    # (b) 4-phase clavier conveyor gates + traveling cosine potential V(x,t) = -V0 cos(kx - w_d t)
    xc = np.linspace(0, 1.45, 500)  # in units of wavelength lambda
    # Top gate bar (G1..G6 at x = 0, 0.25, 0.50, 0.75, 1.00, 1.25)
    gate_colors = [TEAL, ORANGE, VIOLET, GREEN, TEAL, ORANGE]
    gate_names = ["G1", "G2", "G3", "G4", "G5", "G6"]
    for idx, (gx, gc, gn) in enumerate(zip(np.arange(6) * 0.25, gate_colors, gate_names)):
        b.add_patch(Rectangle((gx - 0.085, 3.62), 0.17, 0.42, fc=gc, ec=INK, lw=0.6, alpha=0.35))
        b.text(gx, 3.83, gn, ha="center", va="center", fontsize=8.0, color=INK, weight="bold")
    # Wavelength bracket between G1 and G5
    b.annotate("", (1.0, 4.22), (0.0, 4.22), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2))
    b.text(0.50, 4.28, r"One wavelength $\lambda = 2\pi/k$ (4 gates)", ha="center", va="bottom",
           fontsize=8.3, color=INK, weight="bold")

    phases = [
        (2.55, 0.0, TEAL, r"$\omega_d t = 0$"),
        (1.60, 0.5 * np.pi, ORANGE, r"$\omega_d t = \pi/2$"),
        (0.65, 1.0 * np.pi, VIOLET, r"$\omega_d t = \pi$"),
        (-0.30, 1.5 * np.pi, GREEN, r"$\omega_d t = 3\pi/2$"),
        (-1.25, 2.0 * np.pi, TEAL, r"$\omega_d t = 2\pi$"),
    ]
    for off, ph, col, lbl in phases:
        V = off - 0.34 * np.cos(2 * np.pi * xc - ph)
        b.plot(xc, V, color=col, lw=1.8)
        x_min = ph / (2 * np.pi)
        b.scatter(x_min, off - 0.24, color=col, s=50, edgecolor="white", lw=0.7, zorder=6)
        b.text(1.44, off + 0.04, lbl, ha="right", va="center", fontsize=8.0, color=col, weight="bold")

    # Exact linear guide line passing through every moving-well minimum
    b.plot([0.0, 1.0], [2.31, -1.49], color=GRAY, ls=":", lw=1.3, zorder=2)
    b.text(0.56, 0.72, r"$x(t) = f_d\lambda\,t$", color=GRAY, rotation=-42, fontsize=8.5, weight="bold")

    b.set(title=r"(b) Conveyor mode: $V(x,t)=-V_0\cos(kx-\omega_d t)$",
          xlim=(-0.12, 1.48), ylim=(-1.72, 4.65),
          xticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25],
          xticklabels=["0", r"$\lambda/4$", r"$\lambda/2$", r"$3\lambda/4$", r"$\lambda$", r"$5\lambda/4$"],
          yticks=[], xlabel="Position $x$", ylabel="Potential (offset)")

    save(fig, "shuttling-modes")


def conveyor_waveform():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.35), layout="constrained",
        gridspec_kw={"width_ratios": [1.15, 1.0]},
    )

    # (a) 4-phase sinusoidal waveforms for f_d = 10 MHz (period 100 ns)
    t_ns = np.linspace(0, 120, 500)
    fd = 0.01  # GHz = 10 MHz
    styles = [
        (0, TEAL, "-", r"$V_1$ ($0^\circ$)"),
        (1, ORANGE, "--", r"$V_2$ ($90^\circ$)"),
        (2, VIOLET, "-.", r"$V_3$ ($180^\circ$)"),
        (3, GREEN, ":", r"$V_4$ ($270^\circ$)"),
    ]
    for m, col, ls, lbl in styles:
        a.plot(t_ns, np.cos(2 * np.pi * fd * t_ns - m * np.pi / 2), color=col, ls=ls, lw=2.0, label=lbl)
    a.axhline(0, color="#c8d5db", lw=0.8)
    a.set(title=r"(a) Four-phase clavier waveforms ($f_d=10\,\mathrm{MHz}$)",
          xlim=(0, 120), ylim=(-1.25, 1.48),
          xlabel="Time $t$ (ns)", ylabel=r"Normalized voltage $V_m/V_0$")
    grid(a)
    a.legend(ncol=4, loc="upper center", fontsize=8.1, columnspacing=0.8, handlelength=1.8)

    # (b) Sine vs Square wave harmonic spectrum (why sine waves reduce bandwidth & crosstalk)
    harmonics = np.arange(1, 10)
    sine_amp = np.zeros_like(harmonics, dtype=float)
    sine_amp[0] = 1.0
    sq_amp = np.array([4.0 / (np.pi * n) if n % 2 == 1 else 0.0 for n in harmonics])

    w = 0.34
    b.bar(harmonics - w / 2, sine_amp, width=w, color=TEAL, label="Sine wave (fundamental only)")
    b.bar(harmonics + w / 2, sq_amp, width=w, color=ORANGE, alpha=0.88, label="Square wave (odd harmonics)")
    b.axvspan(3.5, 9.6, color="#f4ebe5", alpha=0.7, zorder=0)
    b.text(6.55, 1.02, "High-frequency region\n(filter attenuation &\ncapacitive crosstalk)",
           ha="center", va="top", fontsize=8.1, color=ORANGE, weight="bold")
    b.set(title=r"(b) Harmonic content ($f_n = n f_d$)",
          xlim=(0.3, 9.6), ylim=(0, 1.48),
          xticks=harmonics, xticklabels=[f"{n}$f_d$" for n in harmonics],
          xlabel="Frequency harmonic", ylabel="Fourier amplitude")
    grid(b, "y")
    b.legend(loc="upper right", fontsize=8.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "conveyor-waveform")


def adiabatic_regimes():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.05, 1.15]},
    )

    # (a) Local magnetic field tilt 0 -> 45 deg over 10 nm (Example 4.2)
    x_nm = np.linspace(0, 10, 200)
    th_deg = 45.0 * (x_nm / 10.0)
    a.plot(x_nm, th_deg, color=TEAL, lw=2.3, label=r"Field axis tilt $\theta(x)$")
    a.fill_between(x_nm, 0, th_deg, color="#dcefeb", alpha=0.55)
    # Draw schematic field vectors along the path
    for xi in [0.5, 3.5, 6.5, 9.5]:
        thi = np.radians(45.0 * xi / 10.0)
        dx_arr = 1.15 * np.sin(thi)
        dy_arr = 11.5 * np.cos(thi)
        a.annotate("", (xi + dx_arr, 2.5 + dy_arr), (xi, 2.5),
                   arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.7))
    a.text(5.2, 41.5, r"$f_L=35\,\mathrm{MHz}$ ($E_Z=0.145\,\mu\mathrm{eV}$)" + "\n"
                      + r"$E_{\mathrm{VS}}=100\,\mu\mathrm{eV}$ ($\omega_v/\omega_L\approx 690$)",
           ha="center", va="top", fontsize=8.2, color=INK,
           bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#c2ccd3", alpha=0.92))
    a.set(title=r"(a) Tilting field region ($0^\circ \to 45^\circ$ over $10\,\mathrm{nm}$)",
          xlim=(-0.3, 10.8), ylim=(0, 52),
          xlabel="Position $x$ (nm)", ylabel=r"Axis tilt angle $\theta$ (deg)")
    grid(a)

    # (b) Exact numerical simulation: Spin non-adiabatic excitation P_+ vs speed v (log scale)
    wL = 2 * np.pi * 0.035  # rad/ns (35 MHz)
    dtheta = np.pi / 4.0
    dx = 10.0
    vs = np.geomspace(0.08, 30.0, 90)
    etas = (dtheta / (dx / vs)) / (2 * wL)
    p_ex = np.zeros_like(vs)
    ket_plus_f = np.array([np.cos(dtheta / 2), np.sin(dtheta / 2)], dtype=complex)
    for idx, vv in enumerate(vs):
        T = dx / vv
        nsteps = 250
        dt_s = T / nsteps
        psi = KET_DN.copy()
        for k in range(nsteps):
            th = dtheta * ((k + 0.5) / nsteps)
            H = 0.5 * wL * (np.sin(th) * SX + np.cos(th) * SZ)
            psi = expm(-1j * H * dt_s) @ psi
        p_ex[idx] = abs(ket_plus_f.conj() @ psi) ** 2

    sudden = np.sin(dtheta / 2) ** 2  # 0.1464
    b.plot(vs, p_ex, color=TEAL, lw=2.3, label=r"Spin non-adiabatic $P_+$ (exact)")
    b.axhline(sudden, color=ORANGE, ls="--", lw=1.4, label=rf"Sudden limit $\sin^2(\pi/8)={sudden:.3f}$")
    # Mark v = 0.2 nm/ns (adiabatic) and v = 5.0 nm/ns (Example 4.2 diabatic)
    for v_mk, lbl, tx, ty, col in [
        (0.2, r"$v=0.2$" + "\n" + r"($\eta=0.036$)", 0.22, 0.048, GREEN),
        (5.0, r"$v=5\,\mathrm{nm/ns}$" + "\n" + r"($\eta=0.89$, diabatic)", 4.6, 0.085, VIOLET),
    ]:
        p_mk = np.interp(v_mk, vs, p_ex)
        b.scatter(v_mk, p_mk, color=col, s=44, zorder=6)
        b.annotate(lbl, (v_mk, p_mk), xytext=(tx, ty), ha="center", fontsize=8.0, color=col, weight="bold",
                   arrowprops=dict(arrowstyle="->", color=col, lw=1.0))

    b.axvspan(0.08, 0.4, color="#dcefeb", alpha=0.45)
    b.axvspan(2.0, 30.0, color="#f5e9e2", alpha=0.45)
    b.text(0.14, 0.168, "Spin\nadiabatic", ha="center", va="top", fontsize=8.0, color=TEAL, weight="bold")
    b.text(13.0, 0.035, "Charge adiabatic,\nspin diabatic", ha="center", va="center",
           fontsize=8.0, color=ORANGE, weight="bold")

    b.set(title=r"(b) Spin excitation vs. shuttle speed $v$", xscale="log",
          xlim=(0.08, 30.0), ylim=(-0.005, 0.185),
          xlabel="Shuttle speed $v$ (nm/ns)",
          ylabel=r"Non-adiabatic probability $P_+$")
    grid(b)
    b.legend(loc="center left", bbox_to_anchor=(0.01, 0.62), fontsize=8.0,
             frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "adiabatic-regimes")


def eta_limitations():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.4), layout="constrained",
        gridspec_kw={"width_ratios": [1.18, 1.0]},
    )

    # (a) Small periodic tilt theta(t) = 0.10*cos(w_d t): eta_max = 0.05 << 1 everywhere, yet resonant flip!
    fL = 50.0  # MHz
    wL = 2 * np.pi * fL * 1e-3
    th0 = 0.10
    dt_s = 0.4
    ts = np.arange(0, 240.0 + dt_s / 2, dt_s)

    def sim_osc(f_drv):
        wd = 2 * np.pi * f_drv * 1e-3
        psi = KET_DN.copy()
        pup = np.zeros_like(ts)
        for i, t in enumerate(ts):
            pup[i] = abs(KET_UP.conj() @ psi) ** 2
            if i < len(ts) - 1:
                tm = t + 0.5 * dt_s
                th = th0 * np.cos(wd * tm)
                H = 0.5 * wL * (np.sin(th) * SX + np.cos(th) * SZ)
                psi = expm(-1j * H * dt_s) @ psi
        return pup

    pup_res = sim_osc(50.0)
    pup_off = sim_osc(35.0)
    a.plot(ts, pup_res, color=ORANGE, lw=2.1, label=r"Resonant $f_{\mathrm{drive}}=f_L=50\,\mathrm{MHz}$")
    a.plot(ts, pup_off, color=TEAL, lw=2.0, ls="--", label=r"Off-resonant $f_{\mathrm{drive}}=35\,\mathrm{MHz}$")
    a.axvline(200.0, color=GRAY, ls=":", lw=1.1)
    a.scatter(200.0, pup_res[int(200.0 / dt_s)], color=ORANGE, s=40, zorder=6)
    a.text(152, 0.34, r"$\theta_0 = 0.10\,\mathrm{rad}$" + "\n"
                      + r"$\eta_{\max} = 0.05 \ll 1$ everywhere," + "\n"
                      + r"yet $P_\uparrow(200\,\mathrm{ns}) \approx 1$!",
           ha="center", va="center", fontsize=8.3, color=INK,
           bbox=dict(boxstyle="round,pad=0.25", facecolor="#fdf6f2", edgecolor=ORANGE, alpha=0.92))
    a.set(title=r"(a) Resonant periodic drive breaks naive $\eta\ll 1$",
          xlim=(0, 240), ylim=(-0.04, 1.18),
          xlabel="Time $t$ (ns)", ylabel=r"Spin-flip probability $P_\uparrow(t)$")
    grid(a)
    a.legend(loc="upper left", fontsize=8.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Two continuous finite-eta linear tilt ramps (0->15 deg, 15->30 deg at eta=0.22)
    # separated by a fixed-axis dwell accumulating dynamic phase phi_mid
    th_step = np.radians(15.0)
    eta_fixed = 0.22
    t_ramp = th_step / (2.0 * eta_fixed)  # in units of 1/w_L
    n_ramp = 200
    dt_r = t_ramp / n_ramp
    u_r1 = np.eye(2, dtype=complex)
    u_r2 = np.eye(2, dtype=complex)
    for k in range(n_ramp):
        frac = (k + 0.5) / n_ramp
        th1 = th_step * frac
        th2 = th_step + th_step * frac
        u_r1 = expm(-1j * 0.5 * (np.sin(th1) * SX + np.cos(th1) * SZ) * dt_r) @ u_r1
        u_r2 = expm(-1j * 0.5 * (np.sin(th2) * SX + np.cos(th2) * SZ) * dt_r) @ u_r2

    psi_1 = u_r1 @ KET_DN
    ket_plus_15 = np.array([np.cos(th_step / 2), np.sin(th_step / 2)], dtype=complex)
    ket_plus_30 = np.array([np.cos(th_step), np.sin(th_step)], dtype=complex)
    p_single = abs(ket_plus_15.conj() @ psi_1) ** 2

    phis = np.linspace(0, 2 * np.pi, 360)
    n15 = (np.sin(th_step), 0.0, np.cos(th_step))
    p_int = np.array([abs(ket_plus_30.conj() @ (u_r2 @ Rn(*n15, ph) @ psi_1)) ** 2 for ph in phis])
    i_max = int(np.argmax(p_int))
    i_min = int(np.argmin(p_int))

    b.plot(phis / np.pi, p_int, color=VIOLET, lw=2.3, label=r"Two-ramp total $P_+$ ($\eta=0.22$)")
    b.axhline(p_single, color=GRAY, ls=":", lw=1.2, label=rf"Single-ramp error ({p_single*100:.2f}%)")
    b.scatter([phis[i_max] / np.pi, phis[i_min] / np.pi], [p_int[i_max], p_int[i_min]],
              color=[ORANGE, TEAL], s=40, zorder=6)
    b.annotate("Constructive\n" + r"($\approx 4\times$ single)", (phis[i_max] / np.pi, p_int[i_max]),
               xytext=(1.35, 0.068), ha="center", fontsize=8.0, color=ORANGE, weight="bold",
               arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0))
    b.annotate("Destructive\n(cancels to 0!)", (phis[i_min] / np.pi, p_int[i_min] + 0.001),
               xytext=(0.81, 0.036), ha="center", fontsize=8.0, color=TEAL, weight="bold",
               arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.0))
    b.set(title=r"(b) Global path interference (fixed $\eta=0.22$)",
          xlim=(0, 2.0), ylim=(-0.004, 0.092),
          xticks=[0, 0.5, 1.0, 1.5, 2.0],
          xticklabels=["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"],
          xlabel=r"Intermediate dynamic phase $\phi_{\mathrm{mid}}$",
          ylabel=r"Final non-adiabatic error $P_+$")
    grid(b)
    b.legend(loc="upper right", fontsize=8.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "eta-limitations")


def fixed_vs_varying_axis():
    fig = plt.figure(figsize=(11.2, 3.65), layout="constrained")
    a = fig.add_subplot(121)
    b = fig.add_subplot(122, projection="3d")

    # (a) Fixed axis vs varying axis schematic along x
    x = np.linspace(0, 100, 300)
    fL_prof = 35.0 + 40.0 * (x / 100.0) ** 1.4
    a.plot(x, fL_prof, color=TEAL, lw=2.3, label=r"Magnitude $f_L(x) \propto |\mathbf{B}(x)|$")
    a.set_ylabel(r"Larmor frequency $f_L(x)$ (MHz)", color=TEAL)
    a.tick_params(axis="y", colors=TEAL)
    a.set(title="(a) Same $f_L(x)$, two different axis behaviors",
          xlim=(0, 100), ylim=(25, 84), xlabel="Shuttle position $x$ (nm)")
    grid(a, "y")

    a2 = a.twinx()
    a2.spines["top"].set_visible(False)
    a2.spines["right"].set_color(ORANGE)
    a2.tick_params(axis="y", colors=ORANGE)
    th_fixed = np.zeros_like(x)
    th_var = 45.0 * np.exp(-((x - 40.0) / 22.0) ** 2)
    l_fix, = a2.plot(x, th_fixed, color=GRAY, lw=1.8, ls=":", label=r"Fixed axis $\theta(x)=0^\circ$ (commuting)")
    l_var, = a2.plot(x, th_var, color=ORANGE, lw=2.2, ls="--", label=r"Varying axis $\theta(x)$ (non-commuting)")
    a2.set_ylabel(r"Field tilt angle $\theta(x)$ (deg)", color=ORANGE)
    a2.set_ylim(-5, 62)

    h1, lb1 = a.get_legend_handles_labels()
    h2, lb2 = a2.get_legend_handles_labels()
    a.legend(h1 + h2, lb1 + lb2, loc="upper left", fontsize=7.9,
             frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) 3D Bloch sphere: Example 4.3 symmetric round trip R_z(pi/4) R_x(pi/2) R_z(pi/4) on |dn>
    t = np.linspace(0, 2 * np.pi, 200)
    zeros = np.zeros_like(t)
    for cx, cy, cz in [
        (np.cos(t), np.sin(t), zeros),
        (np.cos(t), zeros, np.sin(t)),
        (zeros, np.cos(t), np.sin(t)),
    ]:
        b.plot(cx, cy, cz, color="#c2cfd6", lw=0.75, alpha=0.8)
    for axis in np.eye(3):
        b.plot(*np.stack([-axis, axis], axis=-1), color="#c2cfd6", lw=0.6)

    # Path 1: R_z(pi/4) keeps south pole -> R_x(pi/2) moves (0,0,-1) to (0,+1,0) along yz meridian
    s1 = np.linspace(0, np.pi / 2, 120)
    b.plot(np.zeros_like(s1), np.sin(s1), -np.cos(s1), color=TEAL, lw=2.5, label=r"Step 2: $R_x(\pi/2)$")
    # Path 2: R_z(pi/4) moves (0,+1,0) along equator from phi=pi/2 to phi=3*pi/4 -> (-1/sqrt2, +1/sqrt2, 0)
    s2 = np.linspace(np.pi / 2, 3 * np.pi / 4, 80)
    b.plot(np.cos(s2), np.sin(s2), np.zeros_like(s2), color=ORANGE, lw=2.5, label=r"Step 3: $R_z(\pi/4)$")

    # Start & end points
    b.scatter([0], [0], [-1], color=INK, s=42, depthshade=False, zorder=7)
    b.scatter([-1 / np.sqrt(2)], [1 / np.sqrt(2)], [0], color=ORANGE, s=54, depthshade=False, zorder=7)
    b.text(0, 0, 1.18, r"$|\uparrow\rangle$", color=ORANGE, ha="center", fontsize=9.5)
    b.text(0, 0, -1.30, r"$|\downarrow\rangle$ (start & scalar pred.)", color=INK, ha="center", fontsize=8.4)
    b.text(-0.62, 0.72, 0.42, r"Exact end ($P_\uparrow=0.5$)", color=ORANGE, ha="center", fontsize=8.3, weight="bold")
    b.text(1.14, 0, 0, "$+x$", color=GRAY, fontsize=8.5)
    b.text(0, 1.16, 0, "$+y$", color=GRAY, fontsize=8.5)

    b.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08), zlim=(-1.22, 1.18), box_aspect=(1, 1, 1))
    b.view_init(elev=20, azim=-48)
    b.set_axis_off()
    b.set_title(r"(b) $R_z(\frac{\pi}{4})R_x(\frac{\pi}{2})R_z(\frac{\pi}{4})|\downarrow\rangle$ vs. $R_z(\pi)|\downarrow\rangle$")

    save(fig, "fixed-vs-varying-axis")


def roundtrip_phases():
    fig = plt.figure(figsize=(11.2, 3.55), layout="constrained")
    a = fig.add_subplot(121, projection="3d")
    b = fig.add_subplot(122)

    # (a) Unit sphere of n(t): 1D retraced arc (Omega=0) vs 2D closed loop (Omega=pi/2 octant)
    t = np.linspace(0, 2 * np.pi, 200)
    zeros = np.zeros_like(t)
    for cx, cy, cz in [
        (np.cos(t), np.sin(t), zeros),
        (np.cos(t), zeros, np.sin(t)),
        (zeros, np.cos(t), np.sin(t)),
    ]:
        a.plot(cx, cy, cz, color="#c2cfd6", lw=0.75, alpha=0.8)
    for axis in np.eye(3):
        a.plot(*np.stack([-axis, axis], axis=-1), color="#c2cfd6", lw=0.6)

    # 2D loop: spherical octant patch (theta in [0, pi/2], phi in [0, pi/2])
    th_g, ph_g = np.meshgrid(np.linspace(0, np.pi / 2, 24), np.linspace(0, np.pi / 2, 24))
    a.plot_surface(np.sin(th_g) * np.cos(ph_g), np.sin(th_g) * np.sin(ph_g), np.cos(th_g),
                   color=TEAL, alpha=0.22, edgecolor="none")
    # Octant border
    s = np.linspace(0, np.pi / 2, 80)
    a.plot(np.sin(s), np.zeros_like(s), np.cos(s), color=TEAL, lw=2.3)
    a.plot(np.cos(s), np.sin(s), np.zeros_like(s), color=TEAL, lw=2.3)
    a.plot(np.zeros_like(s), np.sin(s), np.cos(s), color=TEAL, lw=2.3)
    a.text(0.56, 0.56, 0.55, r"2D loop" + "\n" + r"$\Omega=\pi/2$", color=TEAL,
           ha="center", fontsize=8.4, weight="bold")

    # 1D retraced arc in phi = -3pi/4 (theta 0 -> pi/4 -> 0)
    s1d = np.linspace(0, np.pi / 3, 60)
    phi_1d = -0.65 * np.pi
    a.plot(np.sin(s1d) * np.cos(phi_1d), np.sin(s1d) * np.sin(phi_1d), np.cos(s1d),
           color=ORANGE, lw=2.6)
    a.text(-0.98, -0.45, 0.48, "1D round trip\n($\\Omega=0$)", color=ORANGE,
           ha="center", fontsize=8.3, weight="bold")
    a.text(0, 0, 1.24, r"$+\hat{\mathbf{z}}$", color=INK, ha="center", fontsize=9.2)
    a.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), zlim=(-1.05, 1.15), box_aspect=(1, 1, 1))
    a.view_init(elev=22, azim=35)
    a.set_axis_off()
    a.set_title(r"(a) Axis path $\hat{\mathbf{n}}(t)$: Berry solid angle $\Omega$")

    # (b) Turnaround pi-pulse echo: residual error for 4 cases
    # Compare return fidelity to target state (|dn> without echo, |up> with echo)
    U_out_2d = Rn(1, 0, 0, np.pi / 4) @ Rn(0, 0, 1, np.pi / 4)
    U_back_2d = Rn(0, 0, 1, np.pi / 4) @ Rn(1, 0, 0, np.pi / 4)
    U_out_3d = Rn(0, 1, 0, np.pi / 4) @ U_out_2d
    U_back_3d = U_back_2d @ Rn(0, 1, 0, np.pi / 4)

    f_no_echo = abs(KET_DN.conj() @ (U_back_2d @ U_out_2d @ KET_DN)) ** 2
    f_2d_y = abs(KET_UP.conj() @ (U_back_2d @ (-1j * SY) @ U_out_2d @ KET_DN)) ** 2
    f_2d_x = abs(KET_UP.conj() @ (U_back_2d @ (-1j * SX) @ U_out_2d @ KET_DN)) ** 2
    f_3d_y = abs(KET_UP.conj() @ (U_back_3d @ (-1j * SY) @ U_out_3d @ KET_DN)) ** 2

    labels = [
        "2D $xz$\nno echo",
        "2D $xz$\n$+\\,Y_\\pi$",
        "2D $xz$\n$+\\,X_\\pi$",
        "3D twist\n$+\\,Y_\\pi$",
    ]
    vals = [f_no_echo, f_2d_y, f_2d_x, f_3d_y]
    cols = [GRAY, TEAL, ORANGE, VIOLET]
    bars = b.bar(np.arange(4), vals, width=0.52, color=cols)
    b.bar_label(bars, labels=[f"{v * 100:.0f}%" for v in vals], padding=3, fontsize=9.0, weight="bold", color=INK)
    b.axhline(1.0, color="#c2ccd3", ls=":", lw=1.0)
    b.set(title=r"(b) Turnaround $\pi$-pulse cancellation",
          xlim=(-0.55, 3.55), ylim=(0, 1.22),
          xticks=np.arange(4), xticklabels=labels,
          ylabel="Target-state return fidelity", yticks=[0, 0.25, 0.5, 0.75, 1.0])
    grid(b, "y")

    save(fig, "roundtrip-phases")


if __name__ == "__main__":
    for fn in (shuttling_modes, conveyor_waveform, adiabatic_regimes,
               eta_limitations, fixed_vs_varying_axis, roundtrip_phases):
        fn()
    print("Generated all 6 Chapter 4 v2 figures.")
