"""Generate the four figures for Appendix A (JAX automatic differentiation)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
from scipy.linalg import expm, expm_frechet

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

NAVY, TEAL, GRAY, RUST = "#25364a", "#086d75", "#637388", "#af4a22"
LIGHT_TEAL, LIGHT_RUST, LIGHT_GRAY = "#e2f2f0", "#f7ece4", "#eef2f5"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.0,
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
DURATION = 1.2       # ns
KAPPA = 0.10         # ueV


def save(fig, filename):
    fig.savefig(OUT / filename, dpi=240)
    plt.close(fig)


# =========================================================
# Exact Fréchet midpoint engine (matches JAX x64 expm AD to machine precision)
# =========================================================
def valley_basis(x):
    delta = -x + 5j
    phase = np.conj(delta) / abs(delta)
    basis = np.array([[1.0, 1.0], [phase, -phase]], dtype=complex) / np.sqrt(2.0)
    return np.kron(np.eye(2, dtype=complex), basis)


def fixed_H_and_dH(x, ez, coupling):
    splitting = 2.0 * np.hypot(x, 5.0)
    total = ez + splitting
    diff = ez - splitting
    prod = np.array([
        [total / 2 + KAPPA, 0, 0, 0],
        [0, diff / 2 - KAPPA, coupling, 0],
        [0, coupling, -diff / 2 - KAPPA, 0],
        [0, 0, 0, -total / 2 + KAPPA],
    ], dtype=complex)
    dprod_dez = np.diag([0.5, 0.5, -0.5, -0.5]).astype(complex)
    dprod_dM = np.zeros((4, 4), dtype=complex)
    dprod_dM[1, 2] = 1.0
    dprod_dM[2, 1] = 1.0
    U = valley_basis(x)
    Uh = U.conj().T
    return U @ prod @ Uh, U @ dprod_dez @ Uh, U @ dprod_dM @ Uh


def midpoint_prob_and_jac(ez, coupling, n_steps=160):
    dx = 10.0 / n_steps
    dt = DURATION / n_steps
    midpoints = -5.0 + dx * (np.arange(n_steps) + 0.5)
    psi = valley_basis(-5.0)[:, 1].copy()
    dpsi_dez = np.zeros(4, dtype=complex)
    dpsi_dM = np.zeros(4, dtype=complex)
    for x in midpoints:
        H, dH_dez, dH_dM = fixed_H_and_dH(x, ez, coupling)
        A = -1j * dt * H / HBAR
        D_ez = -1j * dt * dH_dez / HBAR
        D_M = -1j * dt * dH_dM / HBAR
        U, dU_dez = expm_frechet(A, D_ez)
        _, dU_dM = expm_frechet(A, D_M)
        dpsi_dez = dU_dez @ psi + U @ dpsi_dez
        dpsi_dM = dU_dM @ psi + U @ dpsi_dM
        psi = U @ psi
    Uf_h = valley_basis(5.0).conj().T
    c = Uf_h @ psi
    dc_dez = Uf_h @ dpsi_dez
    dc_dM = Uf_h @ dpsi_dM
    pops = np.real(c * np.conj(c))
    dpops_dez = 2.0 * np.real(np.conj(c) * dc_dez)
    dpops_dM = 2.0 * np.real(np.conj(c) * dc_dM)
    J = np.array([
        [dpops_dez[0] + dpops_dez[2], dpops_dM[0] + dpops_dM[2]],
        [dpops_dez[2], dpops_dM[2]],
    ])
    return np.array([pops[0] + pops[2], pops[2]]), J


def midpoint_prob_only(ez, coupling, n_steps=160):
    dx = 10.0 / n_steps
    dt = DURATION / n_steps
    midpoints = -5.0 + dx * (np.arange(n_steps) + 0.5)
    psi = valley_basis(-5.0)[:, 1].copy()
    for x in midpoints:
        H, _, _ = fixed_H_and_dH(x, ez, coupling)
        psi = expm(-1j * dt * H / HBAR) @ psi
    c = valley_basis(5.0).conj().T @ psi
    return float(np.real(c[2] * np.conj(c[2])))


def midpoint_prob_float32(ez, coupling, n_steps=160):
    dx = np.float32(10.0 / n_steps)
    dt = np.float32(DURATION / n_steps)
    midpoints = np.float32(-5.0) + dx * (np.arange(n_steps, dtype=np.float32) + np.float32(0.5))
    psi = valley_basis(-5.0)[:, 1].astype(np.complex64)
    for x in midpoints:
        H, _, _ = fixed_H_and_dH(float(x), float(ez), float(coupling))
        A = (-1j * float(dt) * H / HBAR).astype(np.complex64)
        psi = expm(A).astype(np.complex64) @ psi
    c = valley_basis(5.0).conj().T.astype(np.complex64) @ psi
    return float(np.real(c[2] * np.conj(c[2])))


# =========================================================
# Fig A.1: End-to-End Physics Pipeline & VJP Reverse-Mode Dimension Flow
# =========================================================
def fig_autodiff_pipeline():
    fig, ax = plt.subplots(figsize=(11.0, 3.85), layout="constrained")
    ax.set(xlim=(0, 14.0), ylim=(0, 5.45))
    ax.axis("off")

    ax.text(7.0, 5.18, "End-to-End Differentiable Simulator: Forward Pass & Reverse-Mode VJP Contraction",
            ha="center", va="center", fontsize=10.6, weight="bold", color=NAVY)

    # Top row: Forward Pass boxes
    boxes = [
        (0.20, 2.75, 2.25, 1.80, LIGHT_TEAL, TEAL, "Design Params\n" + r"$\theta \in \mathbb{R}^p$",
         r"e.g. $h_z, L_x, z_d$" + "\nor " + r"$(E_Z, M)$"),
        (2.95, 2.75, 2.35, 1.80, "#edf7f6", "#167a82", "Fourier Projection\n" + r"$a_n(\theta)$ ($n\leq 3$)",
         "Trapezoidal rule\n" + r"$\frac{2}{\ell}\sum q_j B \cos$"),
        (5.80, 2.75, 2.35, 1.80, "#eef3f7", NAVY, "Field & $H_4(X(t))$\n" + r"$\mathbf{B}(x_k)$ ($K=1000$)",
         r"$X(t)=vt$" + "\n" + r"$\Delta_{\mathrm{int}},\, H_{\mathrm{sv}}^{\mathrm{proj}}$"),
        (8.65, 2.75, 2.40, 1.80, LIGHT_RUST, RUST, "Time Propagation\n" + r"$|\psi_f\rangle$ ($N$ steps)",
         r"lax.scan +" + "\n" + r"expm($-iH_j\Delta t/\hbar$)"),
        (11.55, 2.75, 2.25, 1.80, LIGHT_GRAY, NAVY, "Scalar Objective\n" + r"$L(\theta)\in\mathbb{R}$",
         r"$P_{\downarrow,e}$, $1-\cos\delta\phi$," + "\nor weighted loss"),
    ]

    for x0, y0, w, h, bg, ec, title, sub in boxes:
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.07,rounding_size=0.22",
                                    facecolor=bg, edgecolor=ec, lw=1.5))
        ax.text(x0 + w / 2, y0 + h * 0.68, title, ha="center", va="center", fontsize=8.8, weight="bold", color=ec)
        ax.text(x0 + w / 2, y0 + h * 0.24, sub, ha="center", va="center", fontsize=7.9, color=NAVY)

    # Forward arrows (top)
    fwd_xs = [(2.50, 2.90), (5.35, 5.75), (8.20, 8.60), (11.10, 11.50)]
    for x1, x2 in fwd_xs:
        ax.annotate("", (x2, 3.65), (x1, 3.65), arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 2.0})
    ax.text(7.0, 4.78, "Forward pass (1 evaluation): computes $L(\\theta)$ and saves intermediate states for VJP",
            ha="center", va="center", fontsize=8.4, color=TEAL, weight="bold")

    # Bottom row: Reverse-Mode VJP Adjoint Flow (Right to Left!)
    rev_boxes = [
        (0.20, 0.72, 2.25, 1.25, LIGHT_RUST, RUST, r"$\nabla_\theta L \in \mathbb{R}^{1\times p}$",
         r"$(1\!\times\!3)\cdot J_{a,\theta}$" + " (all $p$ grads!)"),
        (2.95, 0.72, 2.35, 1.25, "#fbf2ec", RUST, r"$\nabla_a L \in \mathbb{R}^{1\times 3}$",
         r"$(1\!\times\!1000)\cdot J_{B,a}$"),
        (5.80, 0.72, 2.35, 1.25, "#fbf2ec", RUST, r"$\nabla_B L \in \mathbb{R}^{1\times 1000}$",
         "VJP of scan & expm"),
        (8.65, 0.72, 2.40, 1.25, "#fbf2ec", RUST, r"$\partial_\theta U_j$ (Fréchet)",
         r"$\int_0^1 e^{(1-s)A}De^{sA}ds$"),
        (11.55, 0.72, 2.25, 1.25, LIGHT_GRAY, NAVY, r"Seed $\bar{L} = 1$",
         "Reverse pass start"),
    ]
    for x0, y0, w, h, bg, ec, title, sub in rev_boxes:
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.07,rounding_size=0.20",
                                    facecolor=bg, edgecolor=ec, lw=1.35, ls="--"))
        ax.text(x0 + w / 2, y0 + h * 0.66, title, ha="center", va="center", fontsize=8.7, weight="bold", color=ec)
        ax.text(x0 + w / 2, y0 + h * 0.25, sub, ha="center", va="center", fontsize=7.8, color=NAVY)

    # Vertical drop on far right (L -> seed 1)
    ax.annotate("", (12.675, 2.05), (12.675, 2.68), arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.8})
    # Reverse arrows (right to left)
    rev_xs = [(11.50, 11.10), (8.60, 8.20), (5.75, 5.35), (2.90, 2.50)]
    for x1, x2 in rev_xs:
        ax.annotate("", (x2, 1.35), (x1, 1.35), arrowprops={"arrowstyle": "->", "color": RUST, "lw": 2.0})
    # Dashed vertical memory/trace links
    for xc in [4.125, 6.975, 9.85]:
        ax.annotate("", (xc, 2.04), (xc, 2.68), arrowprops={"arrowstyle": "->", "color": GRAY, "lw": 1.0, "ls": ":"})

    ax.text(7.0, 0.22,
            "Reverse pass (VJP): evaluates vector–Jacobian closures directly without materializing huge Jacobian matrices in memory.",
            ha="center", va="center", fontsize=8.4, color=RUST, weight="bold")
    save(fig, "autodiff-pipeline.png")


# =========================================================
# Fig A.2: 3-Variable Toy Graph (Forward & VJP) + Cost Scaling Comparison
# =========================================================
def fig_toy_graph_and_cost():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.55),
                                   gridspec_kw={"width_ratios": [1.18, 1.0]}, layout="constrained")

    # Panel (a): 3-variable computation graph x=(2,3,4) -> y1=6, y2=6 -> E=42
    ax1.set(xlim=(0, 10.6), ylim=(-0.30, 6.55))
    ax1.axis("off")
    ax1.set_title("(a) 3-variable hand calculation: forward values & reverse VJP", loc="left", fontsize=9.6, weight="bold")

    nodes = [
        (1.25, 5.25, r"$x_1 = 2$", r"$\bar{x}_1 = 36+1 = 37$", LIGHT_TEAL, TEAL),
        (1.25, 3.25, r"$x_2 = 3$", r"$\bar{x}_2 = 24$", LIGHT_TEAL, TEAL),
        (1.25, 1.25, r"$x_3 = 4$", r"$\bar{x}_3 = 1$", LIGHT_TEAL, TEAL),
        (5.30, 4.55, r"$y_1 = x_1 x_2 = 6$", r"$\bar{y}_1 = 2y_1 = 12$", LIGHT_GRAY, NAVY),
        (5.30, 1.95, r"$y_2 = x_1 + x_3 = 6$", r"$\bar{y}_2 = 1$", LIGHT_GRAY, NAVY),
        (9.15, 3.25, r"$E = y_1^2 + y_2 = 42$", r"$\bar{E} = 1$", LIGHT_RUST, RUST),
    ]
    for xc, yc, top_txt, bot_txt, bg, ec in nodes:
        w = 2.45 if xc > 3 else 2.25
        ax1.add_patch(FancyBboxPatch((xc - w / 2, yc - 0.65), w, 1.30,
                                     boxstyle="round,pad=0.06,rounding_size=0.22",
                                     facecolor=bg, edgecolor=ec, lw=1.4))
        ax1.text(xc, yc + 0.22, top_txt, ha="center", va="center", fontsize=8.4, weight="bold", color=NAVY)
        ax1.text(xc, yc - 0.28, bot_txt, ha="center", va="center", fontsize=8.1, weight="bold", color=RUST)

    edges = [
        ((2.43, 5.30), (4.00, 4.80), r"$\partial y_1/\partial x_1 = 3$", (3.22, 5.45)),
        ((2.43, 4.85), (4.00, 2.35), r"$1$", (3.62, 2.52)),
        ((2.43, 3.40), (4.00, 4.25), r"$2$", (2.78, 3.92)),
        ((2.43, 1.30), (4.00, 1.70), r"$1$", (3.25, 1.15)),
        ((6.58, 4.45), (7.86, 3.55), r"$12$", (7.35, 4.30)),
        ((6.58, 2.05), (7.86, 2.95), r"$1$", (7.30, 2.18)),
    ]
    for p1, p2, lbl, pos in edges:
        ax1.annotate("", p2, p1, arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 1.6})
        ax1.text(pos[0], pos[1], lbl, ha="center", va="center", fontsize=7.9, color=GRAY, weight="bold",
                 bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.85))

    ax1.text(5.3, 0.08, r"Single VJP: $(12, 1)\,\mathbf{J}_{y,x} = (37, 24, 1)$  (two paths sum at $x_1$)",
             ha="center", va="center", fontsize=8.2, color=NAVY, weight="bold")

    # Panel (b): Scaling comparison (Relative forward-pass equivalents vs input dimension p)
    p = np.geomspace(1, 1000, 300)
    fd_cost = 2.0 * p                    # Central difference (scalar loss)
    rev_scalar = np.full_like(p, 3.0)    # Reverse-mode scalar loss (~2-3x forward)
    jacfwd_72 = p                        # Forward-mode 72 x p Jacobian (~p passes)
    jacrev_72 = np.full_like(p, 72.0 * 2.0)  # Reverse-mode 72 x p Jacobian (~2*72 passes)

    ax2.loglog(p, fd_cost, color=GRAY, ls=":", lw=2.0, label=r"Central diff. ($2p$ evals)")
    ax2.loglog(p, rev_scalar, color=TEAL, lw=2.4, label=r"Scalar grad (relative cost)")
    ax2.loglog(p, jacfwd_72, color=NAVY, ls="--", lw=1.9, label=r"$72\times p$ jacfwd ($\propto p$)")
    ax2.loglog(p, jacrev_72, color=RUST, ls="-.", lw=1.9, label=r"$72\times p$ jacrev ($\propto m=72$)")
    ax2.scatter([144], [144], color=RUST, s=36, zorder=5)
    ax2.annotate("Illustrative\ncrossover", (144, 144), xytext=(80, 12),
                 arrowprops={"arrowstyle": "->", "color": RUST, "lw": 1.1}, fontsize=7.8, color=RUST, weight="bold")
    ax2.set(xlabel="Number of design parameters $p$", ylabel="Forward-pass equivalents (schematic)",
            xlim=(1, 1000), ylim=(1.2, 6000))
    ax2.legend(frameon=False, fontsize=7.7, loc="upper left")
    ax2.set_title("(b) Cost scaling: scalar loss vs $72\\times p$ Jacobian", loc="left", fontsize=9.6, weight="bold")
    save(fig, "toy-graph-vjp.png")


# =========================================================
# Fig A.3: Ch 14 Local Linear Tangent vs Exact P(M) + N-Convergence of P & dP/dM
# =========================================================
def fig_sensitivity_and_convergence():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.15), layout="constrained")

    # Panel (a): Nonlinear P_{dn,e}(M) vs AD tangent line at M=0.30
    ms = np.linspace(0.18, 0.42, 65)
    ps = np.array([midpoint_prob_only(12.0, m, 160) for m in ms])
    p0, J0 = midpoint_prob_and_jac(12.0, 0.30, 160)
    slope_M = J0[1, 1]
    tangent = p0[1] + slope_M * (ms - 0.30)

    ax1.plot(ms, ps, color=TEAL, lw=2.3, label=r"Exact midpoint $P_{\downarrow,e}(M)$")
    ax1.plot(ms, tangent, color=RUST, ls="--", lw=1.9, label=rf"1st-order AD tangent (slope ${slope_M:.3f}\,\mu\mathrm{{eV}}^{{-1}}$)")
    ax1.scatter([0.30], [p0[1]], color=NAVY, s=44, zorder=5)
    ax1.annotate(r"Ref. $(0.30,\, 0.1873)$", (0.30, p0[1]), xytext=(0.20, 0.245),
                 arrowprops={"arrowstyle": "->", "color": NAVY, "lw": 1.1}, fontsize=8.3, color=NAVY, weight="bold")
    ax1.set(xlabel=r"Spin–valley coupling $M$ ($\mu$eV)", ylabel=r"Flip-flop probability $P_{\downarrow,e}$",
            xlim=(0.18, 0.42), ylim=(0.05, 0.35))
    ax1.legend(frameon=False, fontsize=8.0, loc="lower right")
    ax1.set_title("(a) Local linear prediction vs nonlinear curve", loc="left", fontsize=9.7, weight="bold")

    # Panel (b): Grid convergence of BOTH P_{dn,e} and dP/dM (N = 40..640 vs ref N=2560)
    ref_p, ref_J = midpoint_prob_and_jac(12.0, 0.30, 2560)
    ns = np.array([40, 80, 160, 320, 640])
    dts = DURATION / ns
    err_p, err_g = [], []
    for n in ns:
        pn, Jn = midpoint_prob_and_jac(12.0, 0.30, int(n))
        err_p.append(abs(pn[1] - ref_p[1]))
        err_g.append(abs(Jn[1, 1] - ref_J[1, 1]))
    err_p, err_g = np.array(err_p), np.array(err_g)

    ax2.loglog(dts, err_g, "o-", color=RUST, lw=2.2, ms=5.5, label=r"$|\partial_M P(N) - \partial_M P_{\mathrm{ref}}|$ ($\mu$eV$^{-1}$)")
    ax2.loglog(dts, err_p, "s-", color=TEAL, lw=2.1, ms=5.0, label=r"$|P_{\downarrow,e}(N) - P_{\mathrm{ref}}|$")
    ax2.loglog(dts, err_g[-1] * (dts / dts[-1]) ** 2, color=GRAY, ls="--", lw=1.4, label=r"Reference slope $\propto \Delta t^2$")
    ax2.set(xlabel=r"Time step $\Delta t = T/N$ (ns)", ylabel="Grid convergence error",
            ylim=(5e-9, 5e-5))
    ax2.legend(frameon=False, fontsize=7.9, loc="lower right")
    ax2.set_title("(b) Grid convergence of probability & gradient", loc="left", fontsize=9.7, weight="bold")
    save(fig, "sensitivity-landscape.png")


# =========================================================
# Fig A.4: Central-Difference Validation (float64 vs float32) + Periodic Phase Loss
# =========================================================
def fig_central_diff_and_phase():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.15), layout="constrained")

    # Panel (a): Central-difference error for float64 vs float32 (N=160)
    _, J160 = midpoint_prob_and_jac(12.0, 0.30, 160)
    grad_M = J160[1, 1]
    hs = np.array([10.0 ** i for i in range(-11, 0)])
    err64, err32 = [], []
    for h in hs:
        fd64 = (midpoint_prob_only(12.0, 0.30 + h, 160) - midpoint_prob_only(12.0, 0.30 - h, 160)) / (2.0 * h)
        err64.append(abs(fd64 - grad_M))
        fd32 = (midpoint_prob_float32(12.0, 0.30 + h, 160) - midpoint_prob_float32(12.0, 0.30 - h, 160)) / (2.0 * h)
        err32.append(abs(fd32 - grad_M))
    err64 = np.array(err64)
    err32 = np.array(err32)

    ax1.loglog(hs, err64, "o-", color=TEAL, lw=2.2, ms=5.5, label=r"SciPy complex128: $|D_h P - \partial_M P|$")
    ax1.loglog(hs, err32, "s--", color=GRAY, lw=1.6, ms=4.5, alpha=0.85, label="SciPy complex64 propagation")
    # Auto-anchored O(h^2) guide line from h = 1e-4 (index 7)
    ax1.loglog(hs[7:], err64[7] * (hs[7:] / hs[7]) ** 2, "--", color=RUST, lw=1.8, label=r"$O(h^2)$ truncation guide")
    ax1.set(xlabel=r"Central-difference step $h$ ($\mu$eV)", ylabel=r"Absolute error ($\mu$eV$^{-1}$)",
            ylim=(3e-11, 2e3))
    ax1.grid(True, which="major", alpha=0.20)
    ax1.legend(frameon=False, fontsize=7.8, loc="upper left")
    ax1.set_title("(a) Finite-difference check & why 64-bit matters", loc="left", fontsize=9.6, weight="bold")

    # Panel (b): Gradient of periodic loss sin(dphi) vs gradient of wrapped quadratic wrap(dphi)
    dphi = np.linspace(-1.4 * np.pi, 1.4 * np.pi, 900)
    wrapped = (dphi + np.pi) % (2.0 * np.pi) - np.pi
    grad_wrap = wrapped.copy()
    grad_wrap[np.abs(np.diff(wrapped, prepend=wrapped[0])) > 1.0] = np.nan
    grad_per = np.sin(dphi)

    ax2.axhline(0.0, color="#c8d3da", lw=0.9)
    ax2.plot(dphi, grad_per, color=TEAL, lw=2.4, label=r"Periodic gradient $\partial_{\delta\phi}(1-\cos\delta\phi) = \sin\delta\phi$")
    ax2.plot(dphi, grad_wrap, color=RUST, ls="--", lw=2.0, label=r"Wrapped gradient $\operatorname{wrap}(\delta\phi)$ (jump of magnitude $2\pi$)")
    for bnd in (-np.pi, np.pi):
        ax2.axvline(bnd, color=GRAY, ls=":", lw=1.0)
    ax2.annotate("", (np.pi, -np.pi), (np.pi, np.pi), arrowprops={"arrowstyle": "<->", "color": RUST, "lw": 1.3})
    ax2.text(np.pi - 0.16, -2.0, "Jump $2\\pi$ at\nbranch cut", ha="right", va="center",
             fontsize=8.0, color=RUST, weight="bold")
    ax2.set(xlabel=r"Phase difference $\delta\phi$", ylabel=r"Loss gradient $dL/d(\delta\phi)$",
            xticks=[-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi],
            xticklabels=[r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"],
            ylim=(-3.8, 5.2))
    ax2.legend(frameon=False, fontsize=7.7, loc="upper left")
    ax2.set_title("(b) Smooth periodic gradient vs branch-cut jump", loc="left", fontsize=9.6, weight="bold")
    save(fig, "central-difference.png")


if __name__ == "__main__":
    fig_autodiff_pipeline()
    fig_toy_graph_and_cost()
    fig_sensitivity_and_convergence()
    fig_central_diff_and_phase()
    print("Generated four Appendix A figures.")
