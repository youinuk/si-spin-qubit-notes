from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Arc
import numpy as np

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

NAVY, TEAL, GRAY, RUST = "#25364a", "#086d75", "#637388", "#af4a22"
LIGHT_TEAL, LIGHT_RUST, LIGHT_GRAY = "#e2f2f0", "#f7ece4", "#eef2f5"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.2,
    "mathtext.fontset": "stix",
    "text.color": NAVY,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#8c9aa6",
    "axes.labelcolor": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
})

HBAR = 0.6582119569  # ueV * ns

def save(fig, filename):
    fig.savefig(OUT / filename, dpi=240)
    plt.close(fig)

# =========================================================
# Fig 13.1 (UPGRADED): Spin Bloch equator vector sum + C_xy vs relative phase
# =========================================================
def fig_valley_coherence():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.25),
                                   gridspec_kw={"width_ratios": [1.0, 1.2]}, layout="constrained")

    # (a) Spin Bloch equator vector sum in lab frame (Ex 13.2)
    ax1.set(xlim=(-1.22, 1.24), ylim=(-1.16, 1.26), aspect="equal")
    ax1.axis("off")
    ax1.add_patch(plt.Circle((0, 0), 1.0, fill=False, color="#b6c4cc", lw=1.2))
    ax1.axhline(0, xmin=0.07, xmax=0.93, color="#c8d3da", lw=0.8)
    ax1.axvline(0, ymin=0.07, ymax=0.93, color="#c8d3da", lw=0.8)
    ax1.text(1.06, -0.04, r"$+x$", fontsize=9.5, color=GRAY)
    ax1.text(0.05, 1.06, r"$+y$", fontsize=9.5, color=GRAY)

    th_g = 1.0
    th_e = th_g + np.pi / 2.0
    rg = np.array([0.8 * np.cos(th_g), 0.8 * np.sin(th_g)])
    re = np.array([0.2 * np.cos(th_e), 0.2 * np.sin(th_e)])
    rf = rg + re
    th_eff = np.arctan2(rf[1], rf[0])

    ax1.annotate("", rg, (0, 0), arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 2.3})
    ax1.annotate("", rf, rg, arrowprops={"arrowstyle": "->", "color": RUST, "lw": 2.1, "ls": "--"})
    ax1.annotate("", rf, (0, 0), arrowprops={"arrowstyle": "->", "color": NAVY, "lw": 2.5})

    ax1.text(0.54, 0.25, r"$0.8\,e^{i\theta_g}$" + "\n" + r"($|g\rangle$)", fontsize=8.4, color=TEAL, weight="bold", ha="left")
    ax1.text(0.42, 1.05, r"$0.2\,e^{i(\theta_g+\pi/2)}$", fontsize=8.2, color=RUST, weight="bold", ha="left")
    ax1.text(-0.08, 0.72, r"$\mathbf{r}_f$ ($L$)" + "\n" + r"$C_{xy}=0.825$", fontsize=8.4, color=NAVY, weight="bold", ha="right")

    ax1.add_patch(Arc((0, 0), 0.46, 0.46, angle=0, theta1=0, theta2=np.degrees(th_g), color=TEAL, lw=1.1))
    ax1.text(0.28, 0.08, r"$\theta_g$", fontsize=8.4, color=TEAL)
    ax1.add_patch(Arc((0, 0), 0.74, 0.74, angle=0, theta1=0, theta2=np.degrees(th_eff), color=NAVY, lw=1.1, ls=":"))
    ax1.text(-0.56, -0.56, r"$\theta_{\mathrm{eff}} = 1.000 + 0.245$" + "\n" + r"$= 1.245\;\mathrm{rad}$",
             fontsize=8.3, color=NAVY, ha="center",
             bbox=dict(boxstyle="round,pad=0.22", facecolor=LIGHT_GRAY, edgecolor="none"))
    ax1.set_title(r"(a) Spin Bloch equator ($\rho_s = \operatorname{Tr}_v\rho_f$)", loc="left", fontsize=9.8, weight="bold")

    # (b) Same P_e, different C_xy vs relative phase
    phase = np.linspace(0, 2 * np.pi, 401)
    for pe, col, ls in [(0.10, TEAL, "-"), (0.20, NAVY, "--"), (0.40, RUST, "-.")]:
        c_val = np.abs((1.0 - pe) + pe * np.exp(1j * phase))
        ax2.plot(phase, c_val, color=col, ls=ls, lw=2.2,
                 label=rf"$p_e = {pe:.2f}$ (min $|1-2p_e|={abs(1-2*pe):.1f}$)")
    ax2.scatter([0, np.pi / 2, np.pi], [1.0, np.sqrt(0.68), 0.60], color=NAVY, s=30, zorder=5)
    ax2.set(xlabel=r"Relative spin phase $\theta_e - \theta_g$", ylabel=r"Spin coherence $C_{xy} = |L|$",
            xticks=[0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi],
            xticklabels=["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"],
            ylim=(0.05, 1.38))
    ax2.legend(frameon=False, fontsize=8.2, loc="upper center")
    ax2.set_title("(b) Same valley excitation, different coherence", loc="left", fontsize=9.8, weight="bold")
    save(fig, "valley-conditioned-coherence.png")

# =========================================================
# Fig 13.2 (UPGRADED): 6-axis fidelity before/after Z + 5-metric comparison
# =========================================================
def fig_axis_fidelity():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.2),
                                   gridspec_kw={"width_ratios": [1.1, 1.15]}, layout="constrained")

    L_val = np.exp(1j) * (0.8 + 0.2j)
    before = [(1.0 + L_val.real) / 2.0] * 4 + [1.0, 1.0]
    after = [(1.0 + abs(L_val)) / 2.0] * 4 + [1.0, 1.0]
    x = np.arange(6)
    ax1.bar(x - 0.19, before, 0.36, color=GRAY, alpha=0.85, label="Before calibration")
    ax1.bar(x + 0.19, after, 0.36, color=TEAL, alpha=0.92, label="After common Z correction")
    ax1.axhline(np.mean(before), color=GRAY, ls=":", lw=1.1)
    ax1.axhline(np.mean(after), color=TEAL, ls="--", lw=1.1)
    ax1.set(xticks=x, xticklabels=["+x", "−x", "+y", "−y", "+z", "−z"],
            xlabel="Input Bloch axis", ylabel="State fidelity", ylim=(0, 1.15))
    ax1.set_yticks(np.linspace(0.0, 1.0, 6))
    ax1.legend(frameon=False, ncol=2, loc="upper left", fontsize=7.7)
    ax1.set_title("(a) Six-axis fidelity (Ex. 13.2)", loc="left", fontsize=9.8, weight="bold")

    labels_bar = [
        "Input $z$ population\npreserved",
        "Calibrated\n6-axis avg. $F$",
        "Spin coherence\n" + r"($C_{xy} = 2|\langle\sigma_+\rangle|$)",
        "Valley ground\n" + r"($1 - P_e$)",
        "Uncalibrated\n6-axis avg. $F$",
    ]
    vals_bar = 100 * np.array([1.0, np.mean(after), abs(L_val), 0.8, np.mean(before)])
    cols_bar = [GRAY, TEAL, NAVY, RUST, "#c87d55"]
    y_pos = np.arange(len(labels_bar))

    bars = ax2.barh(y_pos, vals_bar, color=cols_bar, height=0.58, alpha=0.9)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels_bar, fontsize=8.6)
    ax2.invert_yaxis()
    ax2.set(xlabel="Metric value (%)", xlim=(0, 116))
    for bar, val in zip(bars, vals_bar):
        ax2.text(val + 1.8, bar.get_y() + bar.get_height() / 2.0, f"{val:.1f}%",
                 va="center", fontsize=8.8, weight="bold", color=NAVY)
    ax2.set_title(r"(b) Five metrics for one channel", loc="left", fontsize=9.8, weight="bold")
    save(fig, "axis-fidelity.png")

# =========================================================
# Fig 13.3 (UPGRADED): PSB blockade vs valley leakage + sensor contrast curve
# =========================================================
def fig_readout_contrast():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.3),
                                   gridspec_kw={"width_ratios": [1.15, 1.0]}, layout="constrained")

    # (a) Normal PSB vs Valley-excited Triplet leakage schematic
    ax1.set(xlim=(0, 10), ylim=(0, 6.4))
    ax1.axis("off")
    ax1.set_title("(a) PSB readout: ground valley vs excited valley", loc="left", fontsize=9.8, weight="bold")

    # Top box: normal |g,g>
    ax1.add_patch(FancyBboxPatch((0.15, 3.35), 9.7, 2.75, boxstyle="round,pad=0.08,rounding_size=0.25",
                                 facecolor="#f7fafb", edgecolor=TEAL, lw=1.4))
    ax1.text(5.0, 5.72, r"Normal: both in $|g\rangle$  (symmetric valley $|g,g\rangle$)",
             ha="center", va="center", fontsize=9.0, weight="bold", color=TEAL)
    ax1.text(0.55, 4.82, r"$S(1,1)$", fontsize=9.1, weight="bold", color=NAVY, va="center")
    ax1.annotate("", (5.1, 4.82), (2.2, 4.82), arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 2.0})
    ax1.text(3.65, 5.15, "tunnels", ha="center", fontsize=7.9, color=TEAL)
    ax1.text(5.35, 4.82, r"$S(0,2)$  (read as $S$)", fontsize=9.0, weight="bold", color=TEAL, va="center")

    ax1.text(0.55, 3.88, r"$T(1,1)$", fontsize=9.1, weight="bold", color=NAVY, va="center")
    ax1.plot([2.5, 4.7], [3.88, 3.88], color=RUST, lw=1.8)
    ax1.text(3.6, 3.88, r"$\times$", ha="center", va="center", fontsize=15, color=RUST, weight="bold")
    ax1.text(3.6, 4.22, "blocked", ha="center", fontsize=7.9, color=RUST, weight="bold")
    ax1.text(5.35, 3.88, r"Stays $(1,1)$  (read as $T$)", fontsize=9.0, color=NAVY, va="center")

    # Bottom box: valley-excited |e>
    ax1.add_patch(FancyBboxPatch((0.15, 0.20), 9.7, 2.75, boxstyle="round,pad=0.08,rounding_size=0.25",
                                 facecolor="#fdf9f6", edgecolor=RUST, lw=1.4))
    ax1.text(5.0, 2.58, r"Valley leakage ($|e\rangle$): antisymmetric $(|g,e\rangle - |e,g\rangle)/\sqrt{2}$",
             ha="center", va="center", fontsize=8.9, weight="bold", color=RUST)
    ax1.text(0.55, 1.68, r"$S(1,1)$", fontsize=9.1, weight="bold", color=NAVY, va="center")
    ax1.annotate("", (5.1, 1.68), (2.2, 1.68), arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 2.0})
    ax1.text(5.35, 1.68, r"$S(0,2)$  (read as $S$)", fontsize=9.0, weight="bold", color=TEAL, va="center")

    ax1.text(0.55, 0.74, r"$T(1,1)$", fontsize=9.1, weight="bold", color=NAVY, va="center")
    ax1.annotate("", (5.1, 0.74), (2.2, 0.74), arrowprops={"arrowstyle": "->", "color": RUST, "lw": 2.0, "ls": "--"})
    ax1.text(3.65, 1.07, "if accessible", ha="center", fontsize=7.9, color=RUST, weight="bold")
    ax1.text(5.35, 0.74, r"$T(0,2)$  (false $S$ readout)", fontsize=8.9, weight="bold", color=RUST, va="center")

    # (b) Ideal P_S vs sensor classification P_read (Ex 13.3: a=0.95, b=0.10)
    phase = np.linspace(0, 2 * np.pi, 350)
    ideal = 0.50 + 0.30 * np.cos(phase)        # range [0.20, 0.80] -> amp 0.60
    recorded = 0.10 + 0.85 * ideal             # range [0.27, 0.78] -> amp 0.51
    ax2.plot(phase, ideal, color=TEAL, lw=2.3, label=r"True $P_S$ (span $0.60$)")
    ax2.plot(phase, recorded, color=RUST, lw=2.2, ls="--", label=r"Sensor $P_{\mathrm{read}}$ ($a\!=\!0.95, b\!=\!0.10$, span $0.51$)")
    ax2.set(xlabel=r"Reference phase $\vartheta$", ylabel="Probability",
            xticks=[0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi],
            xticklabels=["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"],
            ylim=(0.10, 1.02))
    ax2.legend(frameon=False, fontsize=8.0, loc="upper center")
    ax2.set_title("(b) Sensor contrast scales visibility (Ex. 13.3)", loc="left", fontsize=9.8, weight="bold")
    save(fig, "readout-contrast.png")

# =========================================================
# Fig 13.4 (NEW): Quasistatic charge noise (Ex 13.4) + Random valley decay (Ex 13.5)
# =========================================================
def fig_noise_and_decay():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.15), layout="constrained")

    # (a) Quasistatic charge noise Gaussian decay (Ex 13.4: dEz/dX = 0.20 ueV/nm, sigma_X = 0.30 nm)
    T_arr = np.linspace(0, 25, 300)  # ns
    dEz_dX = 0.20  # ueV/nm
    rng = np.random.default_rng(77)

    for sX, col, ls in [(0.10, TEAL, "-"), (0.30, RUST, "--"), (0.50, NAVY, "-.")]:
        dw_std = dEz_dX * sX / HBAR  # rad/ns
        t2s = np.sqrt(2.0) / dw_std
        c_curve = np.exp(-0.5 * (dw_std * T_arr) ** 2)
        ax1.plot(T_arr, c_curve, color=col, ls=ls, lw=2.2,
                 label=rf"$\sigma_X={sX:.2f}$ nm ($T_2^*\approx{t2s:.1f}$ ns)")
        # Monte Carlo verification dots
        dx_mc = rng.normal(0.0, sX, size=15000)
        t_pts = np.array([5.0, 10.0, 18.0])
        c_pts = [abs(np.mean(np.exp(1j * (dEz_dX * dx_mc / HBAR) * tp))) for tp in t_pts]
        ax1.scatter(t_pts, c_pts, color=col, s=24, zorder=5)

    # Mark Ex 13.4 point (T=10 ns, sigma_X=0.30 nm -> C_xy=0.660)
    ax1.annotate("Ex. 13.4\n(10 ns, 0.660)", (10.0, 0.660), xytext=(12.2, 0.77),
                 arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.1},
                 fontsize=8.1, color=RUST, weight="bold")
    ax1.set(xlabel="Shuttle time $T$ (ns)", ylabel=r"Spin coherence $C_{xy}(T)$",
            xlim=(0, 25), ylim=(0.05, 1.06))
    ax1.legend(frameon=False, fontsize=7.4, handlelength=1.5, loc="lower left")
    ax1.set_title(r"(a) Quasistatic charge noise ($\partial_X E_Z = 0.20\,\mu\mathrm{eV/nm}$)", loc="left", fontsize=9.6, weight="bold")

    # (b) Random valley decay T_1v + Delta f_Z (Ex 13.5: Pe=0.30, df=10 MHz)
    Pe_rel = 0.30
    dw = 2.0 * np.pi * 10e-3  # rad/ns
    T1v_grid = np.geomspace(0.5, 400.0, 300)
    c_rel = np.abs((1.0 - Pe_rel) + Pe_rel / (1.0 - 1j * dw * T1v_grid))
    gamma = 1 / T1v_grid
    dwell_ns = 50
    z = gamma - 1j * dw
    chi_at_readout = (gamma - 1j * dw * np.exp(-z * dwell_ns)) / z
    c_at_readout = np.abs((1 - Pe_rel) + Pe_rel * chi_at_readout)
    ax2.semilogx(T1v_grid, c_rel, color=TEAL, lw=2.3, label=r"Long observation ($T\gg T_{1,v}$)")
    ax2.semilogx(T1v_grid, c_at_readout, color=RUST, lw=2.1, ls="--", label=r"Read at $T=50$ ns")
    ax2.axhline(1.0 - Pe_rel, color=GRAY, ls=":", lw=1.3, label=r"Long-observation limit: $0.70$")

    rng2 = np.random.default_rng(123)
    T1v_mc = [1.0, 5.0, 10.0, 50.0, 200.0]
    c_mc = [abs((1.0 - Pe_rel) + Pe_rel * np.mean(np.exp(1j * dw * rng2.exponential(tv, 20000)))) for tv in T1v_mc]
    ax2.scatter(T1v_mc, c_mc, color=RUST, s=28, zorder=5, label="Monte Carlo (20k shots)")
    ax2.set(xlabel=r"Valley relaxation time $T_{1,v}$ (ns)", ylabel=r"Ensemble spin coherence $C_{xy}$",
            xlim=(0.5, 400.0), ylim=(0.32, 1.07))
    ax2.legend(frameon=False, fontsize=7.9, loc="lower left")
    ax2.set_title(r"(b) Random valley decay ($p_{e,0}=30\%, \Delta f_Z=10$ MHz)", loc="left", fontsize=9.6, weight="bold")
    save(fig, "noise-and-valley-decay.png")

# =========================================================
# Fig 13.5 (NEW): 4-tier hierarchy from Direct Observables to Model Inference
# =========================================================
def fig_inference_hierarchy():
    fig, ax = plt.subplots(figsize=(10.8, 3.7), layout="constrained")
    ax.set(xlim=(0, 11.4), ylim=(0, 5.25))
    ax.axis("off")

    tiers = [
        (0.15, LIGHT_TEAL, TEAL, "1. Direct Observables",
         "• Charge-sensor signal\n• Singlet outcomes\n• Spectroscopy traces",
         "Measured directly\non device"),
        (3.00, "#eef6f7", "#1e7885", "2. Fit & Interpolation",
         "• 2D " + r"$E_{\mathrm{VS}}(X,Y)$" + " map\n• Resonance slope " + r"$|\partial_X E_{\mathrm{VS}}|$" + "\n• " + r"$T_1,\,T_2^*$" + " decay times",
         "Extracted via curve\nfit / interpolation"),
        (5.85, LIGHT_RUST, RUST, "3. Model Inference",
         "• Simulated signal\n• Assumed coupling\n  " + r"$\Delta_{\mathrm{sv}}\lesssim 300\;\mathrm{neV}$",
         "Requires assumed\ntheory relation"),
        (8.70, LIGHT_GRAY, NAVY, "4. Missing Information",
         "• Valley phase path\n• Full operator " + r"$H_{\mathrm{sv}}^{\mathrm{proj}}$" + "\n• Cross-device tests",
         "Needs microscopic\nprojection / new data"),
    ]

    bw = 2.48
    for x0, bg, ec, title, body, foot in tiers:
        ax.add_patch(FancyBboxPatch((x0, 0.58), bw, 4.12, boxstyle="round,pad=0.07,rounding_size=0.25",
                                    facecolor=bg, edgecolor=ec, lw=1.5))
        ax.text(x0 + bw / 2.0, 4.34, title, ha="center", va="center", fontsize=9.1, weight="bold", color=ec)
        ax.plot([x0 + 0.16, x0 + bw - 0.16], [3.98, 3.98], color=ec, lw=0.8, alpha=0.5)
        ax.text(x0 + 0.15, 2.72, body, ha="left", va="center", fontsize=8.4, color=NAVY, linespacing=1.55)
        ax.text(x0 + bw / 2.0, 1.05, foot, ha="center", va="center", fontsize=8.0, color=ec, style="italic")

    for x_arr in [2.68, 5.53, 8.38]:
        ax.annotate("", (x_arr + 0.28, 2.65), (x_arr - 0.02, 2.65),
                    arrowprops={"arrowstyle": "->", "color": GRAY, "lw": 1.8})

    ax.text(5.70, 5.00, "From Experiment to Effective Model: Separating Direct Data from Theoretical Assumptions",
            ha="center", va="center", fontsize=10.5, weight="bold", color=NAVY)
    ax.text(5.70, 0.18,
            r"Caution: Measuring Tiers 1–2 ($E_{\mathrm{VS}}$ map + spin coherence) does NOT uniquely fix Tiers 3–4 ($\phi_v$ and $H_{\mathrm{sv}}^{\mathrm{proj}}$).",
            ha="center", va="center", fontsize=8.6, color=RUST, weight="bold")
    save(fig, "inference-hierarchy.png")

if __name__ == "__main__":
    fig_valley_coherence()
    fig_axis_fidelity()
    fig_readout_contrast()
    fig_noise_and_decay()
    fig_inference_hierarchy()
    print("Generated five Chapter 13 figures.")
