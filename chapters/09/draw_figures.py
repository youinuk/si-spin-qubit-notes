from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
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

def basis(phase):
    return np.array([[1.0, 1.0],
                     [np.exp(-1j * phase), -np.exp(-1j * phase)]], dtype=complex) / np.sqrt(2.0)

def solve_valley(delta_fn, duration, mode="fixed", n_eval=250):
    def dphi_ds(s):
        eps = 1e-6
        s0, s1 = max(0.0, s - eps), min(1.0, s + eps)
        dm = delta_fn(s)
        ddot = (delta_fn(s1) - delta_fn(s0)) / (s1 - s0)
        return np.imag(np.conj(dm) * ddot) / (abs(dm) ** 2)

    s_eval = np.linspace(0.0, 1.0, n_eval)
    u0 = basis(np.angle(delta_fn(0.0)))

    if mode == "fixed":
        def rhs(s, psi):
            d = delta_fn(s)
            H = np.array([[0.0, d], [np.conj(d), 0.0]], dtype=complex)
            return -1j * (duration / HBAR) * (H @ psi)
        sol = solve_ivp(rhs, (0.0, 1.0), u0[:, 1], t_eval=s_eval, atol=1e-11, rtol=1e-10)
        pe_t = np.array([
            abs(basis(np.angle(delta_fn(s)))[:, 0].conj() @ sol.y[:, i]) ** 2
            for i, s in enumerate(s_eval)
        ])
        return pe_t[-1], s_eval, pe_t

    elif mode == "moving":
        def rhs(s, c):
            rho = abs(delta_fn(s))
            dp = dphi_ds(s)
            H = np.array([[rho, 0.0], [0.0, -rho]], dtype=complex) + \
                (HBAR * dp / (2.0 * duration)) * np.array([[-1.0, 1.0], [1.0, -1.0]], dtype=complex)
            return -1j * (duration / HBAR) * (H @ c)
        sol = solve_ivp(rhs, (0.0, 1.0), np.array([0j, 1.0 + 0j]), t_eval=s_eval, atol=1e-11, rtol=1e-10)
        pe_t = np.abs(sol.y[0]) ** 2
        return pe_t[-1], s_eval, pe_t

    elif mode == "moving_no_nac":
        def rhs(s, c):
            rho = abs(delta_fn(s))
            H = np.array([[rho, 0.0], [0.0, -rho]], dtype=complex)
            return -1j * (duration / HBAR) * (H @ c)
        sol = solve_ivp(rhs, (0.0, 1.0), np.array([0j, 1.0 + 0j]), t_eval=s_eval, atol=1e-11, rtol=1e-10)
        pe_t = np.abs(sol.y[0]) ** 2
        return pe_t[-1], s_eval, pe_t

    elif mode == "fixed_double":
        def rhs(s, psi):
            d = delta_fn(s)
            U = basis(np.angle(d))
            dp = dphi_ds(s)
            H_bare = np.array([[0.0, d], [np.conj(d), 0.0]], dtype=complex)
            H_nac = (HBAR * dp / (2.0 * duration)) * np.array([[-1.0, 1.0], [1.0, -1.0]], dtype=complex)
            H_tot = H_bare + U @ H_nac @ U.conj().T
            return -1j * (duration / HBAR) * (H_tot @ psi)
        sol = solve_ivp(rhs, (0.0, 1.0), u0[:, 1], t_eval=s_eval, atol=1e-11, rtol=1e-10)
        pe_t = np.array([
            abs(basis(np.angle(delta_fn(s)))[:, 0].conj() @ sol.y[:, i]) ** 2
            for i, s in enumerate(s_eval)
        ])
        return pe_t[-1], s_eval, pe_t

# =========================================================
# Fig 9.1 (NEW): Commuting (fixed axis) vs Rotating axis (frozen state)
# =========================================================
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.05), layout="constrained")
for ax in axes:
    ax.set(xlim=(-1.38, 1.38), ylim=(-1.32, 1.32), aspect="equal")
    ax.axis("off")
    ax.add_patch(plt.Circle((0, 0), 0.85, fill=False, color="#b6c4cc", lw=1.1))
    ax.axhline(0, xmin=0.14, xmax=0.86, color="#c8d3da", lw=0.8)
    ax.axvline(0, ymin=0.14, ymax=0.86, color="#c8d3da", lw=0.8)
    ax.text(0.94, -0.04, r"$+x$", fontsize=9.5, color=gray)
    ax.text(0.06, 0.94, r"$+y$", fontsize=9.5, color=gray)

# (a) Fixed phase: h_v shrinks/grows along +x, state stays pinned at -x
axes[0].annotate("", (0.82, 0), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.4, "color": brown, "alpha": 0.45})
axes[0].annotate("", (0.34, 0), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.4, "color": brown})
axes[0].annotate("", (-0.82, 0), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.5, "color": teal})
axes[0].text(0.45, -0.26, r"$\mathbf{h}_v(t)$ shrinks" + "\n(no rotation)", ha="center", fontsize=8.5, color=brown)
axes[0].text(-0.52, 0.25, r"$|\psi(t)\rangle = |g\rangle$" + "\nfixed direction", ha="center", fontsize=8.8, color=teal, weight="bold")
axes[0].set_title(r"(a) Fixed $\phi_v$: $[H(t_1),H(t_2)]=0$", fontsize=9.8, weight="bold")

# (b) Slow rotation (large E_VS / fast precession): state tracks |g(t)>
for deg, alpha in [(135, 0.35), (90, 0.65), (45, 1.0)]:
    r = np.radians(deg)
    axes[1].annotate("", (0.80 * np.cos(r), 0.80 * np.sin(r)), (0, 0),
                     arrowprops={"arrowstyle": "->", "lw": 2.0, "color": teal, "alpha": alpha})
# Projected path of the instantaneous ground-state direction.
theta_s = np.linspace(np.radians(135), np.radians(45), 140)
axes[1].plot(0.7 * np.cos(theta_s), 0.7 * np.sin(theta_s), color=navy, lw=1.35)
axes[1].text(0.0, -0.45, r"Fast precession ($\omega_v \gg |\dot\phi_v|$)" + "\n" + r"$|\psi(t)\rangle$ follows $|g(t)\rangle$",
             ha="center", va="center", fontsize=8.6, color=navy)
axes[1].set_title(r"(b) Adiabatic tracking ($\eta_v \ll 1$)", fontsize=9.8, weight="bold")

# (c) Fast rotation near small gap: |psi> freezes west while axis flips 180 deg!
axes[2].annotate("", (-0.80, 0.08), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.6, "color": navy})
axes[2].annotate("", (0.80, 0.0), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.2, "color": teal})
axes[2].annotate("", (-0.80, -0.06), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.0, "color": brown, "ls": "--"})
arc_f = Arc((0, 0), 1.05, 1.05, angle=0, theta1=5, theta2=175, color=teal, lw=1.3, ls=":")
axes[2].add_patch(arc_f)
axes[2].annotate("", (0.52, 0.06), (0.48, 0.16), arrowprops={"arrowstyle": "->", "color": teal, "lw": 1.3})
axes[2].text(-0.50, 0.34, r"$|\psi\rangle$ frozen", ha="center", fontsize=8.6, color=navy, weight="bold")
axes[2].text(-0.52, -0.34, r"New $|e\rangle$", ha="center", fontsize=8.6, color=brown, weight="bold")
axes[2].text(0.48, -0.28, r"New $|g\rangle$", ha="center", fontsize=8.6, color=teal, weight="bold")
axes[2].text(0.0, 0.64, r"Basis turns $180^\circ$", ha="center", fontsize=8.3, color=teal)
axes[2].set_title(r"(c) Sudden-change limit", fontsize=9.8, weight="bold")

fig.savefig(out / "commuting-vs-rotating.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 9.2 (NEW): Gap E_VS(X), rotation rate |phidot|, and local eta_v(X)
# =========================================================
s = np.linspace(0, 1, 400)
X_nm = 10.0 + 10.0 * s
delta_s = (5.0 - 10.0 * s) + 5.0j
evs_s = 2.0 * np.abs(delta_s)
dphi_ds_arr = 50.0 / (np.abs(delta_s) ** 2)

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(10.6, 2.95), layout="constrained")

ax1.plot(X_nm, evs_s, color=teal, lw=2.2)
ax1.fill_between(X_nm, 0, evs_s, color=light_teal, alpha=0.6)
ax1.scatter([15.0], [10.0], color=brown, s=36, zorder=4)
ax1.annotate(r"Min $10\,\mu\mathrm{eV}$", (15.0, 10.0), xytext=(15.4, 5.2),
             arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.1}, color=brown, fontsize=8.6)
ax1.set(xlabel="Dot position $X$ (nm)", ylabel=r"$E_{\mathrm{VS}}$ ($\mu$eV)", ylim=(0, 16), xlim=(10, 20))
ax1.set_title("(a) Instantaneous gap", loc="left", fontsize=10, weight="bold")

# Off-diagonal rotation energy |V| = hbar |phidot| / 2 for T=0.1 ns and T=1.0 ns
for T, col, ls, lbl in [(0.1, brown, "-", r"$T=0.1$ ns"), (0.5, navy, "--", r"$T=0.5$ ns"), (1.0, teal, ":", r"$T=1.0$ ns")]:
    V_arr = HBAR * (dphi_ds_arr / T) / 2.0
    ax2.plot(X_nm, V_arr, color=col, ls=ls, lw=2.0, label=lbl)
ax2.set(xlabel="Dot position $X$ (nm)", ylabel=r"Rotation coupling $|V|$ ($\mu$eV)", xlim=(10, 20), ylim=(0, 7.5))
ax2.legend(frameon=False, fontsize=8.3, loc="upper right")
ax2.set_title(r"(b) Coupling $|V| = \hbar|\dot\phi_v|/2$", loc="left", fontsize=10, weight="bold")

for T, col, ls, lbl in [(0.1, brown, "-", r"$T=0.1$ ns"), (0.5, navy, "--", r"$T=0.5$ ns"), (1.0, teal, ":", r"$T=1.0$ ns")]:
    eta_arr = HBAR * (dphi_ds_arr / T) / (2.0 * evs_s)
    ax3.plot(X_nm, eta_arr, color=col, ls=ls, lw=2.0, label=lbl)
ax3.text(10.3, 0.72, r"Peak $\eta_v=0.66$", color=brown, fontsize=8.5, weight="bold")
ax3.set(xlabel="Dot position $X$ (nm)", ylabel=r"Adiabaticity $\eta_v = |V|/E_{\mathrm{VS}}$", xlim=(10, 20), ylim=(0, 0.85))
ax3.set_title(r"(c) Local ratio $\eta_v(X)$", loc="left", fontsize=10, weight="bold")

fig.savefig(out / "rotating-frame-terms.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 9.3 (UPGRADED): Final excitation P_e(T) + Time evolution |c_e(X)|^2
# =========================================================
delta_10nm = lambda s: (5.0 - 10.0 * s) + 5.0j
durations = np.geomspace(0.02, 10.0, 150)
probs = [solve_valley(delta_10nm, T, "fixed", n_eval=2)[0] for T in durations]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.05), layout="constrained")
ax1.semilogx(durations, probs, color=brown, lw=2.2, label="Changing coupling phase")
ax1.axhline(0.0, color=teal, ls="--", lw=1.9, label="Fixed coupling phase (exact 0)")
ax1.axhline(0.5, color=gray, ls=":", lw=1.2, label=r"Sudden limit ($\sin^2 45^\circ = 0.5$)")
for T_mark in [0.1, 1.0]:
    pm = solve_valley(delta_10nm, T_mark, "fixed", n_eval=2)[0]
    ax1.scatter([T_mark], [pm], color=navy, s=30, zorder=5)
ax1.set(xlabel="Passage time $T$ across 10 nm (ns)", ylabel=r"Final excitation $P_e$", ylim=(-0.03, 0.56))
ax1.legend(frameon=False, fontsize=8.3, loc="center right")
ax1.set_title("(a) Final excitation vs passage time", loc="left", fontsize=10, weight="bold")

for T_val, col, ls, lbl in [(0.1, brown, "-", r"$T=0.1$ ns ($P_e=0.411$)"),
                             (0.25, navy, "--", r"$T=0.25$ ns ($P_e=0.125$)"),
                             (1.0, teal, ":", r"$T=1.0$ ns ($P_e=0.0013$)")]:
    p_fin, s_ev, pe_t = solve_valley(delta_10nm, T_val, "fixed", n_eval=300)
    lbl_exact = rf"$T={T_val:g}$ ns ($P_e={p_fin:.3f}$)" if p_fin > 0.01 else rf"$T={T_val:g}$ ns ($P_e={p_fin:.4f}$)"
    ax2.plot(10.0 + 10.0 * s_ev, pe_t, color=col, ls=ls, lw=2.0, label=lbl_exact)
ax2.set(xlabel="Dot position $X$ (nm)", ylabel=r"Instantaneous $|c_e(X)|^2$", xlim=(10, 20), ylim=(-0.02, 0.48))
ax2.legend(frameon=False, fontsize=8.3, loc="upper left")
ax2.set_title("(b) Population buildup during shuttle", loc="left", fontsize=10, weight="bold")

fig.savefig(out / "excitation.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 9.4 (NEW): Double-counting trap & frame equivalence verification
# =========================================================
durs_dc = np.geomspace(0.03, 3.0, 75)
p_fix = [solve_valley(delta_10nm, T, "fixed", n_eval=2)[0] for T in durs_dc]
p_mov = [solve_valley(delta_10nm, T, "moving", n_eval=2)[0] for T in durs_dc]
p_nonac = [solve_valley(delta_10nm, T, "moving_no_nac", n_eval=2)[0] for T in durs_dc]
p_dbl = [solve_valley(delta_10nm, T, "fixed_double", n_eval=2)[0] for T in durs_dc]
assert np.max(np.abs(np.asarray(p_fix) - p_mov)) < 1e-8
print("Frame agreement on sampled times:", np.max(np.abs(np.asarray(p_fix) - p_mov)))
print("Repeated frame term at 0.1 ns:", solve_valley(delta_10nm, 0.1, "fixed_double", n_eval=2)[0])

fig, ax = plt.subplots(figsize=(8.2, 3.05), layout="constrained")
ax.semilogx(durs_dc, p_fix, color=teal, lw=3.2, label=r"Fixed basis ($H_v$)")
ax.semilogx(durs_dc, p_mov, color="#f0c808", ls="--", lw=1.8, label=r"Moving eigenbasis: same evolution")
ax.semilogx(durs_dc, p_dbl, color=brown, ls="-.", lw=2.0, label=r"Incorrect: frame term mapped back and added to $H_v$")
ax.semilogx(durs_dc, p_nonac, color=gray, ls=":", lw=2.0, label=r"Incorrect: moving eigenbasis without frame term")
ax.set(xlabel="Passage time $T$ across 10 nm (ns)", ylabel=r"Final excitation $P_e$", ylim=(-0.04, 1.02))
ax.legend(frameon=False, fontsize=8.6, loc="upper right")
ax.set_title("Numerical check: Frame equivalence vs Double-counting error", loc="left", fontsize=10.5, weight="bold")
fig.savefig(out / "double-counting-trap.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 9.5 (NEW): Lima & Burkard (2025) demo — 3 paths, IDENTICAL E_VS(s)
# =========================================================
rho_fn = lambda s: np.sqrt((4.0 - 8.0 * s) ** 2 + 1.0)
phi2_fn = lambda s: np.angle((4.0 - 8.0 * s) + 1.0j)
path1 = lambda s: rho_fn(s) + 0j
path2 = lambda s: (4.0 - 8.0 * s) + 1.0j
path3 = lambda s: rho_fn(s) * np.exp(1j * (2.0 * (phi2_fn(s) - phi2_fn(0.0))))

s_grid = np.linspace(0, 1, 300)
z1 = np.array([path1(t) for t in s_grid])
z2 = np.array([path2(t) for t in s_grid])
z3 = np.array([path3(t) for t in s_grid])

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(10.6, 3.05), layout="constrained")
ax1.axhline(0, color="#c8d3da", lw=0.8)
ax1.axvline(0, color="#c8d3da", lw=0.8)
ax1.scatter([0], [0], color=navy, marker="x", s=45, zorder=5)
ax1.plot(z1.real, z1.imag, color=teal, lw=2.2, ls="--", label=r"Path 1 ($\Delta\phi=0^\circ$)")
ax1.plot(z2.real, z2.imag, color=brown, lw=2.2, label=r"Path 2 ($\Delta\phi=152^\circ$)")
ax1.plot(z3.real, z3.imag, color=navy, lw=2.0, ls="-.", label=r"Path 3 ($\Delta\phi=304^\circ$)")
ax1.set(xlabel=r"$\operatorname{Re}\Delta$ ($\mu$eV)", ylabel=r"$\operatorname{Im}\Delta$ ($\mu$eV)",
        xlim=(-4.6, 4.8), ylim=(-4.2, 3.6))
ax1.set_aspect("equal")
ax1.legend(frameon=False, fontsize=7.8, loc="lower left")
ax1.set_title("(a) Three complex paths", loc="left", fontsize=10, weight="bold")

ax2.plot(s_grid, 2 * np.abs(z2), color=brown, lw=3.0, label="All 3 paths identical")
ax2.plot(s_grid, 2 * np.abs(z1), color=teal, ls="--", lw=1.8)
ax2.plot(s_grid, 2 * np.abs(z3), color=navy, ls=":", lw=1.8)
ax2.set(xlabel="Normalized progress $s = t/T$", ylabel=r"$E_{\mathrm{VS}}(s)$ ($\mu$eV)", ylim=(0, 9.2))
ax2.legend(frameon=False, fontsize=8.4, loc="upper center")
ax2.set_title(r"(b) Identical $E_{\mathrm{VS}}(s)$", loc="left", fontsize=10, weight="bold")

durs_lb = np.geomspace(0.02, 10.0, 105)
p_lb1 = [0.0 for _ in durs_lb]
p_lb2 = [solve_valley(path2, T, "fixed", n_eval=2)[0] for T in durs_lb]
p_lb3 = [solve_valley(path3, T, "fixed", n_eval=2)[0] for T in durs_lb]
ax3.semilogx(durs_lb, p_lb1, color=teal, ls="--", lw=2.0, label="Path 1 (fixed)")
ax3.semilogx(durs_lb, p_lb2, color=brown, lw=2.2, label="Path 2 (152°)")
ax3.semilogx(durs_lb, p_lb3, color=navy, ls="-.", lw=2.1, label="Path 3 (304°)")
ax3.set(xlabel="Passage time $T$ (ns)", ylabel=r"Final excitation $P_e$", ylim=(-0.04, 1.02))
ax3.legend(frameon=False, fontsize=8.0, loc="upper right")
ax3.set_title("(c) Final excitation $P_e(T)$", loc="left", fontsize=10, weight="bold")

fig.savefig(out / "lima-burkard-demo.png", dpi=230)
plt.close(fig)

print("Chapter 9 figures generated successfully!")
