from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

out = Path(__file__).resolve().parent / "figures"
out.mkdir(exist_ok=True)

navy, teal, gray, brown = "#25364a", "#086d75", "#637388", "#af4a22"
light_teal, light_brown = "#e2f2f0", "#f7ece4"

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

HBAR = 0.6582119569  # ueV * ns
L = 50.0             # nm
EZ = 30.0            # ueV
M = 0.20             # ueV
X_CROSS = L * np.sqrt(25.0 / 65.0)
SLOPE = 130.0 * X_CROSS / (L ** 2)
V_HALF = 0.342       # nm/ns = m/s

def valley_gap(x):
    return 5.0 + 65.0 * (x / L) ** 2

def detuning(x):
    return EZ - valley_gap(x)

def resonance_gap(x):
    return np.hypot(detuning(x), 2.0 * M)

def hamiltonian(x):
    d = detuning(x)
    return np.array([[0.5 * d, M], [M, -0.5 * d]], dtype=complex)

def propagate(state, x_start, x_end, speed, rtol=1e-10, t_eval=None):
    def rhs(pos, amp):
        return -1j * (hamiltonian(pos) @ amp) / (HBAR * speed)
    sol = solve_ivp(rhs, (x_start, x_end), state, method="DOP853",
                    t_eval=t_eval, rtol=rtol, atol=rtol / 10.0)
    assert sol.success
    return sol

# =========================================================
# Fig 12.1 (UPGRADED): Resonance locations + 4 levels + zoomed crossing
# =========================================================
fig, axes = plt.subplots(1, 3, figsize=(10.8, 3.0), layout="constrained")
x = np.linspace(-L, L, 601)

# (a) Resonance locations
ax = axes[0]
ax.plot(x, valley_gap(x), color=teal, lw=2.2, label=r"$E_{\mathrm{VS}}(X)$")
ax.axhline(EZ, color=brown, ls="--", lw=1.8, label=r"$E_Z = 30\,\mu\mathrm{eV}$")
ax.fill_between(x, valley_gap(x), EZ, where=(valley_gap(x) < EZ), color=light_teal, alpha=0.55)
ax.scatter([-X_CROSS, X_CROSS], [EZ, EZ], color=navy, zorder=5, s=36)
ax.annotate(r"$X_- \approx -31$ nm", (-X_CROSS, EZ), xytext=(-47, 46),
            arrowprops={"arrowstyle": "->", "color": navy, "lw": 1.0}, fontsize=8.2, color=navy)
ax.annotate(r"$X_+ \approx +31$ nm", (X_CROSS, EZ), xytext=(11, 46),
            arrowprops={"arrowstyle": "->", "color": navy, "lw": 1.0}, fontsize=8.2, color=navy)
ax.set(title="(a) Resonance locations", xlabel=r"Position $X$ (nm)", ylabel=r"Energy gap ($\mu$eV)", ylim=(0, 76))
ax.legend(loc="upper center", frameon=False, ncol=1, fontsize=8.4)

# (b) Four energy levels
ax = axes[1]
for sign in (-1, 1):
    ax.plot(x, sign * (valley_gap(x) + EZ) / 2.0, color=gray, lw=1.25)
    ax.plot(x, sign * resonance_gap(x) / 2.0, color=navy, lw=1.7)
    ax.axvline(sign * X_CROSS, color=gray, ls=":", lw=0.9)
ax.plot(x, detuning(x) / 2.0, color=teal, ls="--", lw=1.1)
ax.plot(x, -detuning(x) / 2.0, color=brown, ls="--", lw=1.1)
ax.text(-47, 44, r"$|\uparrow,e\rangle$", fontsize=8.5, color=gray)
ax.text(-47, -48, r"$|\downarrow,g\rangle$", fontsize=8.5, color=gray)
ax.text(0, 5.5, r"$A=|\uparrow,g\rangle$", ha="center", va="center", fontsize=8.3, color=teal, weight="bold")
ax.text(0, -5.5, r"$B=|\downarrow,e\rangle$", ha="center", va="center", fontsize=8.3, color=brown, weight="bold")
ax.set(title="(b) Four product levels", xlabel=r"Position $X$ (nm)", ylabel=r"Energy ($\mu$eV)", ylim=(-56, 56))

# (c) Right-hand crossing zoom
ax = axes[2]
zoom = np.linspace(X_CROSS - 0.7, X_CROSS + 0.7, 301)
ax.plot(zoom, detuning(zoom) / 2.0, color=teal, ls="--", lw=1.5, label=r"$A=|\uparrow,g\rangle$")
ax.plot(zoom, -detuning(zoom) / 2.0, color=brown, ls="--", lw=1.5, label=r"$B=|\downarrow,e\rangle$")
for sign in (-1, 1):
    ax.plot(zoom, sign * resonance_gap(zoom) / 2.0, color=navy, lw=2.1)
ax.annotate("", (X_CROSS, M), (X_CROSS, -M), arrowprops={"arrowstyle": "<->", "color": brown, "lw": 1.4})
ax.text(X_CROSS + 0.08, 0.0, r"$2|M| = 0.40\,\mu\mathrm{eV}$", va="center", color=brown, fontsize=8.4, weight="bold",
        bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.85))
ax.set(title=r"(c) Zoom at $X_+ \approx 31.0$ nm", xlabel=r"Position $X$ (nm)", ylabel=r"Energy ($\mu$eV)")
ax.legend(loc="upper center", frameon=False, ncol=2, fontsize=8.2)

for axis in axes:
    axis.title.set_weight("bold")
    axis.title.set_fontsize(9.8)
fig.savefig(out / "resonance-map.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 12.2 (UPGRADED): Interferometer paths + Equal vs Unequal splitting visibility
# =========================================================
fig, (paths, prob) = plt.subplots(1, 2, figsize=(9.6, 3.05), gridspec_kw={"width_ratios": [1.0, 1.18]}, layout="constrained")

paths.set(xlim=(0, 1), ylim=(0, 1))
paths.axis("off")
paths.set_title("(a) Mach–Zehnder interferometer for $A \\to B$", loc="left", fontsize=9.8, weight="bold")
start, mid_a, mid_b, end = (0.12, 0.52), (0.50, 0.80), (0.50, 0.24), (0.88, 0.52)
for mid, col, lbl1, lbl2 in [
    (mid_a, teal, r"stay ($p_1$)", r"flip ($1-p_2$)"),
    (mid_b, brown, r"flip ($1-p_1$)", r"stay ($p_2$)"),
]:
    paths.annotate("", mid, start, arrowprops={"arrowstyle": "->", "color": col, "lw": 2.2, "shrinkA": 15, "shrinkB": 15})
    paths.annotate("", end, mid, arrowprops={"arrowstyle": "->", "color": col, "lw": 2.2, "shrinkA": 15, "shrinkB": 15})
    paths.text(0.28, 0.72 if mid == mid_a else 0.30, lbl1, ha="center", color=col, fontsize=8.6, weight="bold")
    paths.text(0.72, 0.72 if mid == mid_a else 0.30, lbl2, ha="center", color=col, fontsize=8.6, weight="bold")

for pt, lbl in [(start, "A"), (mid_a, "A"), (mid_b, "B"), (end, "B")]:
    paths.text(*pt, lbl, ha="center", va="center", fontsize=10, weight="bold", color=navy,
               bbox=dict(boxstyle="circle,pad=0.35", facecolor="white", edgecolor=navy, lw=1.3))
paths.text(0.31, 0.06, r"Pass 1 ($X_-$)", ha="center", color=gray, fontsize=8.8)
paths.text(0.69, 0.06, r"Pass 2 ($X_+$)", ha="center", color=gray, fontsize=8.8)
paths.text(0.50, 0.52, r"Accumulates" + "\n" + r"relative phase $\Phi$", ha="center", va="center",
           fontsize=8.4, color=navy, bbox=dict(boxstyle="round,pad=0.22", facecolor=light_teal, edgecolor="none"))

phase = np.linspace(0, 2 * np.pi, 401)
# Equal splitting p1=p2=0.5 -> cos^2(Phi/2)
prob.plot(phase, np.cos(phase / 2.0) ** 2, color=teal, lw=2.2, label=r"Coherent ($p_1=p_2=0.5$)")
prob.axhline(0.5, color=teal, ls="--", lw=1.2, alpha=0.65, label=r"Phase avg. ($0.50$)")
# Unequal splitting p1=0.8, p2=0.5 -> 0.5 + 0.4 cos(Phi)
p_un = 0.8 * 0.5 + 0.2 * 0.5 + 2.0 * np.sqrt(0.4 * 0.1) * np.cos(phase)
prob.plot(phase, p_un, color=brown, lw=2.0, ls="-.", label=r"Coherent ($p_1=0.8, p_2=0.5$)")
prob.set(
    xlabel=r"Relative phase $\Phi$", ylabel=r"Final flip-flop probability $P_B$",
    xticks=[0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi],
    xticklabels=["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"],
    ylim=(-0.04, 1.36),
)
prob.legend(frameon=False, fontsize=8.2, loc="upper center", ncol=2)
prob.set_title("(b) Coherent fringes vs phase-averaged limit", loc="left", fontsize=9.8, weight="bold")
fig.savefig(out / "two-paths.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 12.3 (NEW): Double-pass P_B(v) — broad envelope + fine speed-fringe zoom
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.05), layout="constrained")

vs_broad = np.geomspace(0.06, 6.0, 300)
p_single = np.exp(-2.0 * np.pi * M ** 2 / (HBAR * vs_broad * SLOPE))
p_avg = 2.0 * p_single * (1.0 - p_single)
p_max = 4.0 * p_single * (1.0 - p_single)

ax1.fill_between(vs_broad, 0.0, p_max, color=light_teal, alpha=0.65, label=r"Coherent range $[0,\, 4p(1-p)]$")
ax1.semilogx(vs_broad, p_max, color=teal, lw=1.7, ls="--", label=r"Constructive envelope $4p(1-p)$")
ax1.semilogx(vs_broad, p_avg, color=brown, lw=2.3, label=r"Phase-averaged $2p(1-p)$")
ax1.axvline(V_HALF, color=gray, ls=":", lw=1.1)
ax1.text(0.115, 0.86, r"$v_{1/2} \approx 0.34$ m/s" + "\n" + r"($p = 0.5$)", fontsize=8.1, color=navy, ha="center")
ax1.set(xlabel=r"Shuttle speed $v$ (m/s)", ylabel=r"Double-pass $P_B$", xlim=(0.06, 6.0), ylim=(-0.03, 1.25), yticks=np.linspace(0, 1, 6))
ax1.legend(frameon=False, fontsize=8.0, loc="upper right")
ax1.set_title("(a) Broad speed envelope (2 crossings)", loc="left", fontsize=9.8, weight="bold")

# High-resolution exact ODE scan near v = 1.0 m/s (where Phi_dyn ~ 250 cycles -> 0.4% shift = 1 cycle!)
vs_zoom = np.linspace(0.992, 1.008, 120)
pb_zoom = []
for v in vs_zoom:
    sol = propagate(np.array([1.0 + 0j, 0.0 + 0j]), -L, L, v, rtol=1e-9)
    pb_zoom.append(abs(sol.y[1, -1]) ** 2)
pb_zoom = np.array(pb_zoom)
p1_ref = np.exp(-2.0 * np.pi * M ** 2 / (HBAR * 1.0 * SLOPE))

ax2.plot(vs_zoom, pb_zoom, color=teal, lw=2.1, label="Finite-time Schrödinger evolution")
ax2.axhline(4 * p1_ref * (1 - p1_ref), color=gray, ls="--", lw=1.1, label=r"Local LZ envelope $4p(1-p)\simeq 0.67$")
ax2.axhline(2 * p1_ref * (1 - p1_ref), color=brown, ls=":", lw=1.6, label=r"Phase avg. $2p(1-p)\simeq 0.33$")
ax2.set(xlabel=r"Shuttle speed $v$ near $1.00$ m/s (m/s)", ylabel=r"Computed final $P_B$",
        xlim=(0.992, 1.008), ylim=(-0.03, 0.98))
ax2.legend(frameon=False, fontsize=8.0, loc="upper right")
ax2.set_title(r"(b) Fine fringes ($\Phi_{\mathrm{dyn}}\!\approx\!250$ cycles at 1 m/s)", loc="left", fontsize=9.8, weight="bold")
fig.savefig(out / "velocity-sweep-double.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 12.4 (UPGRADED): Hold-time fringes + spatial |c_B(X)|^2 for min vs max hold
# =========================================================
period = 2.0 * np.pi * HBAR / resonance_gap(0.0)
hold = np.linspace(0, 3.0 * period, 500)

left_sol = propagate(np.array([1.0 + 0j, 0.0 + 0j]), -L, 0.0, V_HALF, rtol=1e-10)
left_mid = left_sol.y[:, -1]
evals, evecs = np.linalg.eigh(hamiltonian(0.0))
hold_phase = np.exp(-1j * np.outer(evals, hold) / HBAR)
right_cols = np.column_stack([
    propagate(evecs[:, j].astype(complex), 0.0, L, V_HALF, rtol=1e-10).y[:, -1]
    for j in range(2)
])
final_amps = right_cols @ ((evecs.conj().T @ left_mid)[:, None] * hold_phase)
pb_hold = np.abs(final_amps[1]) ** 2

# Find destructive min and constructive max inside first period
mask1 = hold <= period
tau_min = hold[mask1][int(np.argmin(pb_hold[mask1]))]
tau_max = hold[mask1][int(np.argmax(pb_hold[mask1]))]

# Trace spatial |c_B(X)|^2 across [-L, 0] then [0, +L] for both hold times!
x_left = np.linspace(-L, 0.0, 260)
x_right = np.linspace(0.0, L, 260)
sol_l_trace = propagate(np.array([1.0 + 0j, 0.0 + 0j]), -L, 0.0, V_HALF, rtol=1e-10, t_eval=x_left)
pb_l_trace = np.abs(sol_l_trace.y[1]) ** 2

def trace_right(tau_h):
    c_mid = evecs.conj().T @ left_mid
    psi_after_hold = evecs @ (c_mid * np.exp(-1j * evals * tau_h / HBAR))
    sol_r = propagate(psi_after_hold, 0.0, L, V_HALF, rtol=1e-10, t_eval=x_right)
    return np.abs(sol_r.y[1]) ** 2

pb_r_min = trace_right(tau_min)
pb_r_max = trace_right(tau_max)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.05), layout="constrained")
ax1.plot(hold, pb_hold, color=teal, lw=2.1, label="Finite-time Schrödinger evolution")
ax1.scatter([0.0], [pb_hold[0]], color=navy, s=26, zorder=5)
ax1.scatter([tau_max], [pb_hold[mask1].max()], color=brown, s=42, zorder=5)
ax1.scatter([tau_min], [pb_hold[mask1].min()], color=teal, s=42, zorder=5)
for n in range(1, 4):
    ax1.axvline(n * period, color=gray, ls=":", lw=1.0)
ax1.annotate(rf"$\tau_{{\max}}\approx{tau_max:.3f}$ ns", (tau_max, 1.0), xytext=(0.055, 0.76),
             arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.1}, fontsize=8.2, color=brown, weight="bold",
             bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.94))
ax1.annotate(rf"$\tau_{{\min}}\approx{tau_min:.3f}$ ns", (tau_min, 0.0), xytext=(0.142, 0.23),
             arrowprops={"arrowstyle": "->", "color": teal, "lw": 1.1}, fontsize=8.2, color=teal, weight="bold",
             bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.94))
ax1.set(xlim=(-0.01, hold[-1] + 0.01), ylim=(-0.05, 1.12),
        xlabel=r"Hold time $\tau_h$ at $X = 0$ (ns)", ylabel=r"Final flip-flop $P_B$")
ax1.set_title(rf"(a) Hold-time fringes ($T_\Phi \simeq {period:.4f}$ ns)", loc="left", fontsize=9.8, weight="bold")

x_full = np.concatenate([x_left, x_right])
ax2.plot(x_full, np.concatenate([pb_l_trace, pb_r_max]), color=brown, lw=2.2,
         label=rf"Constructive ($\tau_h={tau_max:.3f}$ ns $\to P_B\approx 1$)")
ax2.plot(x_full, np.concatenate([pb_l_trace, pb_r_min]), color=teal, lw=2.2, ls="--",
         label=rf"Destructive ($\tau_h={tau_min:.3f}$ ns $\to P_B\approx 0$)")
ax2.axvline(-X_CROSS, color=gray, ls=":", lw=1.0)
ax2.axvline(X_CROSS, color=gray, ls=":", lw=1.0)
ax2.axvline(0.0, color=navy, ls="-.", lw=0.9, alpha=0.5)
ax2.text(-X_CROSS - 3.2, 0.72, r"$X_-$", ha="right", fontsize=8.6, color=gray, weight="bold")
ax2.text(X_CROSS + 3.2, 0.72, r"$X_+$", ha="left", fontsize=8.6, color=gray, weight="bold")
ax2.text(0.0, 0.62, "Hold\nat $X=0$", ha="center", fontsize=8.0, color=navy)
ax2.set(xlabel=r"Position $X$ (nm)", ylabel=r"Instantaneous $|c_B(X)|^2$", xlim=(-50, 50), ylim=(-0.05, 1.32))
ax2.legend(frameon=False, fontsize=7.9, loc="upper left")
ax2.set_title("(b) Population trace across both crossings", loc="left", fontsize=9.8, weight="bold")

fig.savefig(out / "hold-fringes.png", dpi=240)
plt.close(fig)

# =========================================================
# Fig 12.5 (NEW): Experimental parameter regime (Volmer et al. 2026 Fig. 3)
# =========================================================
fig, ax = plt.subplots(figsize=(8.4, 3.0), layout="constrained")
vs_exp = np.geomspace(0.2, 60.0, 300)
slope_exp = 3.0  # ueV/nm (Volmer et al. 2026)

for m_neV, col, ls in [(300, brown, "-"), (200, teal, "--"), (100, navy, "-.")]:
    m_ueV = m_neV * 1e-3
    p_ff = 1.0 - np.exp(-2.0 * np.pi * m_ueV ** 2 / (HBAR * vs_exp * slope_exp))
    ax.loglog(vs_exp, p_ff, color=col, ls=ls, lw=2.2, label=rf"$|M| = {m_neV}\,\mathrm{{neV}}$ ($2|M|={2*m_neV}\,\mathrm{{neV}}$)")

ax.axhline(0.01, color=gray, ls=":", lw=1.1)
ax.text(0.24, 0.0125, r"$1\%$ error threshold", fontsize=8.4, color=gray)
ax.scatter([28.49], [0.01], color=brown, s=38, zorder=5)
ax.annotate(r"$v \approx 28.5$ m/s" + "\n(for 300 neV)", (28.49, 0.01), xytext=(15.0, 0.11),
            arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.1},
            fontsize=8.3, color=brown, weight="bold")
ax.set(xlabel=r"Shuttle speed $v$ (m/s)", ylabel=r"Single-pass flip-flop $P_{\mathrm{flip}}$",
       xlim=(0.2, 60.0), ylim=(5e-4, 1.2))
ax.legend(frameon=False, fontsize=8.5, loc="lower left")
ax.set_title(r"Single-pass flip-flop estimate for Volmer et al. (2026) slope $|\partial_X \delta| \approx 3\,\mu\mathrm{eV/nm}$",
             loc="left", fontsize=9.8, weight="bold")
fig.savefig(out / "volmer-resonance-estimate.png", dpi=240)
plt.close(fig)

print("Chapter 12 figures generated successfully!")
print(f"Verified hold scan: period={period:.5f} ns, tau_min={tau_min:.4f} ns, tau_max={tau_max:.4f} ns")
