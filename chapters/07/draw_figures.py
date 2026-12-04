import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Arc
from math import erf
from pathlib import Path

out = Path(__file__).resolve().parent / 'figures'
out.mkdir(exist_ok=True)

navy, teal, gray, brown = '#25364a', '#057d7e', '#637388', '#a45622'
light_teal, light_gray, light_brown = '#e2f2f0', '#e6eaf0', '#f7ece4'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 11,
    'mathtext.fontset': 'stix',
    'text.color': navy,
    'axes.edgecolor': '#8c9aa6',
    'axes.labelcolor': navy,
    'xtick.color': navy,
    'ytick.color': navy,
})

def draw_matrix_2x2(ax, cx, cy, entries, color=navy, w=1.9, h=0.95, fontsize=11.5):
    """Draw a clean 2x2 matrix with curved parentheses without requiring LaTeX."""
    # Left & right parentheses arcs
    t = np.linspace(-np.pi / 2, np.pi / 2, 40)
    dx = 0.14
    ax.plot(cx - w / 2 - dx * np.cos(t), cy + (h / 2) * np.sin(t), color=color, lw=1.6)
    ax.plot(cx + w / 2 + dx * np.cos(t), cy + (h / 2) * np.sin(t), color=color, lw=1.6)
    # 4 entries: [[a, b], [c, d]]
    xs = [cx - w * 0.25, cx + w * 0.25]
    ys = [cy + h * 0.23, cy - h * 0.23]
    for r in range(2):
        for c in range(2):
            ax.text(xs[c], ys[r], entries[r][c], ha='center', va='center', fontsize=fontsize, color=color)

# =========================================================
# Fig 7.1: Bulk Si 6 valleys -> 2 valleys -> split
# =========================================================
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.3), gridspec_kw={'width_ratios': [0.95, 1.45]})
a.set_aspect('equal')
a.set(xlim=(-1.28, 1.28), ylim=(-1.22, 1.26))
a.axis('off')
# View the right-handed axes from the positive octant.
for label, (x, y) in {'x': (-0.9, -0.45), 'y': (0.9, -0.45), 'z': (0, 0.79)}.items():
    a.plot([-1.2 * x, 1.2 * x], [-1.2 * y, 1.2 * y], c='#b7c4cc', lw=1)
    for sign in (-1, 1):
        a.scatter(sign * x, sign * y, s=82, c=teal if label == 'z' else gray, zorder=3, edgecolors='white')
        ha = 'left' if sign * x > 0 else 'right' if sign * x < 0 else 'left'
        dx = 0.08 if label == 'z' else 0
        a.text(1.13 * sign * x + dx, 1.13 * sign * y,
               rf'${"+" if sign > 0 else "-"}k_{label}$',
               ha=ha, va='center', color=teal if label == 'z' else gray, fontsize=11)
a.text(0, 1.18, 'Bulk Si  ·  k space', ha='center', weight='bold', fontsize=12)

b.set(xlim=(-0.3, 3.85), ylim=(-0.22, 1.88))
b.axis('off')
b.text(1.75, 1.78, 'Energy levels  ·  schematic (not to scale)', ha='center', weight='bold', fontsize=11.5)
b.annotate('', (-0.12, 1.62), (-0.12, 0.08), arrowprops={'arrowstyle': '->', 'color': gray, 'lw': 1.2})
b.text(-0.18, 1.65, 'E', color=gray, weight='bold')

b.hlines(1.03, 0.16, 0.98, color=gray, lw=2.2)
b.text(0.57, 1.13, '6 valleys', ha='center', fontsize=10)

b.hlines(1.44, 1.25, 2.18, color=gray, lw=2.2)
b.text(1.72, 1.52, r'$\pm x,\,\pm y$', ha='center', fontsize=10)
b.hlines(0.58, 1.25, 2.18, color=teal, lw=2.2)
b.text(1.72, 0.42, r'$\pm z$', ha='center', color=teal, fontsize=11)
b.annotate('', (1.72, 1.40), (1.72, 0.62), arrowprops={'arrowstyle': '<->', 'color': gray, 'lw': 1.0, 'ls': '--'})
b.text(1.78, 1.01, 'Confinement\nand strain', va='center', fontsize=8.5, color=gray)

for y, label in [(0.82, r'$|e\rangle$'), (0.34, r'$|g\rangle$')]:
    b.hlines(y, 2.55, 3.12, color=teal, lw=2.2)
    b.plot([2.18, 2.55], [0.58, y], ls=':', lw=1.1, c=teal)
    b.text(2.84, y + 0.08, label, ha='center', color=teal, fontsize=11)
b.annotate('', (3.24, 0.81), (3.24, 0.35), arrowprops={'arrowstyle': '<->', 'color': brown, 'lw': 1.4})
b.text(3.32, 0.58, r'$E_{\rm VS}$' + '\n(μeV)', va='center', color=brown, fontsize=9.5)

for x, label in [(0.57, 'Bulk'), (1.72, 'Strain +\nconfinement'), (2.84, 'Intervalley\ncoupling')]:
    b.text(x, 0.02, label, ha='center', va='top', fontsize=9)
fig.subplots_adjust(left=0.04, right=0.98, bottom=0.06, top=0.97, wspace=0.1)
fig.savefig(out / 'valley-selection.png', dpi=230)
plt.close(fig)

# =========================================================
# Fig 7.2 (NEW): Three length scales in psi_pm(z)
# =========================================================
z = np.linspace(0, 8.0, 2400)  # nm
a0 = 0.5431
k0 = 0.85 * 2 * np.pi / a0
env = np.sin(np.pi * z / 8.0)
valley_cos = np.cos(k0 * z)
bloch_u = 0.72 + 0.28 * np.cos(2 * np.pi * z / a0)

fig, axes = plt.subplots(3, 1, figsize=(8.8, 4.35), sharex=True, constrained_layout=True)
axes[0].plot(z, env, color=teal, lw=2.2)
axes[0].fill_between(z, 0, env, color=light_teal, alpha=0.7)
axes[0].set_ylabel(r'$F_X(z)$', fontsize=11)
axes[0].set_title('(a) Slow envelope function  (QW width ~ 8 nm)', loc='left', fontsize=10.5, weight='bold')
axes[0].set_yticks([0, 1])
axes[0].set_ylim(-0.05, 1.15)

axes[1].plot(z, valley_cos, color=brown, lw=1.15, label=r'Plane-wave real part $\cos(k_0 z)$')
axes[1].plot(z, bloch_u, color=gray, lw=1.25, ls='--', label=r'Illustrative periodic $u(z)$')
axes[1].set_ylabel('Factor', fontsize=10.5)
axes[1].set_title(r'(b) Fast valley wave ($2\pi/k_0 \approx 0.64\;\mathrm{nm}$) & lattice-periodic Bloch part ($a_0 \approx 0.54\;\mathrm{nm}$)', loc='left', fontsize=10.2, weight='bold')
axes[1].legend(frameon=False, loc='upper right', ncol=2, fontsize=8.8)
axes[1].set_yticks([-1, 0, 1])
axes[1].set_ylim(-1.15, 1.88)

prod = env * valley_cos * bloch_u
axes[2].plot(z, prod, color=navy, lw=1.05)
axes[2].plot(z, env, color=teal, lw=1.2, ls='--', alpha=0.75)
axes[2].plot(z, -env, color=teal, lw=1.2, ls='--', alpha=0.75)
axes[2].set_xlabel(r'Vertical position $z$ (nm)', fontsize=11)
axes[2].set_ylabel(r'$\operatorname{Re}\,\psi_+(z)$', fontsize=11)
axes[2].set_title(r'(c) Illustrative wavefunction product $\psi_\pm \simeq F_X(z)\,e^{\pm i k_0 z}\,u_\pm(z)$', loc='left', fontsize=10.5, weight='bold')
axes[2].set_yticks([-1, 0, 1])
axes[2].set_ylim(-1.15, 1.15)

for ax in axes:
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_xlim(0, 8.0)

fig.savefig(out / 'wavefunction-scales.png', dpi=230)
plt.close(fig)

# =========================================================
# Fig 7.3: Two terraces (aligned to w=25% & realistic 153 deg Si step)
# =========================================================
x = np.linspace(-3, 3, 301)
weight = (1 + np.array([erf(t / np.sqrt(2)) for t in x])) / 2
ev_180 = 10.0 * np.abs((1 - weight) * 1.0 + weight * (-1.0))
ev_153 = 10.0 * np.abs((1 - weight) * 1.0 + weight * np.exp(-1j * np.radians(153.0)))

fig, (sx, ax, bx) = plt.subplots(1, 3, figsize=(11.2, 3.25), constrained_layout=True)
sx.fill_between([-3, 0, 3], [0, 0.35, 0.35], 1.04, step='post', color=light_teal)
sx.fill_between([-3, 0, 3], -0.66, [0, 0.35, 0.35], step='post', color=light_gray)
sx.step([-3, 0, 3], [0, 0.35, 0.35], where='post', color=teal, lw=2.2)
sx.axvline(0, ls='--', color=gray, lw=0.9)
sx.annotate('', (1.42, 0.35), (1.42, 0), arrowprops={'arrowstyle': '<->', 'color': brown, 'lw': 1.3})
sx.plot([0, 1.52], [0, 0], ls=':', color=gray, lw=0.8)
sx.text(1.58, 0.175, r'$h_{\mathrm{step}} = a_0/4$', va='center', color=brown, fontsize=9.5)
sx.text(-2.5, 0.68, 'Si well', color=teal, weight='bold', fontsize=10)
sx.text(-2.5, -0.42, 'SiGe barrier', color=gray, fontsize=10)
sx.set(xlim=(-3, 3), ylim=(-0.66, 1.04), xlabel=r'$x/s$', ylabel=r'Height $z$', xticks=[-2, 0, 2], yticks=[])
sx.set_title('(a) Interface step cross section', fontsize=10.5, weight='bold')

x25 = -0.6745  # exact X/s where w = 25%
pdf_25 = np.exp(-(x - x25) ** 2 / 2)
pdf_50 = np.exp(-x ** 2 / 2)
ax.plot(x, pdf_25, color=teal, lw=2.0, label=r'$X/s=-0.67\;(w=25\%)$')
ax.fill_between(x[x >= 0], 0, pdf_25[x >= 0], color=light_teal, alpha=0.9)
ax.plot(x, pdf_50, color=brown, lw=1.8, ls='--', label=r'$X/s=0\;(w=50\%)$')
ax.axvline(0, color=gray, ls='--', lw=0.9)
ax.set(xlabel=r'$x/s$', ylabel='Envelope weight (a.u.)', yticks=[0, 1], xlim=(-3, 3), ylim=(0, 1.34))
ax.legend(frameon=False, fontsize=8.4, loc='upper left')
ax.set_title('(b) Lateral probability density', fontsize=10.5, weight='bold')

bx.plot(x, ev_180, color=gray, lw=1.8, ls='--', label=r'Ideal $180^\circ$ limit')
bx.plot(x, ev_153, color=teal, lw=2.2, label=r'Si step ($153^\circ$)')
bx.scatter([x25, 0.0], [5.0, 0.0], color=gray, s=26, zorder=4)
bx.scatter([0.0], [2.334], color=brown, s=34, zorder=5)
bx.annotate(r'$2.33\,\mu\mathrm{eV}$', (0.0, 2.334), xytext=(0.65, 2.55),
            arrowprops={'arrowstyle': '->', 'color': brown, 'lw': 1.1}, color=brown, fontsize=8.8)
bx.set(xlabel=r'$X/s$', ylabel=r'$E_{\rm VS}$  ($\mu$eV)', ylim=(-0.4, 10.8), xlim=(-3, 3))
bx.legend(frameon=False, fontsize=8.4, loc='lower right')
bx.set_title('(c) Valley splitting across step', fontsize=10.5, weight='bold')

for axis in (sx, ax, bx):
    axis.spines['top'].set_visible(False)
    axis.spines['right'].set_visible(False)

fig.savefig(out / 'two-terraces.png', dpi=230)
plt.close(fig)

# =========================================================
# Fig 7.4 (NEW): Same state & Hamiltonian in two bases
# =========================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.6), constrained_layout=True)
for ax in (ax1, ax2):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.2)
    ax.axis('off')

# Left panel: Fixed bare-valley basis
box1 = FancyBboxPatch((0.2, 0.2), 9.6, 5.8, boxstyle="round,pad=0.15,rounding_size=0.35",
                      facecolor='#f7fafb', edgecolor=teal, lw=1.6)
ax1.add_patch(box1)
ax1.text(5.0, 5.50, 'A. Fixed bare-valley basis  ' + r'$\{|+z\rangle,\,|-z\rangle\}$',
         ha='center', va='center', weight='bold', fontsize=11, color=teal)
ax1.text(5.0, 4.78, 'Basis axes stay fixed while the dot moves', ha='center', va='center', fontsize=9.3, color=gray)

ax1.text(2.25, 3.60, r'$H_v^{\mathrm{bare}}(X) =$', ha='right', va='center', fontsize=11.5, color=navy)
draw_matrix_2x2(ax1, 4.55, 3.60, [['$0$', '$3+4i$'], ['$3-4i$', '$0$']], color=navy, w=3.2, h=1.05, fontsize=11.5)
ax1.text(6.60, 3.60, r'$\mu\mathrm{eV}$', ha='left', va='center', fontsize=11.2, color=navy)

ax1.text(5.0, 2.50, 'Off-diagonal coupling mixes ' + r'$|+z\rangle$' + ' and ' + r'$|-z\rangle$',
         ha='center', va='center', fontsize=9.3, color=brown)
ax1.text(5.0, 1.32,
         r'$|g\rangle = \frac{1}{\sqrt{2}}\left(|+z\rangle - e^{-i\cdot 53.1^\circ}|-z\rangle\right)$',
         ha='center', va='center', fontsize=11.2, color=navy,
         bbox=dict(boxstyle='round,pad=0.35', facecolor=light_teal, edgecolor='none'))

# Right panel: Instantaneous eigenbasis
box2 = FancyBboxPatch((0.2, 0.2), 9.6, 5.8, boxstyle="round,pad=0.15,rounding_size=0.35",
                      facecolor='#fdf9f6', edgecolor=brown, lw=1.6)
ax2.add_patch(box2)
ax2.text(5.0, 5.50, 'B. Instantaneous eigenbasis  ' + r'$\{|e(X)\rangle,\,|g(X)\rangle\}$',
         ha='center', va='center', weight='bold', fontsize=11, color=brown)
ax2.text(5.0, 4.78, r'Basis axes rotate at each $X$ to diagonalize $H_v(X)$', ha='center', va='center', fontsize=9.3, color=gray)

ax2.text(2.65, 3.60, r'$H_v^{\mathrm{diag}}(X) =$', ha='right', va='center', fontsize=11.5, color=navy)
draw_matrix_2x2(ax2, 4.55, 3.60, [['$+5$', '$0$'], ['$0$', '$-5$']], color=navy, w=2.5, h=1.05, fontsize=11.5)
ax2.text(6.25, 3.60, r'$\mu\mathrm{eV}$', ha='left', va='center', fontsize=11.2, color=navy)

ax2.text(5.0, 2.50, r'Diagonal eigenvalues $= \pm|\Delta_{\mathrm{int}}|$,  gap $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$',
         ha='center', va='center', fontsize=9.3, color=teal)
ax2.text(5.0, 1.32,
         r'$|g\rangle = (0,\,1)^T_{\mathrm{eig}}, \qquad |e\rangle = (1,\,0)^T_{\mathrm{eig}}$',
         ha='center', va='center', fontsize=11.2, color=navy,
         bbox=dict(boxstyle='round,pad=0.35', facecolor=light_brown, edgecolor='none'))

fig.savefig(out / 'two-bases-comparison.png', dpi=230)
plt.close(fig)

# =========================================================
# Fig 7.5: Complex plane with A, B, and C (3+4i) on same circle
# =========================================================
fig, a = plt.subplots(figsize=(6.2, 3.4))
a.set_aspect('equal')
a.set(xlim=(-0.9, 7.6), ylim=(-0.8, 6.2), xticks=[0, 3, 5], yticks=[4, 5],
      xlabel=r'$\operatorname{Re}\Delta_{\rm int}$  ($\mu$eV)',
      ylabel=r'$\operatorname{Im}\Delta_{\rm int}$  ($\mu$eV)')
for spine in a.spines.values():
    spine.set_visible(False)
a.axhline(0, color='#abb8c3', lw=1)
a.axvline(0, color='#abb8c3', lw=1)
theta = np.linspace(0, np.pi / 2, 120)
a.plot(5 * np.cos(theta), 5 * np.sin(theta), color='#a4b5c4', ls='--', lw=1.3)
a.text(5.0, 3.7, r'$|\Delta_{\rm int}| = 5\,\mu\mathrm{eV}$' + '\n' + r'($E_{\rm VS}=10\,\mu\mathrm{eV}$)',
       color=gray, fontsize=9.2)

for (x, y), color in [((5, 0), teal), ((0, 5), brown), ((3, 4), navy)]:
    a.annotate('', (x, y), (0, 0), arrowprops={'arrowstyle': '-|>', 'color': color, 'lw': 2.4, 'mutation_scale': 13})

arc = Arc((0, 0), 2.6, 2.6, angle=0, theta1=0, theta2=53.13, color=navy, lw=1.2)
a.add_patch(arc)
a.text(1.5, 0.55, r'$\phi_v = 53.1^\circ$', fontsize=9, color=navy)

a.text(5.15, 0.25, r'A ($5$)', color=teal, weight='bold', fontsize=10)
a.text(0.28, 5.15, r'B ($5i$)', color=brown, weight='bold', fontsize=10)
a.text(3.15, 4.22, r'C ($3+4i$)', color=navy, weight='bold', fontsize=10)
fig.tight_layout()
fig.savefig(out / 'complex-phase.png', dpi=230)
plt.close(fig)

print("Chapter 7 figures regenerated successfully!")
