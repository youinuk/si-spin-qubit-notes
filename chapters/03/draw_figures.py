"""Generate the teaching figures and numerical plots for Chapter 3 (v3)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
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
    "legend.fontsize": 8.8,
    "legend.frameon": False,
    "mathtext.fontset": "stix",
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=240, facecolor="white", pad_inches=0.10)
    plt.close(fig)


def grid(ax, axis="both"):
    ax.grid(axis=axis, color="#d8e3e7", linewidth=0.65)
    ax.set_axisbelow(True)


def ramsey_sequence():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.1, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.35, 1.0]},
    )

    # (a) 5-step Ramsey pulse sequence
    a.set(title="(a) Five-step Ramsey sequence", xlim=(0, 10.6), ylim=(-0.35, 1.48), xticks=[], yticks=[])
    for sp in ("left", "bottom"):
        a.spines[sp].set_visible(False)
    a.axhline(0.22, color=INK, lw=1.3, xmin=0.02, xmax=0.98)

    # Step boxes
    def box(x0, w, h, fc, ec, top_lbl, bot_lbl):
        a.add_patch(FancyBboxPatch((x0, 0.22), w, h, boxstyle="round,pad=0.03",
                                   fc=fc, ec=ec, lw=1.4, zorder=3))
        a.text(x0 + w / 2, 0.22 + h / 2, top_lbl, ha="center", va="center",
               color="white" if fc in (TEAL, ORANGE, VIOLET) else INK, weight="bold", fontsize=9.5, zorder=4)
        a.text(x0 + w / 2, 0.04, bot_lbl, ha="center", va="top", color=INK, fontsize=8.8)

    box(0.25, 1.45, 0.56, "#e6eff2", GRAY, r"Init $|\downarrow\rangle$", "1. Prepare")
    box(2.15, 1.25, 0.80, TEAL, TEAL, r"$R_y(-\pi/2)$", "2. First $\\pi/2$")
    box(6.40, 1.55, 0.80, ORANGE, ORANGE, r"$\pi/2$ at $\alpha$", "4. Analysis")
    box(8.45, 1.85, 0.56, "#e8e3f2", VIOLET, r"$Z$ Readout", "5. Measure $p(\\alpha)$")

    # Free evolution span
    a.axvspan(3.55, 6.25, ymin=0.22 / 1.83, ymax=1.25 / 1.83, color="#f2f6f7", zorder=1)
    a.annotate("", (6.28, 0.72), (3.52, 0.72), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
    a.text(4.90, 0.84, r"Free evolution $\tau$", ha="center", va="bottom", weight="bold", fontsize=9.5)
    a.text(4.90, 0.57, r"$\phi = 2\pi(f_L - f_{\mathrm{LO}})\tau$", ha="center", va="top",
           color=TEAL, fontsize=9.3)
    a.text(4.90, 0.04, "3. Accumulate phase", ha="center", va="top", color=INK, fontsize=8.8)

    # Top timeline annotations
    a.text(2.77, 1.15, r"to $+x$", ha="center", color=TEAL, fontsize=8.8)
    a.text(7.17, 1.15, r"$\alpha \in \{0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}\}$",
           ha="center", color=ORANGE, fontsize=8.8)

    # (b) Bloch equatorial plane with phi = pi/4 and four analysis axes
    b.set(title=r"(b) Equatorial plane ($\phi = \pi/4$ example)", xlim=(-1.42, 1.48), ylim=(-1.38, 1.38),
          xticks=[], yticks=[], aspect="equal")
    for sp in ("left", "bottom"):
        b.spines[sp].set_visible(False)
    th = np.linspace(0, 2 * np.pi, 300)
    b.plot(np.cos(th), np.sin(th), color="#9fb1b9", lw=1.4)
    b.axhline(0, color="#c8d5db", lw=0.9)
    b.axvline(0, color="#c8d5db", lw=0.9)

    # Four analysis axes
    for ang, lbl, ox, oy in [
        (0, r"$\alpha=0$ ($+x$)", 1.07, -0.14),
        (np.pi / 2, r"$\alpha=\pi/2$ ($+y$)", 0.0, 1.13),
        (np.pi, r"$\alpha=\pi$", -1.07, -0.14),
        (3 * np.pi / 2, r"$\alpha=3\pi/2$", 0.0, -1.16),
    ]:
        b.scatter(np.cos(ang), np.sin(ang), color=ORANGE, s=36, zorder=5)
        ha = "left" if ox > 0 else ("right" if ox < 0 else "center")
        va = "bottom" if oy > 0 else ("top" if oy < 0 else "center")
        b.text(ox, oy, lbl, ha=ha, va=va, fontsize=8.4, color=ORANGE)

    # State vector at phi = pi/4
    phi = np.pi / 4
    px, py = np.cos(phi), np.sin(phi)
    b.annotate("", (px, py), (0, 0), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.4))
    b.plot([px, px], [0, py], ":", color=TEAL, lw=1.2)
    b.plot([0, px], [py, py], ":", color=TEAL, lw=1.2)
    b.text(px + 0.07, py + 0.07, r"$|\psi(\tau)\rangle$", color=TEAL, weight="bold", fontsize=9.5)
    # Arc for phi
    arc = np.linspace(0, phi, 40)
    b.plot(0.36 * np.cos(arc), 0.36 * np.sin(arc), color=TEAL, lw=1.3)
    b.text(0.45, 0.16, r"$\phi$", color=TEAL, weight="bold", fontsize=10)
    # Quadrature labels
    b.text(px / 2, -0.16, r"$\propto C$", ha="center", color=INK, fontsize=8.5)
    b.text(-0.18, py / 2, r"$\propto S$", ha="right", va="center", color=INK, fontsize=8.5)

    save(fig, "ramsey-sequence")


def ramsey_fringe():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.1, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.45, 1.0]},
    )

    # (a) Ramsey fringe with Delta f = 0.20 MHz, sigma_f = 0.05 MHz -> T2* = 4.50 us
    tau = np.linspace(0, 12.0, 1000)
    df = 0.20  # MHz
    sigma_f = 0.05  # MHz
    t2s = 1.0 / (np.sqrt(2) * np.pi * sigma_f)  # 4.5016 us
    env = np.exp(-(tau / t2s) ** 2)
    p_avg = 0.5 + 0.4 * env * np.cos(2 * np.pi * df * tau)
    p_ideal = 0.5 + 0.4 * np.cos(2 * np.pi * df * tau)

    a.plot(tau, p_ideal, color="#b6c6cd", lw=1.1, ls=":", label=r"No noise ($\sigma_f=0$)")
    a.plot(tau, 0.5 + 0.4 * env, color=ORANGE, lw=1.4, ls="--", label=r"Envelope $e^{-(\tau/T_2^*)^2}$")
    a.plot(tau, 0.5 - 0.4 * env, color=ORANGE, lw=1.4, ls="--")
    a.plot(tau, p_avg, color=TEAL, lw=2.1, label=r"Average $p(\tau)$")

    # Mark T2* and two wrapped phase times (0.625 us and 5.625 us -> both phi = pi/4 mod 2pi)
    a.axvline(t2s, color=GRAY, ls=":", lw=1.2)
    a.text(t2s + 0.18, 0.93, rf"$T_2^* \simeq {t2s:.2f}\,\mu\mathrm{{s}}$", color=GRAY, fontsize=8.8)
    for t_mk, lbl, tx, ty in [(0.625, r"$\tau_1$ ($\pi/4$)", 1.55, 0.94), (5.625, r"$\tau_2$ ($2\pi+\pi/4$)", 6.45, 0.72)]:
        y_mk = 0.5 + 0.4 * np.exp(-(t_mk / t2s) ** 2) * np.cos(2 * np.pi * df * t_mk)
        a.scatter(t_mk, y_mk, color=VIOLET, s=34, zorder=6)
        a.annotate(lbl, (t_mk, y_mk), xytext=(tx, ty),
                   fontsize=8.2, color=VIOLET, weight="bold",
                   arrowprops=dict(arrowstyle="->", color=VIOLET, lw=0.9))

    a.set(title=r"(a) Ramsey fringe ($\Delta f=0.20\,\mathrm{MHz}$, $\sigma_f=0.05\,\mathrm{MHz}$)",
          xlim=(0, 12), ylim=(0.02, 1.08),
          xlabel=r"Free evolution time $\tau$ ($\mathrm{\mu s}$)",
          ylabel=r"Probability $p(\tau)$")
    grid(a)
    a.legend(loc="lower right", ncol=1, frameon=True, facecolor="white", framealpha=0.9, edgecolor="none")

    # (b) Shot-to-shot phase spread on equatorial circle: tau=0.5 us vs tau=10 us
    b.set(title=r"(b) Shot-to-shot phase spread ($\Delta f=0$)", xlim=(-1.35, 1.35), ylim=(-1.25, 1.56),
          xticks=[], yticks=[], aspect="equal")
    for sp in ("left", "bottom"):
        b.spines[sp].set_visible(False)
    th = np.linspace(0, 2 * np.pi, 300)
    b.plot(np.cos(th), np.sin(th), color="#b7c6cd", lw=1.2)
    b.axhline(0, color="#dde6ea", lw=0.8)
    b.axvline(0, color="#dde6ea", lw=0.8)

    rng = np.random.default_rng(7)
    df_samples = rng.normal(0.0, sigma_f, size=40)
    # Short tau = 0.5 us (radius 1.0, teal)
    ph_s = 2 * np.pi * df_samples * 0.5
    b.scatter(np.cos(ph_s), np.sin(ph_s), color=TEAL, s=26, alpha=0.82, zorder=5,
              label=r"$\tau=0.5\,\mu\mathrm{s}$ ($\sigma_\phi=9^\circ$)")
    # Long tau = 10 us (radius 0.78 inner ring, orange)
    ph_l = 2 * np.pi * df_samples * 10.0
    b.plot(0.76 * np.cos(th), 0.76 * np.sin(th), color="#e2dad4", lw=0.9, ls="--")
    b.scatter(0.76 * np.cos(ph_l), 0.76 * np.sin(ph_l), color=ORANGE, s=22, alpha=0.78, zorder=4,
              label=r"$\tau=10\,\mu\mathrm{s}$ ($\sigma_\phi=180^\circ$)")

    # Mean Bloch vectors
    mx_s, my_s = np.mean(np.cos(ph_s)), np.mean(np.sin(ph_s))
    b.annotate("", (mx_s, my_s), (0, 0), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.3), zorder=6)
    b.text(0.42, -0.25, r"$|\langle\mathbf{r}\rangle|\approx 0.99$", ha="center", color=TEAL, fontsize=8.2, weight="bold")
    b.scatter(0, 0, color=ORANGE, s=42, marker="x", lw=2.0, zorder=7)
    b.text(-0.08, -0.22, r"$\langle\mathbf{r}\rangle\approx 0$", ha="right", color=ORANGE, fontsize=8.4, weight="bold")
    b.legend(loc="upper center", ncol=1, fontsize=8.3, frameon=True, facecolor="white",
             framealpha=0.9, edgecolor="none")

    save(fig, "ramsey-fringe")


def hahn_echo():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.1, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.18, 1.0]},
    )

    # (a) Accumulated phase error in Hahn echo: quasi-static vs fast switching noise
    t1 = np.linspace(0, 5.0, 200)
    t2 = np.linspace(5.0, 10.0, 200)
    # Quasi-static df = +0.05 MHz -> 0 to +pi/2, flipped to -pi/2, then back to 0
    ph_qs_1 = 2 * np.pi * 0.05 * t1 / np.pi  # in units of pi
    ph_qs_2 = -0.5 + 2 * np.pi * 0.05 * (t2 - 5.0) / np.pi
    # Fast noise: df1 = +0.05, df2 = -0.05 -> 0 to +pi/2, flipped to -pi/2, then down to -pi
    ph_fast_2 = -0.5 - 2 * np.pi * 0.05 * (t2 - 5.0) / np.pi

    a.axhline(0, color=GRAY, ls=":", lw=1.0)
    a.axvline(5.0, color=VIOLET, ls="--", lw=1.5)
    a.plot(t1, ph_qs_1, color=TEAL, lw=2.3, label=r"Quasi-static ($\delta f_1=\delta f_2=+0.05\,\mathrm{MHz}$)")
    a.plot(t2, ph_qs_2, color=TEAL, lw=2.3)
    a.plot([5.0, 5.0], [0.5, -0.5], color=VIOLET, lw=1.4, ls=":")
    a.plot(t2, ph_fast_2, color=ORANGE, lw=2.2, ls="--",
           label=r"Fast flip ($\delta f_2=-\delta f_1$)")

    a.scatter([10.0, 10.0], [0.0, -1.0], color=[TEAL, ORANGE], s=42, zorder=6)
    a.text(5.15, 0.62, r"$R_x(\pi)$ pulse" + "\n" + r"($\phi \to -\phi$)", color=VIOLET,
           fontsize=8.6, weight="bold", va="top")
    a.text(9.75, 0.11, "Refocused (0)", ha="right", color=TEAL, fontsize=8.4, weight="bold")
    a.text(9.75, -0.73, r"Doubled ($-\pi$)", ha="right", color=ORANGE, fontsize=8.4, weight="bold")
    a.set(title=r"(a) Phase refocusing in Hahn echo ($\tau=10\,\mu\mathrm{s}$)",
          xlim=(0, 10.4), ylim=(-1.18, 0.85),
          xticks=[0, 2.5, 5, 7.5, 10],
          yticks=[-1.0, -0.5, 0.0, 0.5],
          yticklabels=[r"$-\pi$", r"$-\pi/2$", r"$0$", r"$+\pi/2$"],
          xlabel=r"Elapsed time $t$ ($\mathrm{\mu s}$)",
          ylabel="Phase error $\\delta\\phi(t)$")
    grid(a)
    a.legend(loc="lower left", fontsize=8.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Coherence envelope comparison: T2* vs Hahn echo vs T1 (log time scale)
    t_log = np.geomspace(0.1, 3000, 400)
    c_t2s = np.exp(-(t_log / 4.5) ** 2)
    c_echo = np.exp(-(t_log / 80.0) ** 1.5)
    c_t1 = np.exp(-t_log / 1000.0)

    b.plot(t_log, c_t2s, color=ORANGE, lw=2.2, label=r"Ramsey $T_2^* = 4.5\,\mu\mathrm{s}$")
    b.plot(t_log, c_echo, color=TEAL, lw=2.2, ls="-.", label=r"Hahn echo $T_2^{\mathrm{Hahn}} = 80\,\mu\mathrm{s}$")
    b.plot(t_log, c_t1, color=VIOLET, lw=2.1, ls="--", label=r"Energy $T_1 = 1.0\,\mathrm{ms}$")
    b.axhline(np.exp(-1), color=GRAY, ls=":", lw=1.0)
    b.text(0.13, np.exp(-1) + 0.03, r"$1/e$", color=GRAY, fontsize=8.6)
    b.set(title="(b) Illustrative timescale hierarchy", xscale="log",
          xlim=(0.1, 3000), ylim=(-0.03, 1.12),
          xlabel=r"Evolution / wait time ($\mathrm{\mu s}$)",
          ylabel="Normalized contrast or $P_{\\mathrm{exc}}$")
    grid(b, "y")
    b.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="white", framealpha=0.9, edgecolor="none")

    save(fig, "hahn-echo")


def rb_decay():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.1, 3.4), layout="constrained",
        gridspec_kw={"width_ratios": [1.3, 1.0]},
    )

    # (a) RB survival curves P(m) = A p^m + B
    m = np.linspace(0, 260, 400)
    m_pts = np.array([1, 10, 25, 50, 100, 150, 200, 250])
    p1 = 0.9968  # r_C = 0.16%, F_C = 99.84%
    p2 = 0.9900  # r_C = 0.50%, F_C = 99.50%

    y_hi = 0.5 + 0.45 * (p1 ** m)
    y_lo_spam = 0.5 + 0.30 * (p1 ** m)
    y_err = 0.5 + 0.45 * (p2 ** m)

    a.plot(m, y_hi, color=TEAL, lw=2.2, label=r"$p=0.9968$ ($r_C=0.16\%$, $A=0.45$)")
    a.scatter(m_pts, 0.5 + 0.45 * (p1 ** m_pts), color=TEAL, s=26, zorder=5)
    a.plot(m, y_lo_spam, color=TEAL, lw=2.0, ls="--", label=r"Same $p=0.9968$, lower SPAM ($A=0.30$)")
    a.scatter(m_pts, 0.5 + 0.30 * (p1 ** m_pts), color=TEAL, s=24, facecolors="white", lw=1.3, zorder=5)
    a.plot(m, y_err, color=ORANGE, lw=2.2, ls="-.", label=r"$p=0.9900$ ($r_C=0.50\%$, $A=0.45$)")
    a.scatter(m_pts, 0.5 + 0.45 * (p2 ** m_pts), color=ORANGE, s=26, marker="s", zorder=5)
    a.axhline(0.5, color=GRAY, ls=":", lw=1.1)
    a.text(255, 0.515, r"$B = 0.5$", ha="right", color=GRAY, fontsize=8.6)

    a.set(title="(a) Randomized benchmarking decay $P(m)=A p^m + B$",
          xlim=(-5, 265), ylim=(0.45, 1.03),
          xlabel="Number of random Clifford gates $m$",
          ylabel="Survival probability $P(m)$")
    grid(a)
    a.legend(loc="upper right", fontsize=8.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Log-linear plot proving SPAM shifts intercept (log A) while slope (log p) is unchanged!
    a_hi_log = np.log(0.45 * (p1 ** m))
    a_lo_log = np.log(0.30 * (p1 ** m))
    a_er_log = np.log(0.45 * (p2 ** m))

    b.plot(m, a_hi_log, color=TEAL, lw=2.2, label=r"$p=0.9968$, $A=0.45$")
    b.plot(m, a_lo_log, color=TEAL, lw=2.0, ls="--", label=r"$p=0.9968$, $A=0.30$")
    b.plot(m, a_er_log, color=ORANGE, lw=2.2, ls="-.", label=r"$p=0.9900$, $A=0.45$")

    # Annotate vertical SPAM shift vs slope
    b.annotate("", (40, np.log(0.30 * p1 ** 40)), (40, np.log(0.45 * p1 ** 40)),
               arrowprops=dict(arrowstyle="<->", color=INK, lw=1.3))
    b.text(46, np.log(0.365 * p1 ** 40), "SPAM shift\n(same slope)", fontsize=8.3, color=INK, va="center")
    b.text(122, -2.92, "Steeper slope\n(larger gate error)", fontsize=8.3, color=ORANGE, ha="center")

    b.set(title=r"(b) Separating SPAM from gate error",
          xlim=(0, 260), ylim=(-3.55, -0.55),
          xlabel="Clifford sequence length $m$",
          ylabel=r"$\ln[P(m) - B] = \ln A + m\ln p$")
    grid(b)
    b.legend(loc="lower left", fontsize=8.1, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "rb-decay")


def exchange_hubbard():
    fig, (a, b, c) = plt.subplots(
        1, 3, figsize=(11.4, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.18, 1.22, 0.85]},
    )

    tc = 10.0
    eps = np.linspace(-80, 45, 500)
    D = np.hypot(eps, 2 * np.sqrt(2) * tc)
    Es_m = 0.5 * (-eps - D)
    Es_p = 0.5 * (-eps + D)

    # (a) 5-level spectrum around (1,1)-(0,2)
    ez_show = 20.0
    a.axvline(0, color=GRAY, ls=":", lw=1.0)
    a.plot(eps, np.full_like(eps, ez_show), color="#937fb2", lw=1.3)
    a.plot(eps, np.zeros_like(eps), color=VIOLET, lw=2.0, label=r"$T_0(1,1)$")
    a.plot(eps, np.full_like(eps, -ez_show), color="#937fb2", lw=1.3, label=r"$T_\pm(1,1)$")
    a.plot(eps, -eps, color=TEAL, lw=0.9, ls=":", alpha=0.65)
    a.plot(eps, Es_m, color=TEAL, lw=2.3, label=r"$S_-$")
    a.plot(eps, Es_p, color=TEAL, lw=1.3, ls="-.", alpha=0.75, label=r"$S_+$")

    # Mark Delta E_S = 2*sqrt(2)*tc and J(0) = sqrt(2)*tc at eps2 = 0
    g0 = np.sqrt(2) * tc
    a.annotate("", (0, g0), (0, -g0), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2))
    a.annotate(r"$\Delta E_S = 2\sqrt{2}|t_c|$", xy=(0.5, 9), xytext=(22, 42),
               ha="center", fontsize=8.0, color=INK,
               arrowprops=dict(arrowstyle="->", color=INK, lw=0.9))
    a.annotate("", (-50, 0), (-50, 0.5 * (50 - np.hypot(-50, 2 * g0))),
               arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.4))
    a.annotate(r"$J(-50)=3.72$", xy=(-50, -2), xytext=(-52, -40),
               ha="center", fontsize=8.0, color=ORANGE, weight="bold",
               arrowprops=dict(arrowstyle="->", color=ORANGE, lw=0.9))
    a.text(-77, ez_show + 4, r"$T_+$", fontsize=7.8, color="#6d568f")
    a.text(-77, 4, r"$T_0$", fontsize=7.8, color=VIOLET, weight="bold")
    a.text(-77, -ez_show - 11, r"$T_-$", fontsize=7.8, color="#6d568f")

    a.set(title=r"(a) Five-level spectrum ($t_c=10\,\mu\mathrm{eV}$)",
          xlim=(-80, 45), ylim=(-68, 86),
          xlabel=r"Detuning $\varepsilon_2$ ($\mathrm{\mu eV}$)",
          ylabel=r"Energy rel. to $T_0(1,1)$ ($\mathrm{\mu eV}$)")
    a.legend(ncol=2, loc="upper right", fontsize=7.6, columnspacing=0.6, handlelength=1.4,
             frameon=True, facecolor="white", framealpha=0.9, edgecolor="none")

    # (b) Exact J(eps2) vs 2*tc^2/|eps2| and P_(1,1)(eps2) on (1,1) side
    e_neg = np.linspace(-120, -1, 400)
    D_neg = np.hypot(e_neg, 2 * np.sqrt(2) * tc)
    J_ex = 0.5 * (e_neg + D_neg)
    e_app = np.linspace(-120, -16, 250)
    J_app = 2 * tc ** 2 / np.abs(e_app)
    P11 = 0.5 * (1.0 - e_neg / D_neg) * 100.0

    l1, = b.plot(e_neg, J_ex, color=TEAL, lw=2.3, label=r"Exact $J(\varepsilon_2)$")
    l2, = b.plot(e_app, J_app, color=ORANGE, lw=1.7, ls="--", label=r"$2t_c^2/|\varepsilon_2|$")
    b.axhline(0.20, color=GRAY, ls=":", lw=1.1)
    b.text(-4, 0.52, r"$\Delta E_Z=0.20\,\mu\mathrm{eV}$", ha="right", color=GRAY, fontsize=7.8)
    b.scatter(-50, 3.723, color=TEAL, s=36, zorder=6)

    b2 = b.twinx()
    b2.spines["top"].set_visible(False)
    b2.spines["right"].set_color(VIOLET)
    b2.tick_params(axis="y", colors=VIOLET)
    l3, = b2.plot(e_neg, P11, color=VIOLET, lw=1.9, ls="-.", label=r"$P_{(1,1)}$ (%)")
    b2.scatter(-50, 93.52, color=VIOLET, s=34, marker="s", zorder=6)
    b2.set_ylabel(r"$(1,1)$ weight $P_{(1,1)}$ (%)", color=VIOLET)
    b2.set_ylim(45, 106)

    b.axvline(-50, color="#c2ccd3", ls="--", lw=1.0)
    b.text(-52, 11.4, r"$\varepsilon_2=-50$" + "\n" + r"$P_{(1,1)}=93.5\%$" + "\n" + r"$J=3.72\,\mu\mathrm{eV}$",
           ha="right", va="top", fontsize=7.7, color=INK,
           bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#c2ccd3", alpha=0.92))

    b.set(title=r"(b) $J(\varepsilon_2)$ and $(1,1)$ weight", xlim=(-120, 0), ylim=(0, 15.5),
          xlabel=r"Detuning $\varepsilon_2$ ($\mathrm{\mu eV}$)",
          ylabel=r"Exchange $J$ ($\mathrm{\mu eV}$)")
    grid(b, "y")
    b.legend(handles=[l1, l2, l3], loc="center left", bbox_to_anchor=(0.01, 0.52), fontsize=7.6, frameon=True,
             facecolor="white", framealpha=0.92, edgecolor="none")

    # (c) Bloch right-triangle geometry of H_S
    c.set(title=r"(c) $H_S$ Bloch triangle", xlim=(-0.4, 4.3), ylim=(-0.55, 3.45),
          xticks=[], yticks=[], aspect="equal")
    for sp in ("left", "bottom"):
        c.spines[sp].set_visible(False)
    pts = np.array([[0.3, 0.3], [3.5, 0.3], [3.5, 2.35]])
    c.add_patch(Polygon(pts, closed=True, facecolor="#e7f3f2", edgecolor=TEAL, lw=2.0))
    # Right-angle square
    c.plot([3.22, 3.22, 3.5], [0.3, 0.58, 0.58], color=TEAL, lw=1.2)
    # Angle arc at (0.3, 0.3)
    ang_tri = np.arctan2(2.05, 3.2)
    arc = np.linspace(0, ang_tri, 40)
    c.plot(0.3 + 0.72 * np.cos(arc), 0.3 + 0.72 * np.sin(arc), color=ORANGE, lw=1.6)
    c.text(1.22, 0.58, r"$\theta$", color=ORANGE, weight="bold", fontsize=11)

    c.text(1.9, 0.02, r"$2h_z = \varepsilon_2$ (charge)", ha="center", va="top", fontsize=8.4, color=INK)
    c.text(3.62, 1.32, r"$2|h_x|=$" + "\n" + r"$2\sqrt{2}|t_c|$", ha="left", va="center",
           fontsize=8.3, color=ORANGE, weight="bold")
    c.text(1.68, 1.48, r"$\Delta E_S = \sqrt{\varepsilon_2^2+8t_c^2}$",
           ha="center", va="bottom", rotation=32, fontsize=8.4, color=TEAL, weight="bold")
    c.text(2.0, 3.05, r"$\cos\theta=\frac{\varepsilon_2}{\Delta E_S},\;\; P_{(1,1)}=\frac{1-\cos\theta}{2}$",
           ha="center", va="center", fontsize=8.6, color=INK,
           bbox=dict(boxstyle="round,pad=0.22", facecolor="#f4f7f8", edgecolor="#c5d3d9"))

    save(fig, "exchange-hubbard")


def swap_vs_cphase():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.1, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.1, 1.0]},
    )

    # (a) Flip-flop probability P(|dn,up>) starting from |up,dn> for J/h = 10 MHz
    t_ns = np.linspace(0, 100.0, 600)
    Jh = 10.0  # MHz -> t_SWAP = 50 ns
    for ratio, col, ls, lbl in [
        (0.0, TEAL, "-", r"$\Delta E_Z / J = 0$ (SWAP)"),
        (2.0, ORANGE, "--", r"$\Delta E_Z / J = 2$"),
        (5.0, VIOLET, "-.", r"$\Delta E_Z / J = 5$"),
        (10.0, INK, ":", r"$\Delta E_Z / J = 10$ ($P_{\max}<1\%$)"),
    ]:
        eff = Jh * np.hypot(1.0, ratio)
        amp = 1.0 / (1.0 + ratio ** 2)
        prob = amp * np.sin(np.pi * 1e-3 * eff * t_ns) ** 2
        a.plot(t_ns, prob, color=col, ls=ls, lw=2.1, label=lbl)

    a.axvline(50.0, color=GRAY, ls=":", lw=1.1)
    a.scatter([25.0, 50.0], [0.5, 1.0], color=TEAL, s=34, zorder=6)
    a.text(26.5, 0.54, r"$\sqrt{\mathrm{SWAP}}$" + "\n(25 ns)", fontsize=8.0, color=TEAL)
    a.text(52.0, 0.94, "SWAP (50 ns)", fontsize=8.2, color=TEAL, weight="bold")

    a.set(title=r"(a) Flip-flop suppression ($J/h = 10\,\mathrm{MHz}$)",
          xlim=(0, 100), ylim=(-0.03, 1.18),
          xlabel="Interaction time $t$ (ns)",
          ylabel=r"Swap probability $P(|\downarrow\uparrow\rangle)$")
    grid(a)
    a.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    # (b) Conditional phase accumulation in CPhase regime (|Delta E_Z| >> J, J/h = 10 MHz)
    t_c = np.linspace(0, 65.0, 300)
    theta = 2 * np.pi * (Jh * 1e-3) * t_c  # rad (pi at 50 ns)
    # In Ch 1-3 convention (|0>=|dn>, |1>=|up>, U_ZZ = exp(-i theta/4 sz1 sz2)):
    # Q1=|0> (sz1=-1) -> Q2 undergoes R_2z(-theta/2), Ramsey phase shift = -theta/2
    # Q1=|1> (sz1=+1) -> Q2 undergoes R_2z(+theta/2), Ramsey phase shift = +theta/2
    b.plot(t_c, +0.5 * theta / np.pi, color=ORANGE, lw=2.3, ls="--", label=r"Q1 in $|1\rangle$ ($+\theta/2$)")
    b.plot(t_c, -0.5 * theta / np.pi, color=TEAL, lw=2.3, label=r"Q1 in $|0\rangle$ ($-\theta/2$)")
    b.fill_between(t_c, -0.5 * theta / np.pi, +0.5 * theta / np.pi, color="#dcefeb", alpha=0.55)
    b.axvline(50.0, color=VIOLET, ls=":", lw=1.4)
    b.annotate("", (50.0, 0.5), (50.0, -0.5), arrowprops=dict(arrowstyle="<->", color=VIOLET, lw=1.6))
    b.text(51.5, 0.0, r"$\phi_{\mathrm{ent}}=\pi$" + "\n" + r"(CZ at $50\,\mathrm{ns}$)",
           color=VIOLET, fontsize=8.4, weight="bold", va="center")

    b.set(title=r"(b) Conditional phase ($|\Delta E_Z| \gg J$)",
          xlim=(0, 65), ylim=(-0.78, 0.82),
          yticks=[-0.5, 0.0, 0.5],
          yticklabels=[r"$-\pi/2$", r"$0$", r"$+\pi/2$"],
          xlabel="Interaction time $t$ (ns)",
          ylabel=r"Q2 phase shift $\Delta\phi_2$")
    grid(b)
    b.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "swap-vs-cphase")


def bell_circuit_pulse():
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(11.2, 3.45), layout="constrained",
        gridspec_kw={"width_ratios": [1.35, 1.0]},
    )

    # (a) Textbook H+CNOT vs Si DQD Exchange CZ pulse realization of |Phi+>
    a.set(title=r"(a) Preparing $|\Phi^+\rangle$: circuit vs. exchange implementation",
          xlim=(0, 10.8), ylim=(-0.2, 3.3), xticks=[], yticks=[])
    for sp in ("left", "bottom"):
        a.spines[sp].set_visible(False)

    # Top: textbook circuit (y = 2.65, 2.05)
    a.text(0.1, 3.05, "Textbook circuit", weight="bold", fontsize=9.2, color=GRAY)
    for y, lbl in [(2.65, r"Q1 $|0\rangle$"), (2.05, r"Q2 $|0\rangle$")]:
        a.plot([1.0, 4.7], [y, y], color=INK, lw=1.3)
        a.text(0.9, y, lbl, ha="right", va="center", fontsize=8.8)
    a.add_patch(FancyBboxPatch((1.55, 2.42), 0.72, 0.46, boxstyle="round,pad=0.03", fc=TEAL, ec=TEAL))
    a.text(1.91, 2.65, "$H$", ha="center", va="center", color="white", weight="bold", fontsize=9.5)
    # CNOT
    a.plot([3.25, 3.25], [2.05, 2.65], color=INK, lw=1.5)
    a.scatter(3.25, 2.65, color=INK, s=42, zorder=5)
    a.scatter(3.25, 2.05, facecolors="white", edgecolors=INK, s=150, lw=1.5, zorder=5)
    a.plot([3.12, 3.38], [2.05, 2.05], color=INK, lw=1.3, zorder=6)
    a.plot([3.25, 3.25], [1.92, 2.18], color=INK, lw=1.3, zorder=6)
    a.text(4.85, 2.35, r"$\left|\Phi^+\right\rangle$", va="center", weight="bold", color=TEAL, fontsize=10.5)

    # Divider
    a.axhline(1.55, color="#d0dce1", ls="--", lw=1.0)

    # Bottom: Si DQD exchange implementation (y = 0.98, 0.25)
    a.text(0.1, 1.38, "Si DQD exchange sequence", weight="bold", fontsize=9.2, color=TEAL)
    for y, lbl in [(0.98, r"Q1 $|\downarrow\rangle$"), (0.25, r"Q2 $|\downarrow\rangle$")]:
        a.plot([1.0, 9.75], [y, y], color=INK, lw=1.3)
        a.text(0.9, y, lbl, ha="right", va="center", fontsize=8.8)

    def gbox(x0, y, w, h, fc, txt, fcol="white", fs=8.0):
        a.add_patch(FancyBboxPatch((x0, y - h / 2), w, h, boxstyle="round,pad=0.03",
                                   fc=fc, ec=fc, zorder=4))
        a.text(x0 + w / 2, y, txt, ha="center", va="center", color=fcol, weight="bold", fontsize=fs, zorder=5)

    gbox(1.25, 0.98, 1.45, 0.44, TEAL, r"$R_y(-\pi/2)$")
    gbox(1.25, 0.25, 1.45, 0.44, TEAL, r"$R_y(+\pi/2)$")
    # Exchange pulse box spanning both qubits
    a.add_patch(FancyBboxPatch((3.10, 0.03), 1.90, 1.18, boxstyle="round,pad=0.03",
                               fc="#faecdf", ec=ORANGE, lw=1.6, zorder=4))
    a.text(4.05, 0.62, r"$U_{ZZ}(\pi)$" + "\n" + r"($J(t)$ pulse)", ha="center", va="center",
           color=ORANGE, weight="bold", fontsize=8.4, zorder=5)
    # Virtual Z
    gbox(5.38, 0.98, 1.62, 0.44, VIOLET, r"v$Z(+\pi/2)$")
    gbox(5.38, 0.25, 1.62, 0.44, VIOLET, r"v$Z(+\pi/2)$")
    # Final Q2 Y pulse
    gbox(7.38, 0.25, 1.50, 0.44, TEAL, r"$R_y(-\pi/2)$")
    a.text(9.88, 0.62, r"$|\Phi^+\rangle$", va="center", weight="bold", color=TEAL, fontsize=10.5)

    # (b) Smooth barrier pulse J(t) and accumulated phase theta(t) -> pi
    t = np.linspace(0, 70, 500)
    # Smooth flat-top tanh envelope centered at 35 ns, area = pi -> int J/h dt = 0.5
    ramp = 0.5 * (1 + np.tanh((t - 10.0) / 2.2)) * 0.5 * (1 - np.tanh((t - 60.0) / 2.2))
    # Normalize peak so integral (J/h) dt = 0.5 (50 ns effective width at 10 MHz)
    area_ns = float(np.sum(0.5 * (ramp[:-1] + ramp[1:]) * np.diff(t)))
    Jh_t = (500.0 / area_ns) * ramp  # MHz * ns = 500 -> 0.5 cycles -> pi rad
    theta_t = 2 * np.pi * np.cumsum(Jh_t * 1e-3) * (t[1] - t[0])

    l1, = b.plot(t, Jh_t, color=ORANGE, lw=2.2, label=r"$J(t)/h$ (MHz)")
    b.fill_between(t, 0, Jh_t, color="#faecdf", alpha=0.65)
    b2 = b.twinx()
    b2.spines["top"].set_visible(False)
    b2.spines["right"].set_color(TEAL)
    b2.tick_params(axis="y", colors=TEAL)
    l2, = b2.plot(t, theta_t / np.pi, color=TEAL, lw=2.2, ls="--", label=r"$\theta(t)/\pi$")
    b2.set_ylabel(r"Accumulated phase $\theta(t)$", color=TEAL)
    b2.set_yticks([0.0, 0.5, 1.0])
    b2.set_yticklabels([r"$0$", r"$\pi/2$", r"$\pi$"])
    b2.set_ylim(-0.05, 1.22)

    b.set(title=r"(b) Shaped $J(t)$ pulse ($\int J\,dt/\hbar = \pi$)",
          xlim=(0, 70), ylim=(-0.5, 13.0),
          xlabel="Pulse time $t$ (ns)", ylabel=r"Exchange $J(t)/h$ (MHz)")
    grid(b, "y")
    b.legend(handles=[l1, l2], loc="upper left", fontsize=8.3, frameon=True,
             facecolor="white", framealpha=0.92, edgecolor="none")

    save(fig, "bell-circuit-pulse")


def bell_verification():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.0, 3.35), layout="constrained")

    # (a) Z x Z statistics: identical for |Phi+> and classical mixture!
    labels_z = [r"$|00\rangle$", r"$|01\rangle$", r"$|10\rangle$", r"$|11\rangle$"]
    x = np.arange(4)
    w = 0.34
    p_bell_z = [0.50, 0.0, 0.0, 0.50]
    p_mix_z = [0.50, 0.0, 0.0, 0.50]

    b1 = a.bar(x - w / 2, p_bell_z, width=w, color=TEAL, label=r"Bell state $|\Phi^+\rangle$")
    b2 = a.bar(x + w / 2, p_mix_z, width=w, color=ORANGE, alpha=0.88, label=r"Classical mix $\rho_{\mathrm{mix}}$")
    a.bar_label(b1, labels=["0.50", "0", "0", "0.50"], padding=2, fontsize=8.3, color=TEAL)
    a.bar_label(b2, labels=["0.50", "0", "0", "0.50"], padding=2, fontsize=8.3, color=ORANGE)
    a.text(1.5, 0.66, r"Identical $\langle Z\otimes Z\rangle = +1$" + "\n(cannot distinguish!)",
           ha="center", va="center", fontsize=8.6, color=INK,
           bbox=dict(boxstyle="round,pad=0.25", facecolor="#f3f6f7", edgecolor="#c7d4da"))
    a.set(title=r"(a) $Z\otimes Z$ basis readout (identical)",
          xlim=(-0.55, 3.55), ylim=(0, 1.12), xticks=x, xticklabels=labels_z,
          ylabel="Probability", yticks=[0, 0.25, 0.5, 0.75, 1.0])
    grid(a, "y")
    a.legend(loc="upper center", ncol=2, fontsize=8.4)

    # (b) X x X basis readout (after R_y(+pi/2) on both qubits): clearly distinguishes!
    labels_x = [r"$|++\rangle$", r"$|+-\rangle$", r"$|-+\rangle$", r"$|--\rangle$", r"$XX=+1$", r"$XX=-1$"]
    # Plot 4 outcomes on left + parity summary on right? Simpler & cleaner: plot XX=+1 and XX=-1 AND 4 outcomes!
    # Actually 4 outcomes (++, +-, -+, --) with shaded XX=+1 / XX=-1 or 2-group parity bars.
    # Let's plot the 4 X-basis outcomes with explicit <XX> annotation box — crystal clear & zero ambiguity!
    labels_x4 = [r"$|++\rangle$", r"$|+-\rangle$", r"$|-+\rangle$", r"$|--\rangle$"]
    p_bell_x = [0.50, 0.0, 0.0, 0.50]   # P(XX=+1) = 1.00, <XX> = +1
    p_mix_x = [0.25, 0.25, 0.25, 0.25]  # P(XX=+1) = 0.50, <XX> = 0

    b3 = b.bar(x - w / 2, p_bell_x, width=w, color=TEAL, label=r"$|\Phi^+\rangle$: $P(XX=+1)=1.00$")
    b4 = b.bar(x + w / 2, p_mix_x, width=w, color=ORANGE, alpha=0.88, label=r"$\rho_{\mathrm{mix}}$: $P(XX=+1)=0.50$")
    b.bar_label(b3, labels=["0.50", "0", "0", "0.50"], padding=2, fontsize=8.3, color=TEAL)
    b.bar_label(b4, labels=["0.25", "0.25", "0.25", "0.25"], padding=2, fontsize=8.3, color=ORANGE)
    b.text(1.5, 0.66, r"$|\Phi^+\rangle:\;\langle X\otimes X\rangle=+1$" + "\n" + r"$\rho_{\mathrm{mix}}:\;\langle X\otimes X\rangle=0$",
           ha="center", va="center", fontsize=8.6, color=INK,
           bbox=dict(boxstyle="round,pad=0.25", facecolor="#e6f3f1", edgecolor=TEAL, alpha=0.85))
    b.set(title=r"(b) $X\otimes X$ basis readout (separates coherence)",
          xlim=(-0.55, 3.55), ylim=(0, 1.12), xticks=x, xticklabels=labels_x4,
          ylabel="Probability", yticks=[0, 0.25, 0.5, 0.75, 1.0])
    grid(b, "y")
    b.legend(loc="upper center", ncol=1, fontsize=8.3)

    save(fig, "bell-verification")


if __name__ == "__main__":
    for fn in (ramsey_sequence, ramsey_fringe, hahn_echo, rb_decay,
               exchange_hubbard, swap_vs_cphase, bell_circuit_pulse, bell_verification):
        fn()
    print("Generated all 8 Chapter 3 v3 figures.")
