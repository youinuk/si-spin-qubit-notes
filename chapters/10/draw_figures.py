from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

out = Path(__file__).resolve().parent / "figures"
out.mkdir(exist_ok=True)

HBAR = 0.6582119569  # ueV * ns
navy, teal, gray, brown = "#25364a", "#086d75", "#637388", "#af4a22"
light_teal, light_brown = "#e2f2f0", "#f7ece4"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "mathtext.fontset": "stix",
    "text.color": navy,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#8c9aa6",
    "axes.labelcolor": navy,
    "xtick.color": navy,
    "ytick.color": navy,
})

def P_LZ(D_perp, alpha):
    return np.exp(-2.0 * np.pi * abs(D_perp) ** 2 / (HBAR * abs(alpha)))

def basis(phase):
    return np.array([[1.0, 1.0],
                     [np.exp(-1j * phase), -np.exp(-1j * phase)]], dtype=complex) / np.sqrt(2.0)

def solve_valley_fixed(delta_fn, duration):
    u0 = basis(np.angle(delta_fn(0.0)))
    u1 = basis(np.angle(delta_fn(1.0)))
    def rhs(s, psi):
        d = delta_fn(s)
        H = np.array([[0.0, d], [np.conj(d), 0.0]], dtype=complex)
        return -1j * (duration / HBAR) * (H @ psi)
    sol = solve_ivp(rhs, (0.0, 1.0), u0[:, 1], atol=1e-11, rtol=1e-10)
    c1 = u1.conj().T @ sol.y[:, -1]
    return abs(c1[0]) ** 2

# =========================================================
# Fig 10.1 (UPGRADED): Crossing vs Avoided Crossing with path probabilities
# =========================================================
fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.2), layout="constrained", sharey=True)
t = np.linspace(-4, 4, 401)
coupling = 1.0

# Left: Crossing (Delta_perp = 0)
axes[0].plot(t, t, color=teal, lw=2.3, label="Diabatic state A")
axes[0].plot(t, -t, color=brown, lw=2.3, label="Diabatic state B")
axes[0].axvline(0, color=gray, lw=0.8, alpha=0.6)
axes[0].annotate("", (2.6, 2.6), (1.3, 1.3), arrowprops={"arrowstyle": "->", "color": teal, "lw": 2.4})
axes[0].text(1.5, 3.25, "Stays in A\n(0% A→B conversion)", ha="center", fontsize=8.6, color=teal, weight="bold")
axes[0].text(-3.7, -2.2, "Start: A", fontsize=8.8, color=teal, weight="bold")
axes[0].set(xlabel="Time relative to crossing", ylabel="Energy (arbitrary units)",
            xticks=[-4, 0, 4], xticklabels=["Before", "0", "After"], ylim=(-4.6, 4.6))
axes[0].legend(frameon=False, loc="lower center", fontsize=8.5)
axes[0].set_title(r"(a) Crossing ($\Delta_\perp = 0$): no transition", loc="left", fontsize=10, weight="bold")

# Right: Avoided crossing (Delta_perp != 0)
axes[1].plot(t, t, color=teal, lw=1.4, ls="--", alpha=0.65)
axes[1].plot(t, -t, color=brown, lw=1.4, ls="--", alpha=0.65)
axes[1].axvline(0, color=gray, lw=0.8, alpha=0.6)
E_ad = np.sqrt(t ** 2 + coupling ** 2)
axes[1].plot(t, E_ad, color=navy, lw=2.2, label="Adiabatic branches")
axes[1].plot(t, -E_ad, color=navy, lw=2.2)
axes[1].annotate("", (0, -0.95), (0, 0.95), arrowprops={"arrowstyle": "<->", "color": brown, "lw": 1.4})
axes[1].text(0.25, 0.0, r"$2|\Delta_\perp|$", va="center", color=brown, fontsize=9.8, weight="bold")

axes[1].annotate("", (3.0, 3.16), (1.6, 1.88), arrowprops={"arrowstyle": "->", "color": teal, "lw": 2.1})
axes[1].text(1.45, 3.45, r"Nonadiabatic: $P_{\mathrm{nonad}}$" + "\n(stays A)", ha="center", fontsize=8.4, color=teal, weight="bold")
axes[1].annotate("", (3.0, -3.16), (1.6, -1.88), arrowprops={"arrowstyle": "->", "color": brown, "lw": 2.1})
axes[1].text(1.35, -4.02, r"Adiabatic: $1 - P_{\mathrm{nonad}}$" + "\n(becomes B)", ha="center", fontsize=8.4, color=brown, weight="bold")
axes[1].set(xlabel="Time relative to crossing", xticks=[-4, 0, 4], xticklabels=["Before", "0", "After"])
axes[1].set_title(r"(b) Avoided crossing ($\Delta_\perp \neq 0$)", loc="left", fontsize=10, weight="bold")
fig.savefig(out / "crossing.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 10.2 (UPGRADED): Local tangent linearization of complex trajectory
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.1), layout="constrained")

# Left: Curved trajectory + tangent at closest approach
u = np.linspace(-1.35, 1.35, 300)
# Rotated curve passing closest to origin at u=0: Delta* = 3 + 4i (|Delta*|=5)? Use simpler rotated angle 60 deg
phi_s = np.radians(65)
e_r = np.exp(1j * phi_s)       # radial unit vector (perp to tangent)
e_t = 1j * e_r                 # tangent unit vector
z_curve = (3.0 + 0.55 * u ** 2) * e_r + (3.2 * u) * e_t
z_tan = 3.0 * e_r + (3.2 * u) * e_t
z_star = 3.0 * e_r

ax1.axhline(0, color="#c8d3da", lw=0.8)
ax1.axvline(0, color="#c8d3da", lw=0.8)
ax1.scatter([0], [0], color=navy, marker="x", s=45, zorder=5)
ax1.plot(z_curve.real, z_curve.imag, color=teal, lw=2.3, label=r"Actual $\Delta_{\mathrm{int}}(t)$")
ax1.plot(z_tan.real, z_tan.imag, color=brown, ls="--", lw=1.8, label=r"Tangent $\Delta_\ast + \dot\Delta_\ast(t-t_\ast)$")
ax1.plot([0, z_star.real], [0, z_star.imag], color=brown, ls=":", lw=1.9)
ax1.scatter([z_star.real], [z_star.imag], color=brown, s=42, zorder=5)
ax1.annotate("", (z_star.real + 1.8 * e_t.real, z_star.imag + 1.8 * e_t.imag),
             (z_star.real, z_star.imag), arrowprops={"arrowstyle": "->", "color": navy, "lw": 2.0})
ax1.text(z_star.real * 0.55 + 0.35, z_star.imag * 0.45, r"$|\Delta_\perp|=|\Delta_\ast|$", color=brown, fontsize=8.8, weight="bold")
ax1.text(z_star.real + 1.8 * e_t.real + 0.65, z_star.imag + 1.8 * e_t.imag + 0.85, r"$\dot\Delta_\ast$" + "\n" + r"($|\alpha|=2|\dot\Delta_\ast|$)",
         color=navy, fontsize=8.6, ha="center")
ax1.set(xlim=(-3.8, 5.6), ylim=(-1.0, 5.8), aspect="equal",
        xlabel=r"$\operatorname{Re}\Delta_{\mathrm{int}}$ ($\mu$eV)",
        ylabel=r"$\operatorname{Im}\Delta_{\mathrm{int}}$ ($\mu$eV)")
ax1.legend(frameon=False, fontsize=8.0, loc="lower right")
ax1.set_title("(a) General smooth minimum", loc="left", fontsize=10, weight="bold")

# Right: 10-20 nm concrete example (T = 2 ns)
ax2.axhline(0, color="#c8d3da", lw=0.8)
ax2.axvline(0, color="#c8d3da", lw=0.8)
ax2.scatter([0], [0], color=navy, marker="x", s=45, zorder=5)
ax2.plot([-5, 5], [5, 5], color=teal, lw=2.4)
ax2.annotate("", (-3.5, 5), (3.0, 5), arrowprops={"arrowstyle": "->", "color": teal, "lw": 2.2})
ax2.plot([0, 0], [0, 5], color=brown, ls=":", lw=2.0)
ax2.scatter([5, 0, -5], [5, 5, 5], color=teal, s=42, zorder=4)
ax2.text(5.0, 5.45, "Entry\n(+5, 5)", ha="center", fontsize=8.5)
ax2.text(0.0, 5.55, r"$\Delta_\ast = 5i$", ha="center", fontsize=9.2, color=navy, weight="bold")
ax2.text(-5.0, 5.45, "Exit\n(-5, 5)", ha="center", fontsize=8.5)
ax2.text(0.3, 2.5, r"$|\Delta_\perp|=5\,\mu\mathrm{eV}$", color=brown, fontsize=9, weight="bold")
ax2.text(0.0, 3.85, r"$\dot\Delta_\ast = -5\,\mu\mathrm{eV/ns}$  ($|\alpha|=10\,\mu\mathrm{eV/ns}$)",
         ha="center", fontsize=8.4, color=teal,
         bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.88))
ax2.set(xlim=(-6.8, 6.8), ylim=(-0.8, 6.9),
        xlabel=r"$\operatorname{Re}\Delta_{\mathrm{int}}$ ($\mu$eV)",
        ylabel=r"$\operatorname{Im}\Delta_{\mathrm{int}}$ ($\mu$eV)")
ax2.set_title("(b) 10–20 nm example ($T=2$ ns)", loc="left", fontsize=10, weight="bold")
fig.savefig(out / "tangent.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 10.3 (NEW): Two Danger Zones (4-level SV resonance) + Velocity Trade-off
# =========================================================
fig = plt.figure(figsize=(10.4, 5.4), layout="constrained")
gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0])
ax_v = fig.add_subplot(gs[0, 0])
ax_sv = fig.add_subplot(gs[0, 1])
ax_tr = fig.add_subplot(gs[1, :])

# Top-left: Danger Zone 1 — Valley-only avoided crossing
x_d = np.linspace(-10, 10, 300)
E_val = np.sqrt(x_d ** 2 + 2.0 ** 2)
ax_v.plot(x_d, E_val, color=navy, lw=2.1)
ax_v.plot(x_d, -E_val, color=navy, lw=2.1)
ax_v.plot(x_d, x_d, color=gray, ls="--", lw=1.0, alpha=0.6)
ax_v.plot(x_d, -x_d, color=gray, ls="--", lw=1.0, alpha=0.6)
ax_v.annotate("", (5.5, -5.8), (1.5, -2.5), arrowprops={"arrowstyle": "->", "color": teal, "lw": 2.2})
ax_v.annotate("", (5.5, 5.8), (1.5, 2.5), arrowprops={"arrowstyle": "->", "color": brown, "lw": 2.2})
ax_v.text(4.3, -9.2, r"SAFE: $|g\rangle$ ($1-P_{\mathrm{nonad}}$)", color=teal, fontsize=8.4, weight="bold", ha="center")
ax_v.text(4.3, 8.6, r"ERROR: $|e\rangle$ ($P_{\mathrm{nonad}}$)", color=brown, fontsize=8.4, weight="bold", ha="center")
ax_v.text(-7.0, -4.8, r"Start: $|g\rangle$", color=navy, fontsize=8.6, weight="bold")
ax_v.annotate("", (0, -1.9), (0, 1.9), arrowprops={"arrowstyle": "<->", "color": brown, "lw": 1.2})
ax_v.text(0.4, 0.0, r"$E_{\mathrm{VS,min}}$", va="center", color=brown, fontsize=8.6)
ax_v.set(xlabel=r"Half-detuning $\varepsilon/2$ ($\mu$eV)", ylabel=r"Energy ($\mu$eV)", xlim=(-10, 10), ylim=(-11, 11))
ax_v.set_title("(a) Danger Zone 1: Low-$E_{\\mathrm{VS}}$ valley excitation", loc="left", fontsize=9.8, weight="bold")

# Top-right: Danger Zone 2 — 4-level spin-valley diagram (E_Z = 50 ueV, E_VS = 80 -> 20 ueV)
evs = np.linspace(80, 20, 400)
ez = 50.0
M_vis = 3.2  # exaggerated slightly for visual clarity in schematic
E_ue = (ez + evs) / 2.0
E_dg = -(ez + evs) / 2.0
delta_sv = (ez - evs) / 2.0
E_mid_p = np.sqrt(delta_sv ** 2 + M_vis ** 2)
E_mid_m = -np.sqrt(delta_sv ** 2 + M_vis ** 2)

ax_sv.plot(evs, E_ue, color=gray, lw=1.3, alpha=0.7)
ax_sv.plot(evs, E_dg, color=gray, lw=1.3, alpha=0.7)
ax_sv.plot(evs, delta_sv, color=teal, ls="--", lw=1.4, alpha=0.75)
ax_sv.plot(evs, -delta_sv, color=brown, ls="--", lw=1.4, alpha=0.75)
ax_sv.plot(evs, E_mid_p, color=navy, lw=2.1)
ax_sv.plot(evs, E_mid_m, color=navy, lw=2.1)
ax_sv.invert_xaxis()  # 80 -> 50 -> 20 left to right!

ax_sv.text(78, 56, r"$|\uparrow,e\rangle$", fontsize=8.2, color=gray)
ax_sv.text(78, -58, r"$|\downarrow,g\rangle$", fontsize=8.2, color=gray)
ax_sv.text(79, -25, r"Start: $|\uparrow,g\rangle$", fontsize=8.4, color=teal, weight="bold")
ax_sv.text(28, 22, r"SAFE: $|\uparrow,g\rangle$" + "\n" + r"($P_{\mathrm{nonad}}$)", ha="center", fontsize=8.2, color=teal, weight="bold")
ax_sv.text(28, -32, r"ERROR: $|\downarrow,e\rangle$" + "\n" + r"($1-P_{\mathrm{nonad}}$)", ha="center", fontsize=8.2, color=brown, weight="bold")
ax_sv.annotate("", (50, -M_vis), (50, M_vis), arrowprops={"arrowstyle": "<->", "color": brown, "lw": 1.2})
ax_sv.text(46.2, 0.0, r"$2|M|$", va="center", ha="left", color=brown, fontsize=8.6, weight="bold", bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.85))
ax_sv.set(xlabel=r"Valley splitting $E_{\mathrm{VS}}$ ($\mu$eV)  [$E_Z = 50\,\mu\mathrm{eV}$]",
          ylabel=r"4-level Energy ($\mu$eV)", ylim=(-70, 70))
ax_sv.set_title(r"(b) Danger Zone 2: Spin–valley resonance ($E_Z \approx E_{\mathrm{VS}}$)", loc="left", fontsize=9.8, weight="bold")

# Bottom: Opposite velocity dependence & shuttling speed window
vs = np.geomspace(0.4, 50.0, 400)
err_val = P_LZ(2.0, 2.0 * vs)
err_sv = 1.0 - P_LZ(0.15, 2.0 * vs)
err_tot = err_val + err_sv
i_opt = int(np.argmin(err_tot))

ax_tr.loglog(vs, err_val, color=brown, lw=2.2, label=r"Low-$E_{\mathrm{VS}}$ valley error ($P_{\mathrm{nonad}}$, $|\Delta_\perp|=2.0\,\mu\mathrm{eV}$)")
ax_tr.loglog(vs, err_sv, color=teal, lw=2.2, label=r"Spin–valley flip-flop error ($1-P_{\mathrm{nonad}}$, $|M|=0.15\,\mu\mathrm{eV}$)")
ax_tr.loglog(vs, err_tot, color=navy, ls="--", lw=1.8, label="Cost: sum of two local errors")
ax_tr.scatter([vs[i_opt]], [err_tot[i_opt]], color=navy, s=46, zorder=5)
ax_tr.annotate(f"Minimum of the sum\n($v \\approx {vs[i_opt]:.1f}$ m/s, cost $\\approx {err_tot[i_opt]*100:.1f}\\%$)",
               (vs[i_opt], err_tot[i_opt]), xytext=(vs[i_opt] * 0.45, 2e-3),
               arrowprops={"arrowstyle": "->", "color": navy, "lw": 1.2},
               fontsize=8.6, color=navy, weight="bold", ha="center")
ax_tr.set(xlabel=r"Shuttle speed $v$ (m/s = nm/ns)", ylabel="Error probability", xlim=(0.4, 50), ylim=(1e-5, 1.3))
ax_tr.legend(frameon=False, fontsize=8.4, loc="lower right")
ax_tr.set_title("(c) Opposite velocity trade-off: too fast causes valley excitation, too slow causes spin–valley flip-flop",
                loc="left", fontsize=9.8, weight="bold")
fig.savefig(out / "two-danger-zones.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 10.4 (NEW): Infinite-time LZ vs Finite-interval Schrödinger integration
# =========================================================
# Fixed |Delta_perp| = 2.0 ueV, vary sweep rate |alpha| from 5 to 200 ueV/ns
alphas = np.geomspace(5.0, 200.0, 70)
plz_arr = [P_LZ(2.0, a) for a in alphas]
# Finite interval A: Re from +4 to -4 ueV (end detuning = 2 times the minimum gap)
# Duration T = 2 * 4 / (alpha / 2) = 16 / alpha
p_narrow = [solve_valley_fixed(lambda s: (4.0 - 8.0 * s) + 2.0j, 16.0 / a) for a in alphas]
# Wider interval B: Re from +20 to -20 ueV (end detuning = 10 times the minimum gap)
p_wide = [solve_valley_fixed(lambda s: (20.0 - 40.0 * s) + 2.0j, 80.0 / a) for a in alphas]

fig, ax = plt.subplots(figsize=(8.4, 3.1), layout="constrained")
ax.loglog(alphas, plz_arr, color=navy, lw=2.4, label=r"Standard infinite-time LZ formula $P_{\mathrm{nonad}}$")
ax.loglog(alphas, p_narrow, color=brown, lw=2.0, ls="--", label=r"Finite path $\operatorname{Re}\Delta \in [-4, +4]\,\mu\mathrm{eV}$ (narrow)")
ax.loglog(alphas, p_wide, color=teal, lw=1.9, ls=":", label=r"Wider path $\operatorname{Re}\Delta \in [-20, +20]\,\mu\mathrm{eV}$")
ax.set(xlabel=r"Sweep rate $|\alpha| = 2|\dot\Delta_\ast|$ ($\mu$eV/ns)", ylabel=r"Excitation probability $P_e$",
       xlim=(5, 200), ylim=(1e-6, 1.2))
ax.legend(frameon=False, fontsize=8.6, loc="lower right")
ax.set_title(r"Infinite-time LZ vs finite-path evolution ($|\Delta_\perp| = 2\,\mu\mathrm{eV}$, $E_{\mathrm{VS,min}} = 4\,\mu\mathrm{eV}$)",
             loc="left", fontsize=10, weight="bold")
fig.savefig(out / "lz-vs-finite.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 10.5 (NEW): Sequential double crossing — LZS phase interference
# =========================================================
def delta_double(s):
    return 15.0 * (4.0 * (s - 0.5) ** 2 - 0.36) + 1.5j

s_g = np.linspace(0, 1, 300)
evs_dbl = [2.0 * abs(delta_double(t)) for t in s_g]
Ts = np.linspace(0.4, 4.2, 160)
p_lzs = [solve_valley_fixed(delta_double, T) for T in Ts]
p_incoh = [2.0 * P_LZ(1.5, 72.0 / T) * (1.0 - P_LZ(1.5, 72.0 / T)) for T in Ts]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 3.0), gridspec_kw={"width_ratios": [0.9, 1.35]}, layout="constrained")
ax1.plot(s_g, evs_dbl, color=teal, lw=2.2)
ax1.fill_between(s_g, 0, evs_dbl, color=light_teal, alpha=0.55)
ax1.scatter([0.2, 0.8], [3.0, 3.0], color=brown, s=38, zorder=5)
ax1.annotate("Pocket 1", (0.2, 3.0), xytext=(0.18, 8.5), ha="center",
             arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.1}, color=brown, fontsize=8.5)
ax1.annotate("Pocket 2", (0.8, 3.0), xytext=(0.82, 8.5), ha="center",
             arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.1}, color=brown, fontsize=8.5)
ax1.set(xlabel="Normalized progress $s = t/T$", ylabel=r"$E_{\mathrm{VS}}(s)$ ($\mu$eV)", ylim=(0, 22))
ax1.set_title("(a) Two sequential low-$E_{\\mathrm{VS}}$ pockets", loc="left", fontsize=9.8, weight="bold")

ax2.plot(Ts, p_lzs, color=brown, lw=2.1, label="Coherent numerical evolution")
ax2.plot(Ts, p_incoh, color=teal, ls="--", lw=1.9, label=r"Incoherent double LZ: $2P_1(1-P_1)$")
ax2.set(xlabel="Total passage time $T$ (ns)", ylabel=r"Final excitation $P_e$", xlim=(0.4, 4.2), ylim=(-0.03, 1.28))
ax2.legend(frameon=False, fontsize=8.2, loc="upper right")
ax2.set_title("(b) Final excitation vs passage time", loc="left", fontsize=9.8, weight="bold")
fig.savefig(out / "double-crossing-lzs.png", dpi=230)
plt.close(fig)

print("Chapter 10 figures generated successfully!")
