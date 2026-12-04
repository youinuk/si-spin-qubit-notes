from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

out = Path(__file__).resolve().parent / "figures"
out.mkdir(exist_ok=True)

navy, teal, gray, brown = "#25364a", "#086d75", "#637388", "#af4a22"
light_teal, light_brown, light_gray = "#e2f2f0", "#f7ece4", "#eef2f5"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.2,
    "mathtext.fontset": "stix",
    "text.color": navy,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#8c9aa6",
    "axes.labelcolor": navy,
    "xtick.color": navy,
    "ytick.color": navy,
})

# =========================================================
# Fig 11.1 (UPGRADED): Virtual 2-step orbital pathway + (A+B)^2 4-path split
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.2), gridspec_kw={"width_ratios": [1.18, 1.0]}, layout="constrained")

# Panel (a): Virtual orbital pathway
ax1.set(xlim=(0, 1.0), ylim=(-0.08, 1.12))
ax1.axis("off")
ax1.set_title("(a) Second-order virtual orbital pathway", loc="left", fontsize=10.2, weight="bold")
states = [
    (0.16, 0.30, r"$|A\rangle = |\uparrow,+z,s\rangle$", r"$\mathcal{P}$ (low $s$-orbital)"),
    (0.50, 0.84, r"$|q\rangle = |\downarrow,+z,p\rangle$", r"$\mathcal{Q}$ (high $p$-orbital)"),
    (0.84, 0.30, r"$|B\rangle = |\downarrow,-z,s\rangle$", r"$\mathcal{P}$ (low $s$-orbital)"),
]
for x, y, symbol, group in states:
    ax1.plot([x - 0.11, x + 0.11], [y, y], color=navy, lw=2.0)
    ax1.text(x, y + 0.05, symbol, ha="center", va="bottom", fontsize=9.8, weight="bold")
    ax1.text(x, y - 0.06, group, ha="center", va="top", color=gray, fontsize=8.4)

ax1.annotate("", xy=(0.41, 0.82), xytext=(0.24, 0.34),
             arrowprops=dict(arrowstyle="->", color=teal, lw=1.9))
ax1.annotate("", xy=(0.76, 0.34), xytext=(0.59, 0.82),
             arrowprops=dict(arrowstyle="->", color=brown, lw=1.9))
ax1.text(0.19, 0.65, "1. " + r"$QHP$" + "\n" + r"$H_{\mathrm{grad}}\propto \xi\sigma_x$" + "\n" + r"($s\!\to\!p$, $\uparrow\!\to\!\downarrow$)",
         ha="center", va="center", color=teal, fontsize=8.5)
ax1.text(0.81, 0.65, "2. " + r"$PHQ$" + "\n" + r"$U_{\mathrm{int}}(\xi,z)$" + "\n" + r"($p\!\to\!s$, $+z\!\to\!-z$)",
         ha="center", va="center", color=brown, fontsize=8.5)

# Energy denominator arrow
ax1.annotate("", xy=(0.50, 0.68), xytext=(0.50, 0.30),
             arrowprops=dict(arrowstyle="<->", color=gray, ls=":", lw=1.2))
ax1.text(0.50, 0.49, r"$E - E_q \approx -\Delta E_{\mathrm{orb}}$",
         ha="center", va="center", fontsize=8.3, color=navy,
         bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#c8d3da"))

ax1.annotate("", xy=(0.74, 0.09), xytext=(0.26, 0.09),
             arrowprops=dict(arrowstyle="->", ls="--", color=navy, lw=1.4))
ax1.text(0.50, -0.05, r"Effective matrix element $\propto \frac{\langle B|U_{\mathrm{int}}|q\rangle\langle q|H_{\mathrm{grad}}|A\rangle}{E - E_q}$",
         ha="center", va="bottom", fontsize=8.7, color=navy)

# Panel (b): Four second-order paths, with the resolvent omitted
ax2.set(xlim=(0, 10), ylim=(0, 6.2))
ax2.axis("off")
ax2.set_title("(b) Four terms in the second-order projection", loc="left", fontsize=10.2, weight="bold")

rows = [
    (4.65, light_teal, teal, r"Cross term 1: $U_{\mathrm{int}} \leftarrow H_{\mathrm{grad}}$",
     "Spin flip + valley mix  →  Spin–valley $M$"),
    (3.30, light_teal, teal, r"Cross term 2: $H_{\mathrm{grad}} \leftarrow U_{\mathrm{int}}$",
     "Valley mix + spin flip  →  Spin–valley $M$"),
    (1.85, light_gray, gray, r"Square term 3: $H_{\mathrm{grad}} \leftarrow H_{\mathrm{grad}}$",
     r"$\sigma_x^2 = I$: spin returns → diagonal energy shift"),
    (0.50, light_gray, gray, r"Square term 4: $U_{\mathrm{int}} \leftarrow U_{\mathrm{int}}$",
     "Spin untouched → pure valley / energy shift"),
]
for y0, bg, ec, title, desc in rows:
    box = FancyBboxPatch((0.25, y0), 9.5, 1.05, boxstyle="round,pad=0.1,rounding_size=0.22",
                         facecolor=bg, edgecolor=ec, lw=1.2)
    ax2.add_patch(box)
    ax2.text(0.55, y0 + 0.72, title, ha="left", va="center", fontsize=8.8, weight="bold", color=navy)
    ax2.text(0.55, y0 + 0.28, desc, ha="left", va="center", fontsize=8.3, color=ec if ec != gray else navy)

fig.savefig(out / "virtual-orbital.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 11.2 (NEW): Flat vs Stepped interface dipole + SOC interference
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.1), gridspec_kw={"width_ratios": [1.05, 1.05]}, layout="constrained")

# Panel (a): Envelope shift -> intervalley dipole <g|xi|e>
xi = np.linspace(-3.2, 3.2, 400)
env_flat = np.exp(-0.5 * xi ** 2)
env_g = np.exp(-0.5 * (xi + 0.35) ** 2)
env_e = np.exp(-0.5 * (xi - 0.35) ** 2)
ax1.plot(xi, env_flat, color=gray, ls=":", lw=1.6, label=r"Flat interface ($|g\rangle,|e\rangle$ centered)")
ax1.plot(xi, env_g, color=teal, lw=2.1, label=r"Stepped interface: $|F_g(\xi)|^2$")
ax1.plot(xi, env_e, color=brown, lw=2.1, ls="--", label=r"Stepped interface: $|F_e(\xi)|^2$")
ax1.axvline(0, color="#c8d3da", lw=0.9)
ax1.annotate("", (0.35, 1.05), (-0.35, 1.05), arrowprops={"arrowstyle": "<->", "color": navy, "lw": 1.3})
ax1.text(0.0, 1.11, r"Illustrative density shifts", ha="center", va="bottom", fontsize=9.2, weight="bold", color=navy)
ax1.set(xlabel=r"Lateral coordinate $\xi / \ell_0$", ylabel="Envelope density (a.u.)",
        xlim=(-3.0, 3.0), ylim=(0, 1.65), yticks=[])
ax1.legend(frameon=False, fontsize=8.0, loc="upper center")
ax1.set_title("(a) Lateral densities near an interface step", loc="left", fontsize=10, weight="bold")

# Panel (b): Constructive vs destructive interference of M_syn(b_perp) and M_SOC
b_mT = np.linspace(0.0, 1.2, 300)  # mT/nm
mu_B = 57.8838  # ueV/T
r_ge = 1.5  # nm
M_syn = 0.5 * 2.0 * mu_B * (b_mT * 1e-3) * r_ge * 1e3  # neV
M_soc = 40.0  # neV
M_const = np.abs(M_syn + M_soc)
M_dest = np.abs(M_syn - M_soc)
b_zero = M_soc / (mu_B * r_ge)  # mT/nm

ax2.plot(b_mT, M_syn, color=gray, ls=":", lw=1.6, label=r"Synthetic SOC only ($|M_{\mathrm{syn}}|$)")
ax2.plot(b_mT, M_const, color=teal, lw=2.1, label=r"Constructive ($|M_{\mathrm{syn}} + M_{\mathrm{SOC}}|$)")
ax2.plot(b_mT, M_dest, color=brown, lw=2.2, label=r"Destructive ($|M_{\mathrm{syn}} - M_{\mathrm{SOC}}|$)")
ax2.scatter([b_zero], [0.0], color=brown, s=42, zorder=5)
ax2.annotate(f"Cancellation\n($b_\\perp \\approx {b_zero:.2f}$ mT/nm)",
             (b_zero, 0.0), xytext=(b_zero + 0.14, 34),
             arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.2},
             fontsize=8.4, color=brown, weight="bold",
             bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.94))
ax2.set(xlabel=r"Transverse field gradient $b_\perp$ (mT/nm)", ylabel=r"Total coupling $|M|$ (neV)",
        xlim=(0, 1.2), ylim=(-4, 150))
ax2.legend(frameon=False, fontsize=8.0, loc="upper left")
ax2.set_title(r"(b) Interference with intrinsic SOC ($|M_{\mathrm{SOC}}|=40$ neV)", loc="left", fontsize=10, weight="bold")

fig.savefig(out / "dipole-and-interference.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 11.3 (UPGRADED): 4-level spectrum + 4x4 -> 2x2 H_res block extraction
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.15), gridspec_kw={"width_ratios": [1.28, 1.0]}, layout="constrained")

dv = np.linspace(-28, 28, 301)
ez, m = 50.0, 2.0
sig = 2 * ez - dv
ax1.plot(dv, sig / 2, color=gray, lw=1.4)
ax1.plot(dv, -sig / 2, color=gray, lw=1.4)
ax1.plot(dv, dv / 2, "--", color=teal, lw=1.5, label=r"$|\uparrow,g\rangle$")
ax1.plot(dv, -dv / 2, "--", color=brown, lw=1.5, label=r"$|\downarrow,e\rangle$")
ax1.plot(dv, np.sqrt((dv / 2) ** 2 + m ** 2), color=navy, lw=2.1)
ax1.plot(dv, -np.sqrt((dv / 2) ** 2 + m ** 2), color=navy, lw=2.1)
ax1.annotate("", (0, m), (0, -m), arrowprops={"arrowstyle": "<->", "color": brown, "lw": 1.3})
ax1.text(3.2, 0.0, r"$2|M| = 4\,\mu\mathrm{eV}$", va="center", color=brown, fontsize=8.6, weight="bold", bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.88))
ax1.text(-27.0, 64, r"$|\uparrow,e\rangle$ ($+\Sigma/2$)", color=gray, fontsize=8.6)
ax1.text(-27.0, -68, r"$|\downarrow,g\rangle$ ($-\Sigma/2$)", color=gray, fontsize=8.6)
ax1.set(xlabel=r"Detuning $\delta = E_Z - E_{\mathrm{VS}}$ ($\mu$eV)", ylabel=r"Energy ($\mu$eV)", ylim=(-76, 76))
ax1.legend(frameon=False, loc="center right", fontsize=8.8)
ax1.set_title(r"(a) 4-level spectrum ($E_Z = 50\,\mu\mathrm{eV}$, $|M|=2\,\mu\mathrm{eV}$)", loc="left", fontsize=9.8, weight="bold")

# Panel (b): Visual 4x4 matrix highlighting middle 2x2 H_res block
ax2.set(xlim=(0, 10), ylim=(0, 10))
ax2.axis("off")
ax2.set_title(r"(b) Extracting $2\times 2$ resonant block $H_{\mathrm{res}}$", loc="left", fontsize=9.8, weight="bold")

labels = [r"$|\uparrow,e\rangle$", r"$|\uparrow,g\rangle$", r"$|\downarrow,e\rangle$", r"$|\downarrow,g\rangle$"]
entries = [
    [r"$+\Sigma/2$", r"$w_{12}$", r"$w_{13}$", r"$w_{14}$"],
    [r"$w_{12}^*$", r"$+\delta_{\mathrm{eff}}/2$", r"$M$", r"$w_{24}$"],
    [r"$w_{13}^*$", r"$M^*$", r"$-\delta_{\mathrm{eff}}/2$", r"$w_{34}$"],
    [r"$w_{14}^*$", r"$w_{24}^*$", r"$w_{34}^*$", r"$-\Sigma/2$"],
]
x_cols = [2.6, 4.6, 6.6, 8.6]
y_rows = [7.8, 5.9, 4.0, 2.1]

# Outer 4x4 background box
ax2.add_patch(FancyBboxPatch((1.6, 1.15), 8.0, 7.6, boxstyle="round,pad=0.1,rounding_size=0.3",
                             facecolor="#fafbfc", edgecolor="#b8c4cc", lw=1.2))
# Highlight middle 2x2 H_res block!
ax2.add_patch(FancyBboxPatch((3.62, 3.08), 3.96, 3.74, boxstyle="round,pad=0.08,rounding_size=0.25",
                             facecolor=light_teal, edgecolor=teal, lw=2.0))
for i, lbl in enumerate(labels):
    c = teal if i in (1, 2) else gray
    ax2.text(0.85, y_rows[i], lbl, ha="center", va="center", fontsize=8.8, color=c, weight="bold" if i in (1, 2) else "normal")
    ax2.text(x_cols[i], 9.25, lbl, ha="center", va="center", fontsize=8.5, color=c, weight="bold" if i in (1, 2) else "normal")

for r in range(4):
    for c in range(4):
        in_res = (r in (1, 2)) and (c in (1, 2))
        col = brown if (r, c) in ((1, 2), (2, 1)) else (navy if in_res else gray)
        ax2.text(x_cols[c], y_rows[r], entries[r][c], ha="center", va="center",
                 fontsize=9.2 if in_res else 8.2, color=col, weight="bold" if in_res else "normal")

ax2.text(5.6, 0.45, r"Highlighted center $= H_{\mathrm{res}}$ (far outer states $\pm\Sigma/2$ decoupled)",
         ha="center", va="center", fontsize=8.3, color=teal, weight="bold")

fig.savefig(out / "four-levels.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 11.4 (NEW): Longitudinal (SpinBus sigma_z tau_z^eig) vs Transverse (sigma_x tau_x^eig)
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.05), sharey=True, layout="constrained")

evs = np.linspace(30, 70, 300)
ez0 = 50.0
kx = 2.0  # exaggerated slightly so shift is clearly visible

# Left: Longitudinal coupling kappa_x * sigma_z * tau_z^eig (M = 0)
# Energies: |up,e> = +ez/2 + evs/2 + kx; |up,g> = +ez/2 - evs/2 - kx
#           |dn,e> = -ez/2 + evs/2 - kx; |dn,g> = -ez/2 - evs/2 + kx
# Notice E(up,g) - E(dn,e) = ez - evs (still crosses at evs=50 with ZERO gap!)
# Wait: E(up,g) = (ez - evs)/2 - kx, E(dn,e) = -(ez - evs)/2 - kx -> shifted down by kx, gap = 0!
E_ug_L = (ez0 - evs) / 2.0 - kx
E_de_L = -(ez0 - evs) / 2.0 - kx
ax1.plot(evs, (ez0 - evs) / 2.0, color=gray, ls=":", lw=1.1, label=r"Bare ($\kappa_x = 0$)")
ax1.plot(evs, -(ez0 - evs) / 2.0, color=gray, ls=":", lw=1.1)
ax1.plot(evs, E_ug_L, color=teal, lw=2.2, label=r"$|\uparrow,g\rangle$ ($E_Z^g = E_Z - 2\kappa_x$)")
ax1.plot(evs, E_de_L, color=brown, lw=2.2, label=r"$|\downarrow,e\rangle$ ($E_Z^e = E_Z + 2\kappa_x$)")
ax1.scatter([50.0], [-kx], color=navy, s=42, zorder=5)
ax1.annotate("Exact crossing!\nGap = 0 ($M = 0$)", (50.0, -kx), xytext=(50.0, -10.5), ha="center",
             arrowprops={"arrowstyle": "->", "color": navy, "lw": 1.2},
             fontsize=8.5, color=navy, weight="bold")
ax1.set(xlabel=r"Valley splitting $E_{\mathrm{VS}}$ ($\mu$eV)", ylabel=r"Middle-block energy ($\mu$eV)",
        xlim=(30, 70), ylim=(-14, 15.5))
ax1.legend(frameon=False, fontsize=7.9, loc="upper center")
ax1.set_title(r"(a) Longitudinal $\kappa_x\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$: no spin flip", loc="left", fontsize=9.6, weight="bold")

# Right: Transverse coupling M * sigma_x * tau_x^eig (|M| = 2 ueV)
M_tr = 2.0
d_tr = ez0 - evs
ax2.plot(evs, d_tr / 2.0, color=teal, ls="--", lw=1.2, alpha=0.7)
ax2.plot(evs, -d_tr / 2.0, color=brown, ls="--", lw=1.2, alpha=0.7)
ax2.plot(evs, np.hypot(d_tr / 2.0, M_tr), color=navy, lw=2.2, label="Mixed eigenstates")
ax2.plot(evs, -np.hypot(d_tr / 2.0, M_tr), color=navy, lw=2.2)
ax2.annotate("", (50.0, M_tr), (50.0, -M_tr), arrowprops={"arrowstyle": "<->", "color": brown, "lw": 1.4})
ax2.text(51.2, 0.0, r"Opened gap $2|M|$", va="center", color=brown, fontsize=8.8, weight="bold")
ax2.set(xlabel=r"Valley splitting $E_{\mathrm{VS}}$ ($\mu$eV)", xlim=(30, 70))
ax2.legend(frameon=False, fontsize=8.2, loc="upper right")
ax2.set_title(r"(b) Transverse $\lambda\,\sigma_x\otimes\tau_x^{\mathrm{eig}}$: opens flip-flop gap", loc="left", fontsize=9.6, weight="bold")

fig.savefig(out / "spinbus-vs-flipflop.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 11.5 (UPGRADED): Weight + Relaxation channel + Hot spot rate curve
# =========================================================
fig, (ax_w, ax_d, ax_h) = plt.subplots(1, 3, figsize=(10.8, 3.05),
                                       gridspec_kw={"width_ratios": [1.1, 0.95, 1.15]}, layout="constrained")

det = np.linspace(-8, 8, 401)
b_weight = 0.5 * (1.0 + det / np.hypot(det, 2.0))
ax_w.plot(det, b_weight, color=teal, lw=2.1, label="Lower branch")
ax_w.plot(det, 1.0 - b_weight, color=brown, lw=2.1, label="Upper branch")
ax_w.axvline(0, color=gray, ls=":", lw=1.0)
ax_w.scatter([0], [0.5], color=navy, s=26, zorder=4)
ax_w.set(xlabel=r"Detuning $\delta_{\mathrm{eff}} / |M|$", ylabel=r"Weight of $|\downarrow,e\rangle$",
         yticks=[0, 0.5, 1], xlim=(-8, 8))
ax_w.legend(frameon=False, fontsize=8.2, loc="center right")
ax_w.set_title(r"(a) Exact $|\downarrow,e\rangle$ admixture", loc="left", fontsize=9.6, weight="bold")

# Panel (b): Static relaxation channel schematic
ax_d.set(xlim=(0, 1), ylim=(0, 1))
ax_d.axis("off")
ax_d.set_title("(b) Hot-spot decay channel", loc="left", fontsize=9.6, weight="bold")
for x, state in [(0.24, r"$|\uparrow,g\rangle$"), (0.76, r"$|\downarrow,e\rangle$")]:
    ax_d.plot([x - 0.14, x + 0.14], [0.72, 0.72], color=navy, lw=1.8)
    ax_d.text(x, 0.78, state, ha="center", fontsize=9.5, weight="bold")
ax_d.annotate("", xy=(0.59, 0.72), xytext=(0.41, 0.72),
              arrowprops=dict(arrowstyle="<->", ls="--", color=teal, lw=1.6))
ax_d.text(0.50, 0.60, r"$M$ mixes", ha="center", color=teal, fontsize=8.6, weight="bold")
ax_d.annotate("", xy=(0.76, 0.27), xytext=(0.76, 0.66),
              arrowprops=dict(arrowstyle="->", color=brown, lw=1.9))
ax_d.text(0.71, 0.45, "Fast valley\nphonon decay\n" + r"($\Gamma_v$)", ha="right", va="center", color=brown, fontsize=8.2)
ax_d.plot([0.62, 0.90], [0.22, 0.22], color=navy, lw=1.8)
ax_d.text(0.76, 0.08, r"$|\downarrow,g\rangle$ (ground)", ha="center", fontsize=9.0, weight="bold")

# Panel (c): Hot spot relaxation rate Gamma_1 / Gamma_v vs detuning
# Exact branch connected to |up,g>: weight = 0.5 * (1 - |det|/sqrt(det^2 + 4))
det_h = np.linspace(-8, 8, 500)
gamma_exact = 0.5 * (1.0 - np.abs(det_h) / np.hypot(det_h, 2.0))
# Perturbation 1 / det^2 (clipped for plotting)
det_pos = np.linspace(1.15, 8, 200)
gamma_pert = 1.0 / (det_pos ** 2)
ax_h.semilogy(det_h, gamma_exact, color=teal, lw=2.2, label=r"Spin-like weight, one channel")
ax_h.semilogy(det_pos, gamma_pert, color=brown, ls="--", lw=1.6, label=r"1st-order pert. $(|M|/\delta_{\mathrm{eff}})^2$")
ax_h.semilogy(-det_pos, gamma_pert, color=brown, ls="--", lw=1.6)
ax_h.scatter([0], [0.5], color=brown, s=36, zorder=5)
ax_h.annotate(r"Hot spot peak" + "\n" + r"($\Gamma_1 = \Gamma_v/2$)", (0, 0.5), xytext=(1.8, 0.42),
              arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.1},
              fontsize=8.2, color=brown, weight="bold")
ax_h.set(xlabel=r"Detuning $\delta_{\mathrm{eff}} / |M|$", ylabel=r"Spin decay rate $\Gamma_1 / \Gamma_v$",
         xlim=(-8, 8), ylim=(1e-2, 1.5))
ax_h.legend(frameon=False, fontsize=7.6, loc="lower center")
ax_h.set_title("(c) Flat-spectrum model", loc="left", fontsize=9.6, weight="bold")

fig.savefig(out / "mixing-and-relaxation.png", dpi=240)
plt.close(fig)

print("Chapter 11 figures generated successfully!")
