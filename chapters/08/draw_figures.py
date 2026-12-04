from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import numpy as np

output = Path(__file__).resolve().parent / "figures"
output.mkdir(exist_ok=True)

navy, teal, gray, brown = "#25364a", "#086d75", "#637388", "#af4a22"
light_teal, light_gray = "#dce5eb", "#e8eef2"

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

# =========================================================
# Fig 8.1: Overlapping dot envelopes + correlation curve
# =========================================================
fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.8, 2.9), layout="constrained")
x = np.linspace(-4, 4, 500)
density_a = np.exp(-0.5 * (x + 0.65) ** 2)
density_b = np.exp(-0.5 * (x - 0.65) ** 2)
ax.fill_between(x, np.minimum(density_a, density_b), color=light_teal, label="Shared envelope weight")
ax.plot(x, density_a, c=teal, lw=2.0, label="Dot at A")
ax.plot(x, density_b, c=brown, lw=2.0, label="Dot at B")
ax.set(xlabel="Lateral position / envelope width", ylabel="Probability density (a.u.)",
       yticks=[], ylim=(-0.03, 1.48))
ax.legend(loc="upper center", frameon=False, fontsize=8.8)
ax.set_title("(a) Overlapping electron envelopes", loc="left", fontsize=10.5, weight="bold")

distance = np.linspace(0, 3.4, 200)
corr = np.exp(-0.5 * distance ** 2)
bx.plot(distance, corr, c=teal, lw=2.1)
pts = np.array([0.0, 1.0, 2.0, 3.0])
vals = np.exp(-0.5 * pts ** 2)
bx.scatter(pts, vals, c=brown, s=34, zorder=4)
for p, v in zip(pts[1:], vals[1:]):
    bx.annotate(f"{v:.2f}", (p, v), xytext=(6, 5), textcoords="offset points", fontsize=8.8, color=brown)
bx.set(xlabel=r"Separation $\delta x/a_x$ along $x$", ylabel="Correlation coefficient", ylim=(-0.05, 1.12))
bx.set_title("(b) Spatial correlation decay", loc="left", fontsize=10.5, weight="bold")
fig.savefig(output / "spatial-correlation.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 8.2 (NEW): Uncorrelated white noise vs spatially correlated E_VS(X)
# =========================================================
rng = np.random.default_rng(42)
X = np.linspace(0, 200, 201)  # 1 nm step
sigma_D = 35.0  # ueV
sd_comp = sigma_D / np.sqrt(2.0)

# Uncorrelated white noise
dr_w = rng.normal(0, sd_comp, size=len(X))
di_w = rng.normal(0, sd_comp, size=len(X))
evs_w = 2.0 * np.sqrt(dr_w ** 2 + di_w ** 2)

# Spatially correlated Gaussian random field (ax = 15 nm)
ax_len = 15.0
dist_mat = X[:, None] - X[None, :]
K = (sd_comp ** 2) * np.exp(-0.5 * (dist_mat / ax_len) ** 2) + 1e-8 * np.eye(len(X))
L = np.linalg.cholesky(K)
rng2 = np.random.default_rng(7)
dr_c = L @ rng2.normal(0, 1, size=len(X))
di_c = L @ rng2.normal(0, 1, size=len(X))
evs_c = 2.0 * np.sqrt(dr_c ** 2 + di_c ** 2)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 2.95), sharey=True, layout="constrained")
ax1.plot(X, evs_w, color=gray, lw=1.15)
ax1.set(xlabel="Dot center position $X$ (nm)", ylabel=r"$E_{\mathrm{VS}}(X)$ ($\mu$eV)", xlim=(0, 200), ylim=(0, 1.08 * max(evs_w.max(), evs_c.max())))
ax1.set_title("(a) Independent random values (unphysical)", loc="left", fontsize=10.2, weight="bold")

ax2.plot(X, evs_c, color=teal, lw=2.1)
ax2.fill_between(X, 0, evs_c, color="#e2f2f0", alpha=0.65)
min_idx = int(np.argmin(evs_c))
ax2.scatter([X[min_idx]], [evs_c[min_idx]], color=brown, s=42, zorder=5)
ax2.annotate(f"Low-$E_{{\\mathrm{{VS}}}}$ pocket\n({evs_c[min_idx]:.1f} μeV)",
             (X[min_idx], evs_c[min_idx]), xytext=(X[min_idx] + 16, evs_c[min_idx] + 108),
             arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.2},
             color=brown, fontsize=8.8)
ax2.set(xlabel="Dot center position $X$ (nm)", xlim=(0, 200))
ax2.set_title(r"(b) Correlated random field ($a_x = 15\,\mathrm{nm}$)", loc="left", fontsize=10.2, weight="bold")
fig.savefig(output / "white-noise-vs-correlated.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 8.3 (NEW): Real-space straight line -> Complex-plane grazing curve
# =========================================================
fig, (ax_r, ax_c) = plt.subplots(1, 2, figsize=(9.4, 3.2), gridspec_kw={"width_ratios": [0.95, 1.25]}, layout="constrained")

# Left: real space
pts_x = [0, 10, 15, 20]
ax_r.axhline(0, color="#c2ced6", lw=6, solid_capstyle="round", zorder=1)
ax_r.annotate("", (22.5, 0), (-1.5, 0), arrowprops={"arrowstyle": "->", "color": teal, "lw": 1.8}, zorder=2)
for i, xv in enumerate(pts_x):
    c = brown if xv == 15 else teal
    ax_r.scatter(xv, 0, s=95, color=c, edgecolors="white", lw=1.2, zorder=4)
    ax_r.text(xv, 0.24, f"$X={xv}$ nm", ha="center", va="bottom", fontsize=9, color=c, weight="bold")
ax_r.text(10, -0.35, "Quantum dot moves in a straight line\nalong the 1D conveyor channel", ha="center", va="top", fontsize=9.2, color=gray)
ax_r.set(xlim=(-3, 24), ylim=(-0.75, 0.75), xlabel="Real-space position $X$ (nm)", yticks=[])
ax_r.spines["left"].set_visible(False)
ax_r.set_title("(a) Real space: straight shuttle path", loc="left", fontsize=10.2, weight="bold")

# Right: complex plane focused on the specified 10–20 nm segment.
ax_c.plot([5, 0, -5], [5, 5, 5], color=brown, lw=2.3, zorder=3)
ax_c.axhline(0, color="#abb8c3", lw=0.9)
ax_c.axvline(0, color="#abb8c3", lw=0.9)
ax_c.scatter([0], [0], color=navy, marker="x", s=55, lw=1.8, zorder=5)
ax_c.text(0.55, -1.65, "Origin (0,0)\n" + r"$E_{\rm VS}=0$", fontsize=8.3, color=navy)

# Origin-to-point dashed radii
for xv, yv, lbl, dx, dy in [
    (5, 5, "10 nm\n(45°)", 0.4, 0.55),
    (0, 5, "15 nm\n(90°)", 0.0, 0.75),
    (-5, 5, "20 nm\n(135°)", -0.6, 0.55),
]:
    ax_c.plot([0, xv], [0, yv], color=teal, ls="--", lw=1.0, alpha=0.8)
    ax_c.scatter([xv], [yv], color=brown if xv == 0 else teal, s=55, zorder=5)
    ax_c.text(xv + dx, yv + dy, lbl, ha="center", va="bottom", fontsize=8.5,
              color=brown if xv == 0 else teal, weight="bold")

ax_c.text(0.98, 0.06, r"$X=0$: $(50,0)$ off scale", transform=ax_c.transAxes,
          ha="right", va="bottom", fontsize=8, color=gray)

arc = Arc((0, 0), 4.6, 4.6, angle=0, theta1=45, theta2=135, color=brown, lw=1.4)
ax_c.add_patch(arc)
ax_c.text(0.0, 2.75, r"$\Delta\phi_v = 90^\circ$", ha="center", fontsize=8.8, color=brown, weight="bold")

ax_c.set(xlim=(-8.5, 8.5), ylim=(-2.8, 8.2), xlabel=r"$\operatorname{Re}\,\Delta_{\rm int}$ ($\mu$eV)",
         ylabel=r"$\operatorname{Im}\,\Delta_{\rm int}$ ($\mu$eV)")
ax_c.set_aspect("equal")
ax_c.set_title("(b) Complex plane: grazing the origin", loc="left", fontsize=10.2, weight="bold")
fig.savefig(output / "realspace-to-complex-map.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 8.4: Same E_VS, different phase paths
# =========================================================
fig, axes = plt.subplots(1, 3, figsize=(10.2, 2.9), layout="constrained")
ax, bx, cx = axes
position = np.linspace(0, 2, 301)
coupling = 4 - 4 * position + 1j
radius = np.abs(coupling)

ax.plot(coupling.real, coupling.imag, c=brown, lw=2.2)
ax.plot([1, np.sqrt(17)], [0, 0], c=teal, lw=2.2)
ax.axhline(0, color="#c8d3da", lw=0.8, zorder=0)
ax.axvline(0, color="#c8d3da", lw=0.8, zorder=0)
ax.scatter([0], [0], color=navy, marker="x", s=38, zorder=3)
markers = ["o", "s", "^"]
for index, (label, marker) in enumerate(zip("AMB", markers, strict=True)):
    z = coupling[index * 150]
    ax.scatter(z.real, z.imag, marker=marker, c=brown, zorder=4)
    ax.annotate(label, (z.real, z.imag), xytext=(0, 6), textcoords="offset points", ha="center", color=brown, weight="bold")
ax.scatter([1, np.sqrt(17)], [0, 0], facecolors="white", edgecolors=teal, lw=1.6, zorder=4)
ax.annotate("M", (1, 0), xytext=(0, -13), textcoords="offset points", ha="center", color=teal, weight="bold")
ax.annotate("A / B", (np.sqrt(17), 0), xytext=(0, -13), textcoords="offset points", ha="center", color=teal, weight="bold")
ax.set(xlabel=r"$\mathrm{Re}\,\Delta$ ($\mu$eV)", ylabel=r"$\mathrm{Im}\,\Delta$ ($\mu$eV)", ylim=(-0.42, 1.52))

bx.plot(position, 2 * radius, c=brown, lw=3.0)
bx.plot(position, 2 * radius, c=teal, ls="--", lw=2.0)
bx.set(xlabel="Dot position", ylabel=r"$E_{\mathrm{VS}}$ ($\mu$eV)", xticks=[0, 1, 2], xticklabels=list("AMB"))

cx.plot(position, np.degrees(np.angle(coupling)), c=brown, lw=2.2, label="Varying phase")
cx.axhline(0, c=teal, ls="--", lw=2.0, label="Fixed phase")
cx.set(xlabel="Dot position", ylabel="Coupling phase (deg)", xticks=[0, 1, 2], xticklabels=list("AMB"), ylim=(-10, 185))
cx.legend(frameon=False, loc="center right", fontsize=8.5)

for letter, axis in zip("abc", axes, strict=True):
    axis.set_title(f"({letter})", loc="left", weight="bold")
fig.savefig(output / "gap-phase.png", dpi=230)
plt.close(fig)

# =========================================================
# Fig 8.5: Spin vs Valley Bloch sphere + rotating valley axis preview
# =========================================================
fig, axes = plt.subplots(1, 3, figsize=(10.2, 2.7), layout="constrained")
for axis in axes:
    axis.set(xlim=(-1.35, 1.35), ylim=(-1.28, 1.28), aspect="equal")
    axis.axis("off")
    axis.add_patch(plt.Circle((0, 0), 0.82, fill=False, color="#b6c4cc", lw=1.1))
    axis.axhline(0, xmin=0.16, xmax=0.84, color="#b6c4cc", lw=0.8)
    axis.axvline(0, ymin=0.14, ymax=0.86, color="#b6c4cc", lw=0.8)

# Panel (a): Spin in +x B field (with +z AND +x labels!)
axes[0].annotate("", (0.76, 0), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.2, "color": brown})
axes[0].annotate("", (-0.76, 0), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.2, "color": teal})
axes[0].set_title(r"(a) Spin in $+x$ magnetic field", fontsize=10, weight="bold")
axes[0].text(0, 0.92, r"$+z$", ha="center", fontsize=10)
axes[0].text(0.92, -0.04, r"$+x$", ha="left", fontsize=10)
axes[0].text(0.24, 0.19, r"$\mathbf{B},\,|e\rangle$", color=brown, fontsize=9.8)
axes[0].text(-0.76, 0.19, r"$|g\rangle$", color=teal, fontsize=9.8)

# Panel (b): Valley with Delta = 5i ueV
axes[1].annotate("", (0, -0.76), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.2, "color": brown})
axes[1].annotate("", (0, 0.76), (0, 0), arrowprops={"arrowstyle": "->", "lw": 2.2, "color": teal})
axes[1].set_title(r"(b) Valley ($\Delta=5i\,\mu\mathrm{eV}$)", fontsize=10, weight="bold")
axes[1].text(0.92, -0.04, r"$+x$", ha="left", fontsize=10)
axes[1].text(0.14, 0.88, r"$+y$", ha="left", fontsize=10)
axes[1].text(-0.56, 0.56, r"$|g\rangle$", color=teal, fontsize=9.8)
axes[1].text(0.14, -0.72, r"$\mathbf{h}_v,\,|e\rangle$", color=brown, fontsize=9.8)

# Panel (c): Rotating ground state |g(X)> on equator for X = 10, 15, 20 nm
# phi_v = 45, 90, 135 deg -> h_v azimuth = -45, -90, -135 deg -> |g> azimuth = +135, +90, +45 deg
angles_g = [(135, "10 nm", 0.45), (90, "15 nm", 0.72), (45, "20 nm", 1.0)]
for deg, lbl, alpha in angles_g:
    rad = np.radians(deg)
    gx, gy = 0.74 * np.cos(rad), 0.74 * np.sin(rad)
    axes[2].annotate("", (gx, gy), (0, 0),
                     arrowprops={"arrowstyle": "->", "lw": 2.1, "color": teal, "alpha": alpha})
    tx, ty = 1.04 * np.cos(rad), 1.04 * np.sin(rad)
    axes[2].text(tx, ty, lbl, ha="center", va="center", fontsize=8.3, color=teal, weight="bold")

# Curved clockwise arrow indicating rotation from 10 nm -> 20 nm
arc_rot = Arc((0, 0), 1.0, 1.0, angle=0, theta1=52, theta2=128, color=brown, lw=1.3, ls="--")
axes[2].add_patch(arc_rot)
axes[2].annotate("", (0.35, 0.36), (0.28, 0.42),
                 arrowprops={"arrowstyle": "->", "color": brown, "lw": 1.3})
axes[2].text(0.0, -0.45, r"$|g(X)\rangle$ rotates" + "\nalong equator", ha="center", va="center", fontsize=8.8, color=brown)
axes[2].text(0.92, -0.04, r"$+x$", ha="left", fontsize=10)
axes[2].set_title(r"(c) Axis rotation ($X:10\to 20$ nm)", fontsize=10, weight="bold")

fig.savefig(output / "spin-valley-axes.png", dpi=230)
plt.close(fig)

print("Chapter 8 figures generated successfully!")
