"""Generate the teaching figures and numerical simulations for Chapter 5 (v2)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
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

G_MUB_OVER_H = 2.0 * 57.883818060 / 4.135667697  # GHz / T (~27.9925)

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
    "legend.fontsize": 8.4,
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


def periodic_field_drive():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.4), layout="constrained",
        gridspec_kw={"width_ratios": [1.05, 1.1]},
    )

    # (a) Static periodic transverse magnetic field B_perp(X) = B1 cos(2*pi*X / Lambda)
    lam = 200.0  # nm
    B1 = 0.25    # mT
    X = np.linspace(0, 600, 600)
    Bperp = B1 * np.cos(2 * np.pi * X / lam)
    a.plot(X, Bperp, color=TEAL, lw=2.2, label=r"$B_\perp(X) = B_1\cos(2\pi X/\Lambda)$")
    a.fill_between(X, 0, Bperp, color="#dcefeb", alpha=0.55)
    a.axhline(0, color=GRAY, ls=":", lw=0.9)
    # Mark one spatial period Lambda
    a.annotate("", (400, 0.285), (200, 0.285), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.3))
    a.text(300, 0.305, r"Period $\Lambda = 200\,\mathrm{nm}$", ha="center", va="bottom",
           fontsize=8.6, color=INK, weight="bold")
    a.annotate("", (150, 0.0), (50, 0.0), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2.0))
    a.text(100, 0.045, r"$X(t)=vt$", ha="center", va="bottom", color=ORANGE, fontsize=8.8, weight="bold")

    a.set(title=r"(a) Static periodic transverse field ($B_1=0.25\,\mathrm{mT}$)",
          xlim=(0, 600), ylim=(-0.34, 0.39),
          xlabel="Shuttle position $X$ (nm)", ylabel=r"Transverse field $B_\perp$ (mT)")
    grid(a)

    # (b) Time-domain effective AC drive seen by the moving electron: f_d = v / Lambda
    t = np.linspace(0, 60, 600)
    f_res = 10.0 / lam * 1e3  # 50 MHz (v = 10 m/s)
    f_fast = 14.0 / lam * 1e3  # 70 MHz (v = 14 m/s)
    b.plot(t, B1 * np.cos(2 * np.pi * f_res * 1e-3 * t), color=TEAL, lw=2.2,
           label=r"$v=10\,\mathrm{m/s}\;\Rightarrow\;f_d=50\,\mathrm{MHz}$ (resonant)")
    b.plot(t, B1 * np.cos(2 * np.pi * f_fast * 1e-3 * t), color=ORANGE, lw=1.9, ls="--",
           label=r"$v=14\,\mathrm{m/s}\;\Rightarrow\;f_d=70\,\mathrm{MHz}$ (detuned)")
    b.axhline(0, color=GRAY, ls=":", lw=0.9)
    b.annotate("", (20, -0.285), (0, -0.285), arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.2))
    b.text(10, -0.305, r"$1/f_d = 20\,\mathrm{ns}$", ha="center", va="top", fontsize=8.3, color=TEAL, weight="bold")

    b.set(title=r"(b) Effective AC drive seen by spin ($f_d = v/\Lambda$)",
          xlim=(0, 60), ylim=(-0.37, 0.42),
          xlabel="Time $t$ (ns)", ylabel=r"Effective AC field $B_\perp[X(t)]$ (mT)")
    grid(b)
    b.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "periodic-field-drive")


def conveyor_edsr_chevron():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.0, 1.25]},
    )

    # (a) Reciprocating trajectory X(t) = A_x cos(2*pi*f_rt*t) & resulting B_perp(t)
    t_cyc = np.linspace(0, 3.0, 400)  # in units of round-trip period T_rt
    Ax = 20.0
    b_perp = 0.025  # mT/nm -> B1 = 0.50 mT
    a.plot(t_cyc, Ax * np.cos(2 * np.pi * t_cyc), color=TEAL, lw=2.3, label=r"Position $X(t)$ (nm)")
    a.axhline(0, color=GRAY, ls=":", lw=0.9)
    a.set_ylabel("Position $X(t)$ (nm)", color=TEAL)
    a.tick_params(axis="y", colors=TEAL)
    a.set(title=r"(a) Reciprocating shuttle ($A_x=20\,\mathrm{nm}$, $b_\perp=0.025\,\mathrm{mT/nm}$)",
          xlim=(0, 3.0), ylim=(-30, 30), xlabel=r"Time in round-trip cycles $t / T_{\mathrm{rt}}$")
    grid(a, "x")

    a2 = a.twinx()
    a2.spines["top"].set_visible(False)
    a2.spines["right"].set_color(ORANGE)
    a2.tick_params(axis="y", colors=ORANGE)
    a2.plot(t_cyc, b_perp * Ax * np.cos(2 * np.pi * t_cyc), color=ORANGE, lw=1.7, ls="--",
            label=r"$B_\perp[X(t)]$ (mT)")
    a2.set_ylabel(r"Transverse field $B_\perp$ (mT)", color=ORANGE)
    a2.set_ylim(-0.65, 0.75)

    a.annotate("", (1.0, -23.0), (0.0, -23.0), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2))
    a.text(0.5, -25.0, r"Period $T_{\mathrm{rt}} = 1/f_{\mathrm{rt}}$", ha="center", va="top",
           fontsize=8.2, color=INK, weight="bold")
    h1, l1 = a.get_legend_handles_labels()
    h2, l2 = a2.get_legend_handles_labels()
    a.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=8.0,
             frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Exact RWA / TDSE Rabi chevron in (N_rt, f_rt) around f_avg = 120 MHz, f_R = 7.0 MHz
    f_avg = 120.0  # MHz
    f_R = G_MUB_OVER_H * (b_perp * Ax * 1e-3) / 2.0 * 1e3  # 7.00 MHz
    n_rt = np.linspace(0, 22, 220)
    f_rt = np.linspace(102, 138, 180)
    N_grid, F_grid = np.meshgrid(n_rt, f_rt)
    t_ns = N_grid * (1e3 / F_grid)  # total duration in ns
    det = f_avg - F_grid
    gen = np.hypot(f_R, det)
    p_up = (f_R / gen) ** 2 * np.sin(np.pi * 1e-3 * gen * t_ns) ** 2

    im = b.pcolormesh(n_rt, f_rt, p_up, cmap="viridis", shading="auto", vmin=0, vmax=1)
    n_pi = (1e3 / (2 * f_R)) / (1e3 / f_avg)  # ~8.57 round trips
    b.scatter(n_pi, f_avg, s=46, facecolor="white", edgecolor=INK, lw=0.9, zorder=5)
    b.annotate(rf"$\pi$ flip ($N\simeq {n_pi:.1f}$)", (n_pi, f_avg), xytext=(n_pi + 3.2, 129.5),
               color="white", weight="bold", fontsize=8.4,
               arrowprops=dict(arrowstyle="->", color="white", lw=1.1))
    b.axhline(f_avg, color="white", ls=":", lw=0.9, alpha=0.75)
    b.set(title=r"(b) Conveyor EDSR Rabi chevron ($\bar{f}_L=120\,\mathrm{MHz}$)",
          xlabel="Number of round trips $N_{\\mathrm{rt}}$",
          ylabel=r"Reciprocating frequency $f_{\mathrm{rt}}$ (MHz)")
    fig.colorbar(im, ax=b, label=r"$P_\uparrow$", fraction=0.075)

    save(fig, "conveyor-edsr-chevron")


def diabatic_gate_profile():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.1, 1.05]},
    )

    # (a) Synthetic QuTech-like field profile: frequency dip (~35 MHz near 40 nm) + strong tilt theta(x)
    x = np.linspace(0, 100, 300)
    # Construct B_z(x) and B_x(x) in MHz units (g*muB/h * B)
    # Near x=0: f_z = 42 MHz, f_x = 12 MHz -> f_L = 43.7 MHz, tilt ~ 16 deg
    # Near x=40 nm: f_z = 24.75 MHz, f_x = 24.75 MHz -> f_L = 35.0 MHz, tilt = 45 deg!
    # Beyond 40 nm: f_z rises linearly toward 68 MHz
    fx = 12.0 + 12.75 * np.exp(-((x - 40.0) / 24.0) ** 2)
    fz = 24.75 + 0.0135 * (x - 40.0) ** 2 * np.where(x < 40, 0.85, 1.15)
    fL = np.hypot(fx, fz)
    theta_deg = np.degrees(np.arctan2(fx, fz))

    l1, = a.plot(x, fL, color=TEAL, lw=2.3, label=r"$f_L(x)$ (MHz)")
    a.axvline(40.0, color=GRAY, ls=":", lw=1.1)
    a.scatter(40.0, fL[np.argmin(np.abs(x - 40.0))], color=TEAL, s=38, zorder=5)
    a.set_ylabel(r"Larmor frequency $f_L(x)$ (MHz)", color=TEAL)
    a.tick_params(axis="y", colors=TEAL)
    a.set(title=r"(a) Field-minimum & large-tilt zone (illustrative)",
          xlim=(0, 100), ylim=(22, 84), xlabel="Shuttle position $x$ (nm)")
    grid(a, "y")

    a2 = a.twinx()
    a2.spines["top"].set_visible(False)
    a2.spines["right"].set_color(ORANGE)
    a2.tick_params(axis="y", colors=ORANGE)
    l2, = a2.plot(x, theta_deg, color=ORANGE, lw=2.2, ls="--", label=r"Axis tilt $\theta(x)$ (deg)")
    a2.scatter(40.0, 45.0, color=ORANGE, s=38, marker="s", zorder=5)
    a2.annotate(r"$x\approx 40\,\mathrm{nm}$:" + "\n" + r"$f_L=35\,\mathrm{MHz},\;\theta=45^\circ$",
                (40.0, 45.0), xytext=(54, 48), fontsize=8.1, color=INK, weight="bold",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#c5d3d9", alpha=0.92),
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0))
    a2.set_ylabel(r"Field tilt angle $\theta(x)$ (deg)", color=ORANGE)
    a2.set_ylim(0, 62)

    a.legend(handles=[l1, l2], loc="upper left", fontsize=8.1,
             frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Fixed-endpoint dwell oscillations P_up(t_w) = sin^2(theta) * sin^2(pi*f_L*t_w) at f_L = 35 MHz
    tw = np.linspace(0, 45, 450)
    fL0 = 35.0  # MHz -> t_pi = 14.29 ns
    t_pi = 1e3 / (2 * fL0)
    for deg, col, ls in [(60, VIOLET, "-."), (45, TEAL, "-"), (30, ORANGE, "--")]:
        th = np.radians(deg)
        p = (np.sin(th) ** 2) * (np.sin(np.pi * fL0 * 1e-3 * tw) ** 2)
        b.plot(tw, p, color=col, ls=ls, lw=2.2, label=rf"$\theta={deg}^\circ$ (max $\sin^2\theta={np.sin(th)**2:.2f}$)")
    b.axvline(t_pi, color=GRAY, ls=":", lw=1.2)
    b.scatter(t_pi, 0.50, color=TEAL, s=44, zorder=6)
    b.annotate(rf"$t_\pi = {t_pi:.1f}\,\mathrm{{ns}}$" + "\n" + r"($R_{45}(\pi)$)",
               (t_pi, 0.50), xytext=(24.5, 0.62), fontsize=8.2, color=TEAL, weight="bold",
               arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.0))

    b.set(title=r"(b) Dwell-time oscillations ($f_L = 35\,\mathrm{MHz}$)",
          xlim=(0, 45), ylim=(-0.03, 1.06),
          xlabel="Dwell time at endpoint $t_w$ (ns)",
          ylabel=r"Flip probability $P_\uparrow(t_w)$")
    grid(b)
    b.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "diabatic-gate-profile")


def diabatic_hadamard_bloch():
    fig = plt.figure(figsize=(11.3, 3.6), layout="constrained")
    a = fig.add_subplot(121, projection="3d")
    b = fig.add_subplot(122)

    # (a) 3D Bloch sphere: single dwell R_45(pi) (|dn> -> -x) + two-round-trip R_45(pi) R_z(pi) R_45(pi) (|dn> -> |up>)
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

    # 45-deg tilted axis n_45 = (1/sqrt2, 0, 1/sqrt2)
    n45 = np.array([1.0 / np.sqrt(2), 0.0, 1.0 / np.sqrt(2)])
    a.plot([-1.05 * n45[0], 1.12 * n45[0]], [0, 0], [-1.05 * n45[2], 1.12 * n45[2]],
           color=GRAY, ls="--", lw=1.4)
    a.text(0.84, 0.0, 0.90, r"$\hat{\mathbf{n}}_{45}$", color=GRAY, weight="bold", fontsize=9.2)

    def trace_rot(psi_start, axis, total_ang, npts=90):
        angs = np.linspace(0, total_ang, npts)
        xs, ys, zs = [], [], []
        for ang in angs:
            psi = Rn(*axis, ang) @ psi_start
            xs.append(np.real(psi.conj() @ SX @ psi))
            ys.append(np.real(psi.conj() @ SY @ psi))
            zs.append(np.real(psi.conj() @ SZ @ psi))
        return np.array(xs), np.array(ys), np.array(zs), Rn(*axis, total_ang) @ psi_start

    # Step 1: R_45(pi) on |dn> -> (-1, 0, 0)
    x1, y1, z1, psi1 = trace_rot(KET_DN, n45, np.pi)
    a.plot(x1, y1, z1, color=TEAL, lw=2.4)
    # Step 2: R_z(pi) at home dot -> (+1, 0, 0)
    x2, y2, z2, psi2 = trace_rot(psi1, (0, 0, 1), np.pi)
    a.plot(x2, y2, z2, color=VIOLET, lw=2.0, ls=":")
    # Step 3: Second R_45(pi) -> (0, 0, +1) = |up>!
    x3, y3, z3, psi3 = trace_rot(psi2, n45, np.pi)
    a.plot(x3, y3, z3, color=ORANGE, lw=2.4)

    a.scatter([0, -1, 1, 0], [0, 0, 0, 0], [-1, 0, 0, 1],
              c=[INK, TEAL, VIOLET, ORANGE], s=42, depthshade=False, zorder=7)
    a.text(0, 0, -1.25, r"$|\downarrow\rangle$", color=INK, ha="center", fontsize=9.2)
    a.text(0, 0, 1.18, r"$|\uparrow\rangle$ (2 trips)", color=ORANGE, ha="center", fontsize=8.6, weight="bold")
    a.text(-1.12, -0.05, 0.14, r"1 trip ($-x$)", color=TEAL, ha="center", fontsize=8.3, weight="bold")
    a.text(1.12, 0.05, -0.18, r"after $R_z(\pi)$", color=VIOLET, ha="center", fontsize=8.0)

    a.set(xlim=(-1.12, 1.12), ylim=(-1.12, 1.12), zlim=(-1.18, 1.18), box_aspect=(1, 1, 1))
    a.view_init(elev=18, azim=-68)
    a.set_axis_off()
    a.set_title(r"(a) Single-dwell $R_{45}(\pi)$ vs. two-trip $X$ flip")

    # (b) Side-by-side pulse-sequence readout: Conveyor EDSR vs. Diabatic conveyor gate
    b.set(title="(b) Comparing shuttle pulse sequences $X(t)$", xlim=(0, 10.5), ylim=(-0.2, 3.35),
          xticks=[], yticks=[])
    for sp in ("left", "bottom"):
        b.spines[sp].set_visible(False)

    # Top: Conveyor EDSR (multi-cycle sinusoidal oscillation)
    t_top = np.linspace(0.6, 8.2, 400)
    x_edsr = 2.48 + 0.36 * np.sin(2 * np.pi * (t_top - 0.6) / 1.12) * (
        0.5 * (1 + np.tanh((t_top - 1.1) / 0.18)) * 0.5 * (1 - np.tanh((t_top - 7.7) / 0.18))
    )
    b.plot(t_top, x_edsr, color=TEAL, lw=2.1)
    b.text(0.55, 3.06, "Conveyor EDSR (resonant)", color=TEAL, weight="bold", fontsize=9.2)
    b.text(10.1, 2.50, r"$T_{\mathrm{rt}}=1/\bar{f}_L$" + "\n" + r"($N_{\mathrm{rt}}$ cycles)",
           ha="right", va="center", fontsize=8.0, color=TEAL,
           bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#c5d3d9", alpha=0.9))

    b.axhline(1.78, color="#d5e0e5", ls="--", lw=1.0)

    # Bottom: Diabatic conveyor gate (fast shuttle -> dwell t_w at tilted zone -> fast return -> home dwell -> 2nd trip)
    t_d = np.array([0.6, 1.4, 1.8, 3.6, 4.0, 5.8, 6.2, 8.0, 8.4, 9.8])
    x_d = np.array([0.4, 0.4, 1.25, 1.25, 0.4, 0.4, 1.25, 1.25, 0.4, 0.4])
    b.plot(t_d, x_d, color=ORANGE, lw=2.2)
    b.axvspan(1.8, 3.6, ymin=0.15, ymax=0.45, color="#faecdf", alpha=0.7)
    b.axvspan(6.2, 8.0, ymin=0.15, ymax=0.45, color="#faecdf", alpha=0.7)
    b.text(0.55, 1.52, "Diabatic conveyor gate (two-trip example)", color=ORANGE, weight="bold", fontsize=9.2)
    b.text(2.70, 1.32, r"Dwell $t_w$ ($\hat{\mathbf{n}}_{45}$)", ha="center", va="bottom",
           fontsize=7.9, color=ORANGE, weight="bold")
    b.text(4.90, 0.25, r"Home $R_z(\pi)$", ha="center", va="top", fontsize=7.9, color=VIOLET, weight="bold")
    b.text(7.10, 1.32, r"2nd dwell $t_w$", ha="center", va="bottom", fontsize=7.9, color=ORANGE, weight="bold")
    b.text(5.2, -0.05, "Time $t$ (schematic)", ha="center", va="top", fontsize=9.2, color=INK)

    save(fig, "diabatic-hadamard-bloch")


def transport_two_qubit():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.05, 1.1]},
    )

    # (a) Moving Q2 approaching stationary Q5: J(X) turns on + 3 operating regimes
    dist = np.linspace(0, 80, 300)  # distance from Q5 (nm)
    J_prof = 18.0 * np.exp(-dist / 12.0)  # MHz, exponential turn-on near Q5
    a.plot(dist, J_prof, color=TEAL, lw=2.3, label=r"Exchange $J(d)/h$ (MHz)")
    a.fill_between(dist, 0, J_prof, color="#dcefeb", alpha=0.5)
    a.axhline(10.0, color=GRAY, ls=":", lw=1.1)
    a.text(78, 10.5, r"$\Delta E_Z/h \approx 10\,\mathrm{MHz}$ (schematic)", ha="right",
           color=GRAY, fontsize=8.0)

    # Mark three regimes
    regimes = [
        (4.0, 13.0, "SWAP\n($J\\gg|\\Delta E_Z|$)", ORANGE, (21, 15.8)),
        (18.0, 4.0, "CPhase (slow)\nor CR (fast + tilt)", VIOLET, (46, 7.3)),
        (65.0, 0.2, "Decoupled\n($J\\approx 0$)", INK, (63, 3.8)),
    ]
    for xd, yd, lbl, col, (tx, ty) in regimes:
        a.scatter(xd, yd, color=col, s=44, zorder=6)
        a.annotate(lbl, (xd, yd), xytext=(tx, ty), ha="center", va="center",
                   fontsize=8.0, color=col, weight="bold",
                   bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=col, alpha=0.9),
                   arrowprops=dict(arrowstyle="->", color=col, lw=1.0))

    a.set(title=r"(a) Moving Q2 toward Q5 turns on $J(d)$",
          xlim=(-2, 82), ylim=(-0.6, 20.5),
          xlabel="Q2–Q5 separation $d$ (nm)", ylabel=r"Exchange $J/h$ (MHz)")
    grid(a, "y")

    # (b) Controlled Rotation (CR) synchronization at fixed dwell t_w = 50 ns
    # Under H_eff = (E_Z2/2)sz2 + (J/4)sz5*sz2 (J>0): Q5=|dn> (sz5=-1) has LOWER frequency f_dn=60 MHz (3.0 turns -> returns),
    # Q5=|up> (sz5=+1) has HIGHER frequency f_up=70 MHz (3.5 turns -> pi rotation)!
    tw = np.linspace(0, 62, 600)
    p_dn = np.sin(np.pi * 0.060 * tw) ** 2  # 60 MHz -> 0 at 50 ns (3.0 full turns)
    p_up = np.sin(np.pi * 0.070 * tw) ** 2  # 70 MHz -> 1 at 50 ns (3.5 turns)

    b.plot(tw, p_dn, color=TEAL, lw=2.0, label=r"Q5 in $|\downarrow\rangle$: $f_\downarrow=60\,\mathrm{MHz}$ (3.0 turns)")
    b.plot(tw, p_up, color=ORANGE, lw=2.0, ls="--", label=r"Q5 in $|\uparrow\rangle$: $f_\uparrow=70\,\mathrm{MHz}$ (3.5 turns)")
    b.axvline(50.0, color=VIOLET, ls=":", lw=1.6)
    b.scatter([50.0, 50.0], [0.0, 1.0], color=[TEAL, ORANGE], s=48, edgecolor="white", lw=0.8, zorder=7)
    b.annotate(r"Fixed $t_w = 50\,\mathrm{ns}$" + "\n(CR gate point)", (50.0, 0.50), xytext=(26.0, 0.50),
               ha="center", va="center", fontsize=8.3, color=VIOLET, weight="bold",
               bbox=dict(boxstyle="round,pad=0.22", facecolor="#f4f0f8", edgecolor=VIOLET, alpha=0.95),
               arrowprops=dict(arrowstyle="->", color=VIOLET, lw=1.1))

    b.set(title=r"(b) Controlled rotation at a single fixed $t_w$ ($J/h=10\,\mathrm{MHz}$)",
          xlim=(0, 62), ylim=(-0.06, 1.28),
          xlabel="Fixed dwell time $t_w$ (ns)",
          ylabel=r"Precession factor $\sin^2(\pi f\,t_w)$")
    grid(b, "y")
    b.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "transport-two-qubit")


def gate_metrics_tradeoff():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.4), layout="constrained",
        gridspec_kw={"width_ratios": [1.0, 1.15]},
    )

    # (a) Same B1 = 0.50 mT (f_R = 7.0 MHz): Stationary EDSR vs Conveyor EDSR synthetic spin-valley coupling |M_syn|
    # |M_syn| = (g*muB/2) * b_perp * |<g|xi|e>|, with |<g|xi|e>| = 1.0 nm -> 57.88 neV per (mT/nm)
    b_perps = np.geomspace(0.015, 0.70, 200)
    M_syn = 57.88 * b_perps * 1.0  # neV
    a.loglog(b_perps, M_syn, color=TEAL, lw=2.3, label=r"$|M_{\mathrm{syn}}|$ ($|\langle g|\xi|e\rangle|=1\,\mathrm{nm}$)")

    # Highlight Conveyor (0.025 mT/nm, A_x=20 nm) vs Stationary (0.50 mT/nm, A_x=1 nm)
    pts = [
        (0.025, 57.88 * 0.025, "Conveyor EDSR\n($A_x=20\\,\\mathrm{nm}$)\n$1.45\\,\\mathrm{neV}$", GREEN, (0.065, 2.2)),
        (0.50, 57.88 * 0.50, "Stationary EDSR\n($A_x=1\\,\\mathrm{nm}$)\n$28.9\\,\\mathrm{neV}$", ORANGE, (0.14, 24.0)),
    ]
    for bx, my, lbl, col, (tx, ty) in pts:
        a.scatter(bx, my, color=col, s=50, zorder=6)
        a.annotate(lbl, (bx, my), xytext=(tx, ty), ha="center", va="center",
                   fontsize=7.9, color=col, weight="bold",
                   bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=col, alpha=0.92),
                   arrowprops=dict(arrowstyle="->", color=col, lw=1.0))

    a.set(title=r"(a) Same $f_R=7.0\,\mathrm{MHz}$, $20\times$ smaller $|M_{\mathrm{syn}}|$",
          xlim=(0.015, 0.75), ylim=(0.6, 65),
          xlabel=r"Transverse field gradient $b_\perp$ (mT/nm)",
          ylabel=r"Synthetic coupling $|M_{\mathrm{syn}}|$ (neV)")
    grid(a)
    a.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Clifford RB curves corresponding to QuTech published values (99.84% and 99.79%)
    m = np.linspace(0, 260, 400)
    p_edsr = 1.0 - 2.0 * (1.0 - 0.9984)  # 0.9968
    p_diab = 1.0 - 2.0 * (1.0 - 0.9979)  # 0.9958
    b.plot(m, 0.50 + 0.45 * (p_edsr ** m), color=TEAL, lw=2.3,
           label=r"Conveyor EDSR: $F_C = 99.84\%$ ($p=0.9968$)")
    b.plot(m, 0.50 + 0.45 * (p_diab ** m), color=ORANGE, lw=2.2, ls="--",
           label=r"Diabatic gate: $F_C = 99.79\%$ ($p=0.9958$)")
    b.axhline(0.50, color=GRAY, ls=":", lw=1.0)
    b.axvline(100, color="#c2ccd3", ls=":", lw=1.0)
    b.scatter([100, 100], [0.50 + 0.45 * p_edsr ** 100, 0.50 + 0.45 * p_diab ** 100],
              color=[TEAL, ORANGE], s=36, zorder=6)
    b.text(105, 0.64, "Single-qubit Clifford RB only:\nnot bare charge-transfer\nor 2-qubit fidelity!",
           fontsize=8.0, color=INK, va="center",
           bbox=dict(boxstyle="round,pad=0.22", facecolor="#f4f7f8", edgecolor="#c5d3d9"))

    b.set(title="(b) Single-qubit Clifford RB curves (illustrative $A=0.45$)",
          xlim=(0, 260), ylim=(0.47, 1.01),
          xlabel="Number of random Clifford gates $m$",
          ylabel="Survival probability $P(m)$")
    grid(b)
    b.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "gate-metrics-tradeoff")


if __name__ == "__main__":
    for fn in (periodic_field_drive, conveyor_edsr_chevron, diabatic_gate_profile,
               diabatic_hadamard_bloch, transport_two_qubit, gate_metrics_tradeoff):
        fn()
    print("Generated all 6 Chapter 5 v2 figures.")
