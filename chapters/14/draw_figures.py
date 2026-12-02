from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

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
T_TOT = 1.2          # ns
EZ = 12.0            # ueV
KAPPA = 0.10         # ueV
M_COUP = 0.30        # ueV
X_RES = np.sqrt(11.0)


def save(fig, filename):
    fig.savefig(OUT / filename, dpi=240)
    plt.close(fig)


# =========================================================
# Core 4-level forward simulation solver (fixed & moving basis)
# =========================================================
def delta_int(x):
    return -x + 5.0j  # ueV (x in nm)


def U_valley(x):
    phi = np.angle(delta_int(x))
    em = np.exp(-1j * phi)
    return np.array([[1.0, 1.0], [em, -em]], dtype=complex) / np.sqrt(2.0)


def U_full(x):
    return np.kron(np.eye(2, dtype=complex), U_valley(x))


def product_hamiltonian(evs, kappa, M, ez):
    return np.array([
        [0.5 * (ez + evs) + kappa, 0.0, 0.0, 0.0],
        [0.0, 0.5 * (ez - evs) - kappa, M, 0.0],
        [0.0, np.conj(M), -0.5 * (ez - evs) - kappa, 0.0],
        [0.0, 0.0, 0.0, -0.5 * (ez + evs) + kappa],
    ], dtype=complex)


def H_prod(x, kappa=KAPPA, M=M_COUP, ez=EZ):
    return product_hamiltonian(2.0 * abs(delta_int(x)), kappa, M, ez)


def H4_fixed(x, kappa=KAPPA, M=M_COUP, ez=EZ):
    U = U_full(x)
    return U @ H_prod(x, kappa=kappa, M=M, ez=ez) @ U.conj().T


def x_of_t(t, xi_x=0.0):
    return -5.0 + 10.0 * (t / T_TOT) + xi_x


def evolve_fixed(xi_x=0.0, kappa=KAPPA, M=M_COUP, ez=EZ, rtol=1e-11, atol=1e-12, t_eval=None):
    x0 = x_of_t(0.0, xi_x)
    U0 = U_full(x0)
    y0 = np.concatenate([U0[:, 1], U0[:, 3]])
    def rhs(t, y):
        H = H4_fixed(x_of_t(t, xi_x), kappa=kappa, M=M, ez=ez)
        return np.concatenate([-1j * (H @ y[:4]) / HBAR, -1j * (H @ y[4:]) / HBAR])
    sol = solve_ivp(rhs, (0.0, T_TOT), y0, method="DOP853", rtol=rtol, atol=atol, t_eval=t_eval)
    assert sol.success
    return sol


def evolve_moving(xi_x=0.0, kappa=KAPPA, M=M_COUP, ez=EZ, rtol=1e-11, atol=1e-12):
    y0 = np.array([0, 1, 0, 0, 0, 0, 0, 1], dtype=complex)
    v = 10.0 / T_TOT
    ddot = -v + 0j
    frame_mat = np.kron(np.eye(2, dtype=complex), np.array([[1.0, -1.0], [-1.0, 1.0]], dtype=complex))
    def rhs(t, y):
        x = x_of_t(t, xi_x)
        d = delta_int(x)
        phi_dot = np.imag(np.conj(d) * ddot) / (abs(d) ** 2)
        H_eff = H_prod(x, kappa=kappa, M=M, ez=ez) - 0.5 * HBAR * phi_dot * frame_mat
        return np.concatenate([-1j * (H_eff @ y[:4]) / HBAR, -1j * (H_eff @ y[4:]) / HBAR])
    sol = solve_ivp(rhs, (0.0, T_TOT), y0, method="DOP853", rtol=rtol, atol=atol)
    assert sol.success
    return sol


def evolve_midpoint(n_steps, xi_x=0.0, kappa=KAPPA, M=M_COUP, ez=EZ):
    x0 = x_of_t(0.0, xi_x)
    U0 = U_full(x0)
    M_cols = np.column_stack([U0[:, 1], U0[:, 3]])
    dt = T_TOT / n_steps
    for j in range(n_steps):
        tm = (j + 0.5) * dt
        Hm = H4_fixed(x_of_t(tm, xi_x), kappa=kappa, M=M, ez=ez)
        M_cols = expm(-1j * Hm * dt / HBAR) @ M_cols
    return M_cols


INPUTS_6 = [
    np.array([1, 1], dtype=complex) / np.sqrt(2),
    np.array([1, -1], dtype=complex) / np.sqrt(2),
    np.array([1, 1j], dtype=complex) / np.sqrt(2),
    np.array([1, -1j], dtype=complex) / np.sqrt(2),
    np.array([1, 0], dtype=complex),
    np.array([0, 1], dtype=complex),
]
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)


def observables_from_cols(cols_fixed, xf, ez=EZ):
    c_prod = U_full(xf).conj().T @ cols_fixed
    c_up = c_prod[:, 0]
    Pe = abs(c_up[0]) ** 2 + abs(c_up[2]) ** 2
    Pdn = abs(c_up[2]) ** 2 + abs(c_up[3]) ** 2
    Pdn_e = abs(c_up[2]) ** 2

    th_z = ez * T_TOT / HBAR
    Rz_inv = np.diag([np.exp(0.5j * th_z), np.exp(-0.5j * th_z)])

    rhos = []
    for chi in INPUTS_6:
        mat = (c_prod @ chi).reshape(2, 2)
        rhos.append(mat @ mat.conj().T)

    C_xy = 2.0 * abs(rhos[0][1, 0])
    F_avg = np.mean([np.real(c.conj() @ r @ c) for c, r in zip(INPUTS_6, rhos)])
    F_cal = np.mean([np.real(c.conj() @ (Rz_inv @ r @ Rz_inv.conj().T) @ c) for c, r in zip(INPUTS_6, rhos)])
    rho_px_cal = Rz_inv @ rhos[0] @ Rz_inv.conj().T
    rx_cal = np.real(np.trace(rho_px_cal @ SX))
    ry_cal = np.real(np.trace(rho_px_cal @ SY))
    return {
        "Pe": Pe, "Pdn": Pdn, "Pdn_e": Pdn_e, "C_xy": C_xy,
        "F_avg": F_avg, "F_cal": F_cal, "rx_cal": rx_cal, "ry_cal": ry_cal,
        "rhos": rhos,
    }


def noise_average(sigma_X, n_gh=24):
    if sigma_X == 0.0:
        sol = evolve_fixed()
        return observables_from_cols(np.column_stack([sol.y[:4, -1], sol.y[4:, -1]]), x_of_t(T_TOT))
    pts, wts = np.polynomial.hermite.hermgauss(n_gh)
    wts = wts / np.sqrt(np.pi)
    xis = np.sqrt(2.0) * sigma_X * pts
    th_z = EZ * T_TOT / HBAR
    Rz_inv = np.diag([np.exp(0.5j * th_z), np.exp(-0.5j * th_z)])
    Pe_avg = Pdn_avg = Pdn_e_avg = 0.0
    rhos_avg = [np.zeros((2, 2), dtype=complex) for _ in range(6)]
    for w, xi in zip(wts, xis):
        sol = evolve_fixed(xi_x=xi, rtol=1e-10, atol=1e-11)
        o = observables_from_cols(np.column_stack([sol.y[:4, -1], sol.y[4:, -1]]), x_of_t(T_TOT, xi))
        Pe_avg += w * o["Pe"]
        Pdn_avg += w * o["Pdn"]
        Pdn_e_avg += w * o["Pdn_e"]
        for i in range(6):
            rhos_avg[i] += w * o["rhos"][i]
    C_xy = 2.0 * abs(rhos_avg[0][1, 0])
    F_avg = np.mean([np.real(c.conj() @ r @ c) for c, r in zip(INPUTS_6, rhos_avg)])
    F_cal = np.mean([np.real(c.conj() @ (Rz_inv @ r @ Rz_inv.conj().T) @ c) for c, r in zip(INPUTS_6, rhos_avg)])
    rho_px_cal = Rz_inv @ rhos_avg[0] @ Rz_inv.conj().T
    return {
        "Pe": Pe_avg, "Pdn": Pdn_avg, "Pdn_e": Pdn_e_avg, "C_xy": C_xy,
        "F_avg": F_avg, "F_cal": F_cal,
        "rx_cal": np.real(np.trace(rho_px_cal @ SX)),
        "ry_cal": np.real(np.trace(rho_px_cal @ SY)),
    }


# =========================================================
# Fig 14.1: Complex intervalley coupling path + Two resonance locations
# =========================================================
def fig_path_and_resonances():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.05), layout="constrained")

    xs = np.linspace(-5.0, 5.0, 401)
    d = delta_int(xs)

    ax1.plot(d.real, d.imag, color=TEAL, lw=2.4)
    ax1.annotate("", (-0.9, 5.0), (0.9, 5.0), arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 2.2})
    ax1.scatter([X_RES, -X_RES], [5.0, 5.0], color=RUST, s=46, zorder=5, label=r"Resonances ($E_{\mathrm{VS}}=E_Z$)")
    ax1.scatter([0.0], [0.0], color=NAVY, marker="x", s=40, zorder=4)
    ax1.annotate(r"Start ($X=-5$ nm)", (5.0, 5.0), xytext=(2.2, 6.2),
                 arrowprops={"arrowstyle": "->", "color": GRAY, "lw": 1.0}, fontsize=8.3, color=GRAY)
    ax1.annotate(r"End ($X=+5$ nm)", (-5.0, 5.0), xytext=(-4.8, 6.2),
                 arrowprops={"arrowstyle": "->", "color": GRAY, "lw": 1.0}, fontsize=8.3, color=GRAY)
    ax1.text(0.25, 0.35, "Origin (0, 0)", fontsize=8.1, color=GRAY)
    ax1.set(xlabel=r"$\operatorname{Re}\,\Delta_{\mathrm{int}}$ ($\mu$eV)",
            ylabel=r"$\operatorname{Im}\,\Delta_{\mathrm{int}}$ ($\mu$eV)",
            xlim=(-5.8, 5.8), ylim=(-0.4, 7.2))
    ax1.legend(frameon=False, fontsize=8.3, loc="lower right")
    ax1.set_title("(a) Complex intervalley coupling path", loc="left", fontsize=9.8, weight="bold")

    evs = 2.0 * np.abs(d)
    ax2.plot(xs, evs, color=TEAL, lw=2.3, label=r"$E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}|$")
    ax2.axhline(EZ, color=RUST, ls="--", lw=1.9, label=r"$E_Z = 12\,\mu\mathrm{eV}$")
    ax2.fill_between(xs, evs, EZ, where=(evs < EZ), color=LIGHT_TEAL, alpha=0.6)
    ax2.scatter([-X_RES, X_RES], [EZ, EZ], color=RUST, s=44, zorder=5)
    ax2.annotate(r"$X_- \simeq -3.32$ nm", (-X_RES, EZ), xytext=(-3.9, 13.85),
                 arrowprops={"arrowstyle": "->", "color": NAVY, "lw": 1.0}, fontsize=8.2, color=NAVY)
    ax2.annotate(r"$X_+ \simeq +3.32$ nm", (X_RES, EZ), xytext=(0.9, 13.85),
                 arrowprops={"arrowstyle": "->", "color": NAVY, "lw": 1.0}, fontsize=8.2, color=NAVY)
    ax2.set(xlabel="Position $X$ (nm)", ylabel=r"Energy gap ($\mu$eV)", xlim=(-5.2, 5.2), ylim=(9.4, 15.0))
    ax2.legend(frameon=False, fontsize=8.3, loc="lower right")
    ax2.set_title("(b) Two spin–valley resonances along 10 nm", loc="left", fontsize=9.8, weight="bold")
    save(fig, "path-and-resonances.png")


# =========================================================
# Fig 14.2: Instantaneous populations + Midpoint O(dt^2) convergence
# =========================================================
OBSERVABLES = ("Pe", "Pdn", "Pdn_e", "C_xy", "F_avg", "F_cal")
STEP_COUNTS = (40, 80, 160, 320)
COUPLING_CASES = (
    ("Decoupled", 0.0, 0.0),
    ("Longitudinal only", 0.10, 0.0),
    ("Flip-flop only", 0.0, 0.30),
    ("Full baseline", 0.10, 0.30),
)


def final_columns(solution):
    return np.column_stack([solution.y[:4, -1], solution.y[4:, -1]])


def midpoint_errors(reference, counts):
    errors = []
    for n in counts:
        midpoint = observables_from_cols(evolve_midpoint(n), x_of_t(T_TOT))
        errors.append(max(abs(midpoint[key] - reference[key]) for key in OBSERVABLES))
    return np.array(errors)


def fig_populations_and_convergence(obs_base):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.05), layout="constrained")

    ts = np.linspace(0.0, T_TOT, 300)
    sol = evolve_fixed(t_eval=ts)
    pe_t, pdn_t, pdne_t = [], [], []
    for k, t in enumerate(ts):
        c_prod = U_full(x_of_t(t)).conj().T @ sol.y[:4, k]
        pe_t.append(abs(c_prod[0]) ** 2 + abs(c_prod[2]) ** 2)
        pdn_t.append(abs(c_prod[2]) ** 2 + abs(c_prod[3]) ** 2)
        pdne_t.append(abs(c_prod[2]) ** 2)

    t_res_m = T_TOT * (5.0 - X_RES) / 10.0
    t_res_p = T_TOT * (5.0 + X_RES) / 10.0
    ax1.axvline(t_res_m, color=GRAY, ls=":", lw=1.0)
    ax1.axvline(t_res_p, color=GRAY, ls=":", lw=1.0)
    ax1.text(t_res_m + 0.02, 0.085, r"$t_-$", fontsize=8.5, color=GRAY)
    ax1.text(t_res_p + 0.02, 0.085, r"$t_+$", fontsize=8.5, color=GRAY)
    ax1.plot(ts, pe_t, color=TEAL, lw=2.3, label=r"$P_e$ (valley exc.)")
    ax1.plot(ts, pdn_t, color=RUST, ls="--", lw=2.0, label=r"$P_\downarrow$ (spin flip)")
    ax1.plot(ts, pdne_t, color=NAVY, ls=":", lw=2.0, label=r"$P_{\downarrow,e}$ (flip-flop)")
    ax1.set(xlabel="Time $t$ (ns)", ylabel="Probability", xlim=(0, T_TOT), ylim=(-0.008, 0.205))
    ax1.legend(frameon=False, fontsize=8.3, loc="upper left")
    ax1.set_title(r"(a) Populations along shuttle (input $|\uparrow, g\rangle$)", loc="left", fontsize=9.8, weight="bold")

    dts = T_TOT / np.array(STEP_COUNTS)
    errs = midpoint_errors(obs_base, STEP_COUNTS)

    ax2.loglog(dts, errs, "o-", color=TEAL, lw=2.2, ms=6, label="Midpoint unitary propagation")
    ref_line = errs[-1] * (dts / dts[-1]) ** 2
    ax2.loglog(dts, ref_line, color=GRAY, ls="--", lw=1.6, label=r"Reference slope $\propto \Delta t^2$")
    ax2.set(xlabel=r"Time step $\Delta t$ (ns)", ylabel="Max observable difference",
            ylim=(1.5e-6, 4e-4))
    ax2.legend(frameon=False, fontsize=8.3, loc="upper left")
    ax2.set_title("(b) Second-order convergence check", loc="left", fontsize=9.8, weight="bold")
    save(fig, "populations-and-convergence.png")


# =========================================================
# Fig 14.3 (NEW): 4-case control ablation (Stage 3 & 4 unit tests)
# =========================================================
def fig_ablation_comparison():
    res = [observables_from_cols(final_columns(evolve_fixed(kappa=k, M=m)), x_of_t(T_TOT))
           for _, k, m in COUPLING_CASES]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.15), layout="constrained")
    x = np.arange(4)
    w = 0.25
    lbls = [f"{label}\n" + rf"($M={m:.2f},\,\kappa={k:.2f}$)" for label, k, m in COUPLING_CASES]

    ax1.bar(x - w, [r["Pe"] for r in res], w, color=TEAL, label=r"$P_e$")
    ax1.bar(x, [r["Pdn"] for r in res], w, color=RUST, label=r"$P_\downarrow$")
    ax1.bar(x + w, [r["Pdn_e"] for r in res], w, color=NAVY, label=r"$P_{\downarrow,e}$")
    ax1.set(xticks=x, xticklabels=lbls, ylabel="Final probability", ylim=(0, 0.24))
    ax1.tick_params(axis="x", labelsize=8.1)
    ax1.legend(frameon=False, fontsize=8.4, loc="upper left")
    ax1.set_title("(a) Populations: only $M\\neq 0$ flips spin", loc="left", fontsize=9.8, weight="bold")

    w2 = 0.32
    ax2.bar(x - w2 / 2, [r["C_xy"] for r in res], w2, color=TEAL, label=r"$C_{xy}$")
    ax2.bar(x + w2 / 2, [r["F_cal"] for r in res], w2, color=RUST, label=r"Zeeman-corrected $F_{\mathrm{cal}}$")
    for idx, r in enumerate(res):
        ax2.text(idx - w2 / 2, r["C_xy"] + 0.005, f"{r['C_xy']:.3f}", ha="center", va="bottom", fontsize=7.5, color=TEAL, weight="bold")
        ax2.text(idx + w2 / 2, r["F_cal"] + 0.005, f"{r['F_cal']:.3f}", ha="center", va="bottom", fontsize=7.5, color=RUST, weight="bold")
    ax2.set(xticks=x, xticklabels=lbls, ylabel="Spin metric (zoomed)", ylim=(0.86, 1.078))
    ax2.tick_params(axis="x", labelsize=8.1)
    ax2.legend(frameon=False, fontsize=8.3, loc="upper right")
    ax2.set_title(r"(b) Spin metrics ($\kappa$ shifts bare Zeeman phase)", loc="left", fontsize=9.8, weight="bold")
    save(fig, "ablation-comparison.png")


# =========================================================
# Fig 14.4: Position noise averaging (individual offsets vs ensemble density matrix)
# =========================================================
def fig_noise_averaging():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.05), layout="constrained")

    # (a) Individual position offsets around sigma_X = 0.50 nm
    offsets = np.linspace(-1.0, 1.0, 9)
    rxs, rys = [], []
    for xi in offsets:
        sol = evolve_fixed(xi_x=xi, rtol=1e-10, atol=1e-11)
        o = observables_from_cols(np.column_stack([sol.y[:4, -1], sol.y[4:, -1]]), x_of_t(T_TOT, xi))
        rxs.append(o["rx_cal"])
        rys.append(o["ry_cal"])
    o_mean = noise_average(0.50, 24)

    ax1.scatter(rxs, rys, facecolors="none", edgecolors=GRAY, s=40, lw=1.4, label=r"Individual offsets ($\xi_X\in[-1,1]$ nm)")
    ax1.scatter([o_mean["rx_cal"]], [o_mean["ry_cal"]], color=RUST, marker="x", s=64, lw=2.2, zorder=5,
                label=r"Gaussian mean $\bar\rho_s$ ($\sigma_X=0.5$ nm)")
    ax1.set(xlabel=r"$r_x$ (after $R_z$ correction)", ylabel=r"$r_y$ (after $R_z$ correction)")
    ax1.legend(frameon=False, fontsize=8.1, loc="lower right")
    ax1.set_title("(a) Spin vectors after Zeeman correction", loc="left", fontsize=9.8, weight="bold")

    # (b) C_xy and corrected F_avg vs sigma_X
    sigmas = np.linspace(0.0, 1.0, 15)
    c_vals, f_vals = [], []
    for s in sigmas:
        o = noise_average(s, 16)
        c_vals.append(o["C_xy"])
        f_vals.append(o["F_cal"])
    ax2.plot(sigmas, c_vals, color=TEAL, lw=2.3, label=r"Ensemble $C_{xy} = 2|(\bar\rho_s)_{\downarrow\uparrow}|$")
    ax2.plot(sigmas, f_vals, color=RUST, ls="--", lw=2.2, label=r"Corrected $F_{\mathrm{cal}}$")
    ax2.set(xlabel=r"Position spread $\sigma_X$ (nm)", ylabel="Final spin observable",
            xlim=(0, 1.0), ylim=(0.88, 0.95))
    ax2.legend(frameon=False, fontsize=8.3, loc="upper right")
    ax2.set_title("(b) Averaging quasistatic position noise", loc="left", fontsize=9.8, weight="bold")
    save(fig, "noise-averaging.png")


# =========================================================
# Fig 14.5 (NEW): 5-stage forward simulation validation roadmap
# =========================================================
def fig_validation_roadmap():
    fig, ax = plt.subplots(figsize=(11.0, 3.65), layout="constrained")
    ax.set(xlim=(0, 13.8), ylim=(0, 5.2))
    ax.axis("off")

    stages = [
        (0.15, LIGHT_TEAL, TEAL, "Stage 1\nStatic 2-Level",
         "• " + r"$E_{\mathrm{VS}} = 2|\Delta|$" + "\n• Fixed " + r"$\phi_v$" + ":\n  " + r"$P_e < 10^{-12}$",
         "Basis & solver\nsanity check"),
        (2.88, "#e9f5f6", "#167a82", "Stage 2\nRotating Valley",
         "• Finite path\n  " + r"$P_e$ (Ch. 9)" + "\n• LZ limit vs\n  boundary",
         "Nonadiabatic\ndynamics check"),
        (5.61, "#edf2f7", NAVY, "Stage 3\n4-Level Block",
         "• " + r"$\kappa$ only $\Rightarrow P_\downarrow=0$" + "\n• " + r"$M\neq 0 \Rightarrow 2|M|$" + "\n• Fixed = Moving",
         "Resonance &\nframe check"),
        (8.34, LIGHT_RUST, RUST, "Stage 4\nObservables",
         "• " + r"$P_e,\,P_\downarrow,\,C_{xy}$" + "\n• 6-axis " + r"$F_{\mathrm{avg}}$" + "\n• Decoupled: " + r"$F_{\mathrm{cal}}=1$",
         "Readout & Z\ncalibration"),
        (11.07, LIGHT_GRAY, GRAY, "Stage 5\nNoise & Device",
         "• Average " + r"$\bar\rho_s$" + "\n• Quadrature\n• Map " + r"$H_{\mathrm{sv}}^{\mathrm{proj}}$",
         "Convergence " + r"$\neq$" + "\nmodel proof"),
    ]

    bw = 2.48
    for x0, bg, ec, title, body, foot in stages:
        ax.add_patch(FancyBboxPatch((x0, 0.55), bw, 4.10, boxstyle="round,pad=0.07,rounding_size=0.24",
                                    facecolor=bg, edgecolor=ec, lw=1.5))
        ax.text(x0 + bw / 2.0, 4.22, title, ha="center", va="center", fontsize=8.8, weight="bold", color=ec)
        ax.plot([x0 + 0.16, x0 + bw - 0.16], [3.78, 3.78], color=ec, lw=0.8, alpha=0.5)
        ax.text(x0 + 0.15, 2.52, body, ha="left", va="center", fontsize=8.2, color=NAVY, linespacing=1.45)
        ax.text(x0 + bw / 2.0, 0.98, foot, ha="center", va="center", fontsize=7.8, color=ec, style="italic")

    for x_arr in [2.66, 5.39, 8.12, 10.85]:
        ax.annotate("", (x_arr + 0.21, 2.60), (x_arr - 0.01, 2.60),
                    arrowprops={"arrowstyle": "->", "color": GRAY, "lw": 1.6})

    ax.text(6.90, 4.95, "Five-Stage Validation Roadmap for Four-Level Shuttling Simulators",
            ha="center", va="center", fontsize=10.5, weight="bold", color=NAVY)
    ax.text(6.90, 0.18,
            "Principle: Validate Stages 1–4 against analytical & limiting cases BEFORE adding disorder ensembles, charge noise, or device optimization.",
            ha="center", va="center", fontsize=8.5, color=RUST, weight="bold")
    save(fig, "validation-roadmap.png")


def benchmark_state(matrix, initial, start, end):
    solution = solve_ivp(
        lambda t, state: -1j * (matrix(t) @ state) / HBAR,
        (start, end), np.asarray(initial, dtype=complex),
        method="DOP853", rtol=2e-11, atol=2e-12,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution.y[:, -1]


def validate_limiting_cases():
    def valley_block(d):
        return np.array([[0, d], [np.conj(d), 0]])

    np.testing.assert_allclose(np.linalg.eigvalsh(valley_block(5j)), [-5, 5])
    fixed_phase = np.exp(1j * np.pi / 4)
    modes = np.linalg.eigh(valley_block(fixed_phase))[1]
    g, e = modes[:, 0], modes[:, 1]
    state = benchmark_state(
        lambda t: valley_block((50 - 45 * np.sin(np.pi * t / T_TOT)) * fixed_phase),
        g, 0, T_TOT,
    )
    p_static = abs(np.vdot(e, state))**2
    assert p_static < 1e-12

    duration = 2.0

    def line(t):
        return valley_block(5 - 10 * t / duration + 5j)

    g_start = np.linalg.eigh(line(0))[1][:, 0]
    e_end = np.linalg.eigh(line(duration))[1][:, 1]
    state = benchmark_state(line, g_start, 0, duration)
    p_finite = abs(np.vdot(e_end, state))**2
    assert abs(p_finite - 0.0005301942) < 1e-9

    slope, off_diagonal, half_duration = 5.0, 1.0, 35.0

    def crossing(t):
        return np.array([[slope * t / 2, off_diagonal], [off_diagonal, -slope * t / 2]])

    state = benchmark_state(crossing, [1, 0], -half_duration, half_duration)
    p_lz_finite = abs(state[0])**2
    p_lz_infinite = np.exp(-2 * np.pi * off_diagonal**2 / (HBAR * slope))
    assert abs(p_lz_finite - 0.1547545) < 1e-6

    def pocket_gap(t):
        return 5 + 65 * ((t - 50) / 50)**2

    def pocket_qubit(t):
        detuning = 30 - pocket_gap(t)
        return np.array([[detuning / 2, 0.2], [0.2, -detuning / 2]])

    full = benchmark_state(lambda t: product_hamiltonian(pocket_gap(t), 0, 0.2, 30),
                           [0, 1, 0, 0], 0, 100)
    reduced = benchmark_state(pocket_qubit, [1, 0], 0, 100)
    np.testing.assert_allclose(full[[1, 2]], reduced, atol=1e-8, rtol=0)
    np.testing.assert_allclose(full[[0, 3]], 0, atol=1e-13)
    p_double = abs(full[2])**2
    assert abs(p_double - 0.4169573) < 1e-6
    near_resonance = H_prod(X_RES)[1:3, 1:3]
    np.testing.assert_allclose(np.diff(np.linalg.eigvalsh(near_resonance)), [2 * M_COUP])
    print(f"Fixed-phase check: P_e={p_static:.2e}; finite valley path: P_e={p_finite:.9e}")
    print(f"Linear crossing: finite={p_lz_finite:.7f}, infinite LZ={p_lz_infinite:.7f}")
    print(f"Chapter 12 double passage: P_B={p_double:.7f}")


def run_validation():
    validate_limiting_cases()
    xf = x_of_t(T_TOT)
    cols_fixed = final_columns(evolve_fixed())
    cols_moving = U_full(xf) @ final_columns(evolve_moving())
    frame_error = np.max(np.abs(cols_fixed - cols_moving))
    gram_error = np.max(np.abs(cols_fixed.conj().T @ cols_fixed - np.eye(2)))
    assert frame_error < 3e-11 and gram_error < 3e-11
    print(f"Final frame difference: {frame_error:.2e}; Gram matrix error: {gram_error:.2e}")

    baseline = observables_from_cols(cols_fixed, xf)
    print(", ".join(OBSERVABLES))
    for label, kappa, coupling in COUPLING_CASES:
        result = observables_from_cols(final_columns(evolve_fixed(kappa=kappa, M=coupling)), xf)
        print(label + ": " + ", ".join(f"{result[key]:.8f}" for key in OBSERVABLES))
        if coupling == 0:
            assert result["Pdn"] < 1e-12 and result["Pdn_e"] < 1e-12

    counts = STEP_COUNTS + (559, 560, 562, 640)
    errors = midpoint_errors(baseline, counts)
    np.testing.assert_allclose(errors[:3] / errors[1:4], 4, rtol=0.01)
    print("Midpoint errors: " + ", ".join(f"N={n}: {e:.8e}" for n, e in zip(counts, errors)))

    mean_16 = noise_average(0.5, 16)
    mean_24 = noise_average(0.5, 24)
    quadrature_difference = max(abs(mean_24[key] - mean_16[key]) for key in OBSERVABLES)
    assert quadrature_difference < 1e-10
    print("Gaussian average: " + ", ".join(f"{mean_24[key]:.8f}" for key in OBSERVABLES))
    print(f"Quadrature sensitivity (16 vs 24 points): {quadrature_difference:.2e}")
    return baseline


if __name__ == "__main__":
    obs_base = run_validation()
    fig_path_and_resonances()
    fig_populations_and_convergence(obs_base)
    fig_ablation_comparison()
    fig_noise_averaging()
    fig_validation_roadmap()
    print("Generated five Chapter 14 figures.")
