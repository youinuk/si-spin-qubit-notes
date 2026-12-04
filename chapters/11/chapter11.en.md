---
title: "The Origin of Spin–Valley Coupling"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 11"
---

# Chapter 11. The Origin of Spin–Valley Coupling

Chapter 10 showed that the energies of $|\uparrow, g\rangle$ and $|\downarrow, e\rangle$ cross when the Zeeman splitting $E_Z$ equals the valley splitting $E_{\mathrm{VS}}$. Equal energies by themselves do not mix the states or flip the spin. The valley block $H_v$ from Chapters 7–9 cannot tell us how spin couples to valley.

To predict an avoided crossing or explain why $T_1$ drops near resonance in a stationary dot, we need the effective matrix element $M$ and the coupling to the environment. We'll project a microscopic Hamiltonian onto four low-energy states to obtain $M$, distinguish longitudinal shifts from transverse flips, and put the pieces together at a spin-relaxation hot spot.

## 11.1 Which term changes which state? {#sec-microscopic-hamiltonian}

Start with the microscopic Hamiltonian. Choose the static magnetic field at the dot center as the spin axis. Assign $|\uparrow\rangle$ energy $+E_Z/2$ and $|\downarrow\rangle$ energy $-E_Z/2$. The crystal growth direction [001] gives the valley label $\pm z$ independently of this spin axis. Use the fixed bare-valley basis $\{|+z\rangle, |-z\rangle\}$ of Chapter 7.

$$
H_{\mathrm{micro}}
= H_{\mathrm{orb}} + U_{\mathrm{int}}
+ \frac{g\mu_B}{2}\,\mathbf B(\mathbf r)\cdot\boldsymbol\sigma
+ H_{\mathrm{SO}}.
$$

Here's what the terms describe.

- **$H_{\mathrm{orb}}$, the orbital term.** Kinetic energy and smooth confinement from the gates and well. It determines the separation $\Delta E_{\mathrm{orb}} \sim 1\text{--}3\,\mathrm{meV}$ between the ground $s$ orbital and the excited $p$ and $d$ orbitals.
- **$U_{\mathrm{int}}$, the interface and alloy potential.** Atomic steps, roughness, and alloy disorder shape the valley wave functions and the coupling $\Delta_{\mathrm{int}}$.
- **$\frac{g\mu_B}{2}\mathbf B(\mathbf r)\cdot\boldsymbol\sigma$, the position-dependent Zeeman term.** This includes both the uniform applied field and the spatial variation of $\mathbf B(\mathbf r)$ from a micromagnet or other sources.
- **$H_{\mathrm{SO}}$, intrinsic and interface spin–orbit coupling.** In Si/SiGe wells, interface inversion asymmetry is a major source. Representative Rashba- and Dresselhaus-type terms combine momentum and spin as $p_y\sigma_x-p_x\sigma_y$ and $p_x\sigma_x-p_y\sigma_y$. Projecting the spatially dependent operators onto valley–orbital states can give a matrix element that changes spin and valley together. [3]

A uniform field acts only on spin. Intrinsic spin–orbit coupling (SOC) connects spin with momentum. Synthetic SOC connects spin with position through a magnetic-field gradient. Nudge the dot center and the wave function shifts. In the original orbital basis the shifted state contains a small excited-orbital component. The displacement can drive spin without populating an excited orbital of the moving well.

> **Check for double counting.** A schematic can separate the gradient as in $H_{\mathrm{micro}} = H_{\mathrm{orb}} + U_{\mathrm{int}} + H_Z + H_{\mathrm{SO}} + H_{\mathrm{grad}}$. If $H_Z$ already contains the whole field $\mathbf B(\mathbf r)$, adding $H_{\mathrm{grad}}$ repeats part of the same Zeeman interaction. The gradient term comes from expanding $\mathbf B(\mathbf r)$ about the dot center.

A spin-only term $H_s \otimes I_v$ or valley-only term $I_s \otimes H_v$ cannot change both labels. With $I_s \otimes H_v$ between states of opposite spin, for instance, $\langle\uparrow|I_s|\downarrow\rangle = 0$. Connecting the resonant pair requires off-diagonal elements in both degrees of freedom. They can arise directly or through higher orbitals.


## 11.2 Projection onto four states and the role of higher orbitals {#sec-orbital-projection}

Separate the ground $s$ orbital from the higher orbitals $p$, $d$, and so on. This splits the Hilbert space into two parts.

- **The $\mathcal P$ subspace ($\dim\mathcal P = 4$).** The ground $s$ orbital gives $2\times 2$ states, two spin states for each of two valleys.
- **The $\mathcal Q$ subspace ($\dim\mathcal Q = N - 4$, infinite-dimensional in a continuum model).** All higher orbitals outside $\mathcal P$.

The projectors $P$ and $Q$ select $\mathcal P$ and $\mathcal Q$, with $P + Q = I$, $P^2 = P$, $Q^2 = Q$, and $PQ = 0$.

### Eliminate the high-energy block to find $H_{\mathrm{eff}}(E)$

Write $|\psi\rangle$ as the sum $|\psi\rangle = |\psi_P\rangle + |\psi_Q\rangle$ of its low-energy part $|\psi_P\rangle = P|\psi\rangle$ and high-energy part $|\psi_Q\rangle = Q|\psi\rangle$. Act on the stationary equation $H(|\psi_P\rangle + |\psi_Q\rangle) = E(|\psi_P\rangle + |\psi_Q\rangle)$ with $P$ and $Q$ to obtain two coupled equations.

$$
\begin{aligned}
(PHP)|\psi_P\rangle + (PHQ)|\psi_Q\rangle &= E|\psi_P\rangle,\\
(QHP)|\psi_P\rangle + (QHQ)|\psi_Q\rangle &= E|\psi_Q\rangle .
\end{aligned}
$$

Read $PHQ$ from right to left. Start in $\mathcal Q$, apply $H$, and keep the part in $\mathcal P$. Solve the second equation for $|\psi_Q\rangle$ to obtain $|\psi_Q\rangle = (EI_Q - QHQ)^{-1} QHP|\psi_P\rangle$. Substitute into the first to eliminate $|\psi_Q\rangle$. This is the Löwdin effective Hamiltonian, exact for the block elimination when $E$ lies outside the spectrum of $QHQ$. [1]

$$
\boxed{H_{\mathrm{eff}}(E) = PHP + PHQ(EI_Q - QHQ)^{-1}QHP.}
$$

### Direct action ($PHP$) and virtual excursions through $\mathcal Q$

Now read the two terms as physical processes.

- **Direct term $PHP$.** The interaction starts and ends in $\mathcal P$. It changes a superposition of the four $s$-orbital states in $\mathcal P$ while staying within the $s$ orbital.
  - **Example.** The Zeeman term for uniform $\mathbf B_0$ acts on spin in the $s$ orbital.
  - **Example.** An ideal flat interface $U_{\mathrm{qw}}(z)$ can mix valleys $+z$ and $-z$ while preserving the lateral $s$ orbital.
- **Indirect term $PHQ(EI_Q - QHQ)^{-1}QHP$.** The excursion into $\mathcal Q$ is virtual. The $p$ orbital ($\mathcal Q$) lies $1\text{--}3\,\mathrm{meV}$ above the $s$ orbital, and a low-energy electron does not remain in $p$. But a gradient or an asymmetric electric field can distort the $s$-orbital wave function. In the original basis that distorted $s$ orbital is a superposition with a small excited-orbital component.
  - The amplitude from $QHP$ is weighted by an energy denominator. If $PHQ$ connects it to the $s$ orbital of the other valley, the effective spin–valley coupling in $\mathcal P$ can contain a contribution absent from $PHP$.
- **Why an inverse energy $(E - E_q)^{-1}$?** A higher energy cost $\Delta E_{\mathrm{orb}} = E_q - E$ for the $p$ orbital suppresses its contribution. The factor $(E-E_q)^{-1}\approx -1/\Delta E_{\mathrm{orb}}$ goes to zero as $\Delta E_{\mathrm{orb}}$ increases without bound. Include an orbital explicitly if it is close enough to become populated.


## 11.3 How gradients and interface structure work together {#sec-synthetic-spin-orbit}

Apply the projection to synthetic SOC and a rough interface. At dot center $X$, expand the transverse field $B_\perp(x)$ along a lateral displacement $\xi = x - X$, with $b_\perp = \partial_x B_\perp|_X$.

$$
B_\perp(X + \xi) \simeq B_\perp(X) + b_\perp\,\xi
\quad\Longrightarrow\quad
H_{\mathrm{grad}} = \frac{g\mu_B}{2}\,b_\perp\,\sigma_x\otimes \xi .
$$

The position operator and the spin operator do different jobs in the same term.

1. **Why can $\xi$ connect $s$ and $p$?** In a symmetric lateral well the $s$ orbital is even and the position operator $\xi$ is odd. Thus $\langle s|\xi|s\rangle = 0$ (even $\times$ odd $\times$ even integrates to zero). The first excited $p$ orbital is odd, so $\langle p|\xi|s\rangle$ is allowed. Other odd orbitals can contribute too.
2. **Why can orbital excitation and spin flip occur together?** In $H_{\mathrm{grad}}$ the operators $\xi$ and $\sigma_x$ enter as the product $\sigma_x\otimes \xi$. Applying $H_{\mathrm{grad}}$ to $|\uparrow, +z, s\rangle$ multiplies the $s\to p$ entry of $\xi$ by the $\uparrow\to\downarrow$ entry of $\sigma_x$ and generates $|\downarrow,+z,p\rangle$.
3. **How does the interface lower the orbital ($p \to s$) and change valley ($+z \to -z$)?** A flat potential $U(z)$ is independent of $\xi$ and gives $\langle s|U(z)|p\rangle = 0$. An atomic step or rough interface $U_{\mathrm{int}}(\xi, z)$ has lateral $\xi$ dependence as well as abrupt $z$ dependence. The $\xi$ asymmetry couples odd $p$ to even $s$. The $z$ dependence mixes $+z$ with $-z$, completing the return to $|\downarrow, -z, s\rangle$.

### Four paths in the second-order term

Let the reference Hamiltonian $H_0$ leave $\mathcal P$ and $\mathcal Q$ uncoupled, and use perturbation $V=H_{\mathrm{grad}}+U_{\mathrm{int}}$. Expand the $V$ factors on both sides of the denominator $R_Q=(EI_Q-QH_0Q)^{-1}$ in $PVQR_QQVP$. Four paths result. Figure 11.1(b) shows the operator order without the denominator.

- **Two cross terms ($U_{\mathrm{int}}\!\leftarrow\! H_{\mathrm{grad}}$ and $H_{\mathrm{grad}}\!\leftarrow\! U_{\mathrm{int}}$).** One step flips spin, the other changes valley. Either order can contribute. Add the allowed contributions as complex amplitudes.
- **Two square terms ($H_{\mathrm{grad}}\!\leftarrow\! H_{\mathrm{grad}}$ and $U_{\mathrm{int}}\!\leftarrow\! U_{\mathrm{int}}$).** Two applications of $H_{\mathrm{grad}}$ flip spin back to its original value if the denominator is diagonal in spin and valley and the gradient preserves valley. This corrects diagonal energies in the model. Two applications of $U_{\mathrm{int}}$ leave spin alone and correct the valley block, including $\Delta_{\mathrm{int}}$.

![**Figure 11.1.** (a) A virtual path through the $p$ orbital in $\mathcal Q$. The gradient changes orbital and spin ($s\to p, \uparrow\to\downarrow$). The rough interface returns the electron to the ground orbital and changes valley ($p\to s, +z\to -z$). (b) The four second-order paths, drawn with the intermediate-state denominator omitted. Cross terms contribute to spin–valley coupling. Square terms correct energies or the valley block.](figures/virtual-orbital.png){#fig-virtual-orbital}

**Example 11.1. Estimating one virtual contribution.** For intermediate state $|q\rangle = |\downarrow, +z, p\rangle$, set $\langle q|H_{\mathrm{grad}}|A\rangle = 20\,\mu\mathrm{eV}$ and $\langle B|U_{\mathrm{int}}|q\rangle = 20\,\mu\mathrm{eV}$, with orbital gap $E - E_q = -1000\,\mu\mathrm{eV}$ ($-1\,\mathrm{meV}$). The contribution is

$$
\langle B|H_{\mathrm{eff}}|A\rangle_{\mathrm{via}\ q}
= \frac{\langle B|U_{\mathrm{int}}|q\rangle\langle q|H_{\mathrm{grad}}|A\rangle}{E - E_q}
= \frac{20 \times 20}{-1000} = -0.40\,\mu\mathrm{eV}.
$$

Double the orbital gap ($-2\,\mathrm{meV}$) and the contribution drops by half, to $-0.20\,\mu\mathrm{eV}$.

### Intervalley dipole moments in Hosseinkhani and Burkard (2021, 2022)

Suppose we have already calculated orbital–valley eigenstates $|g\rangle, |e\rangle$ with the interface steps and roughness included. Then the gradient term $H_{\mathrm{grad}} = \frac{g\mu_B}{2}b_\perp\,\sigma_x\otimes\xi$ gives a spin–valley matrix element $M_{\mathrm{syn}}$ that factors into three pieces. [2, 3]

$$
M_{\mathrm{syn}}
= \langle\uparrow, g\mid H_{\mathrm{grad}}\mid\downarrow, e\rangle
= \underbrace{\frac{g\mu_B}{2}\,b_\perp}_{\text{gradient coefficient}}
\times \underbrace{\langle\uparrow|\sigma_x|\downarrow\rangle}_{=\,1}
\times \underbrace{\langle g|\xi|e\rangle}_{\text{intervalley position element } r_{ge}^{(x)}}.
$$

The quantity $d_{ge} = -e\langle g|\xi|e\rangle$ is the **intervalley electric dipole moment**.

- **Flat interface.** If lateral and valley motion separate, the states have the same lateral envelope and orthogonal valley factors. Then $\langle g|\xi|e\rangle = 0 \implies M_{\mathrm{syn}} = 0$, as represented by the dotted gray curve in Figure 11.2(a).
- **Stepped or rough interface.** Mixing valley and lateral motion can make $\langle g|\xi|e\rangle$ nonzero. The diagonal entries $\langle g|\xi|g\rangle,\langle e|\xi|e\rangle$ give the density centers. The off-diagonal element also depends on wave-function overlap and relative phase. A density plot cannot determine it.
- **The two effects work together.** Interface roughness affects $\Delta_{\mathrm{int}}$, but it also determines a factor in the coupling from $b_\perp$. If $\langle g|\xi|e\rangle = 0$, this gradient-induced pathway vanishes even for a large gradient. If $|g\rangle$ and $|e\rangle$ already include the interface-induced orbital mixing, $\langle g|\xi|e\rangle$ already accounts for this virtual path. Adding the corresponding contribution from Section 11.2 would count it twice.

![**Figure 11.2.** (a) The interface can change the lateral densities. The off-diagonal dipole comes from wave-function overlap. (b) Interference between synthetic SOC $M_{\mathrm{syn}}(b_\perp)$ ($r_{ge}^{(x)} = 1.5\,\mathrm{nm}$) and intrinsic SOC $|M_{\mathrm{SOC}}| = 40\,\mathrm{neV}$. Opposite contributions cancel at $b_\perp \approx 0.46\,\mathrm{mT/nm}$.](figures/dipole-and-interference.png){#fig-dipole-and-interference}

**Example 11.2. Synthetic SOC and destructive interference.**
For $g = 2$, $\mu_B = 57.88\,\mu\mathrm{eV/T}$, transverse gradient $b_\perp = 0.50\,\mathrm{mT/nm} = 5.0\times 10^{-4}\,\mathrm{T/nm}$, and intervalley position element $|\langle g|\xi|e\rangle| = 1.0\,\mathrm{nm}$, the synthetic contribution is

$$
|M_{\mathrm{syn}}|
= \frac{2 \times 57.88\,\mu\mathrm{eV/T}}{2} \times (5.0\times 10^{-4}\,\mathrm{T/nm}) \times 1.0\,\mathrm{nm}
\simeq 0.0289\,\mu\mathrm{eV} = 28.9\,\mathrm{neV}.
$$

If the two paths connect the same resonant pair, add the intrinsic amplitude $M_{\mathrm{SOC}}$ (here $|M_{\mathrm{SOC}}|=20\,\mathrm{neV}$) before taking the magnitude $|M_{\mathrm{syn}} + M_{\mathrm{SOC}}|$. Equal signs give $48.9\,\mathrm{neV}$ and opposite signs give $8.9\,\mathrm{neV}$. The EDSR Rabi frequency also uses the applied electric drive and its transition dipole between the qubit states. Hosseinkhani and Burkard (2022) showed that the interface and gradient pathways can cancel in the EDSR amplitude and weaken the drive. [3]

> **Microscopic models.** Chapters 7–10 use a one-band effective-mass model with common envelope $F(\mathbf r)$. To compute valley–orbital mixing such as $\langle g|\xi|e\rangle$, one can use atomistic tight binding or the less expensive two-band $\mathbf k\cdot\mathbf p$ approach. The latter couples the two conduction bands $\Delta_1, \Delta_2'$ that are degenerate at the silicon zone-boundary $X$ point ($k_z = 2\pi/a_0$). Salamone et al. (2026) obtained $E_{\mathrm{VS}}$, valley–orbital mixing, and dipole matrix elements comparable to tight binding with a two-band $\mathbf k\cdot\mathbf p$ model. [7]


## 11.4 The two-level resonant block of the four-level Hamiltonian {#sec-four-state-resonance}

Now write the projected $4\times 4$ Hamiltonian in product order $(|\uparrow, e\rangle,\, |\uparrow, g\rangle,\, |\downarrow, e\rangle,\, |\downarrow, g\rangle)$. Denote the sum of the splittings by $\Sigma = E_Z + E_{\mathrm{VS}}$ and their difference by $\delta = E_Z - E_{\mathrm{VS}}$. Without coupling, the entries in that order are $+\Sigma/2$, $+\delta/2$, $-\delta/2$, and $-\Sigma/2$.

Include the elements $w_{jk} = w_{kj}^*$ and $M = \langle\uparrow, g|H_{\mathrm{sv}}^{\mathrm{proj}}|\downarrow, e\rangle$ of the projected coupling $H_{\mathrm{sv}}^{\mathrm{proj}}$ to obtain the $4\times 4$ matrix $H_4$.

$$
H_4 =
\begin{pmatrix}
+\Sigma/2 + w_{11} & w_{12} & w_{13} & w_{14}\\
w_{12}^* & +\delta/2 + w_{22} & M & w_{24}\\
w_{13}^* & M^* & -\delta/2 + w_{33} & w_{34}\\
w_{14}^* & w_{24}^* & w_{34}^* & -\Sigma/2 + w_{44}
\end{pmatrix}.
$$

![**Figure 11.3.** (a) Four levels for $E_Z = 50\,\mu\mathrm{eV}$ and $|M| = 2\,\mu\mathrm{eV}$. The outer states $|\uparrow,e\rangle$ ($+\Sigma/2$) and $|\downarrow,g\rangle$ ($-\Sigma/2$) remain far from resonance. The middle pair $|\uparrow,g\rangle, |\downarrow,e\rangle$ meets at $\delta = 0$ and opens a gap $2|M| = 4\,\mu\mathrm{eV}$. (b) The middle $2\times 2$ block $H_{\mathrm{res}}$ (teal box) in the $4\times 4$ matrix $H_4$.](figures/four-levels.png){#fig-four-levels}

Why does only $\{|\uparrow, g\rangle, |\downarrow, e\rangle\}$ come into resonance? Since $E_Z > 0, E_{\mathrm{VS}} > 0$, row 1 ($|\uparrow, e\rangle$) has the highest bare energy $+\Sigma/2$, and row 4 ($|\downarrow, g\rangle$) the lowest $-\Sigma/2$. Rows 2 ($|\uparrow, g\rangle$) and 3 ($|\downarrow, e\rangle$) both approach zero at $E_Z \approx E_{\mathrm{VS}}$.

If the couplings to the outer levels are weak compared with their actual separation from the resonant pair, keep the middle $2\times 2$ block of $H_4$. Remove the common mean energy $(w_{22}+w_{33})/2$ to find an effective $2\times 2$ Hamiltonian $H_{\mathrm{res}}$. [4, 5]

$$
H_{\mathrm{res}}
= \begin{pmatrix} +\delta_{\mathrm{eff}}/2 & M \\ M^* & -\delta_{\mathrm{eff}}/2 \end{pmatrix}
= \frac{\delta_{\mathrm{eff}}}{2}\,\eta_z + \operatorname{Re}M\,\eta_x - \operatorname{Im}M\,\eta_y,
$$

$$
\delta_{\mathrm{eff}} = (E_Z - E_{\mathrm{VS}}) + (w_{22} - w_{33}),
\qquad
M = \langle\uparrow, g\mid H_{\mathrm{sv}}^{\mathrm{proj}}\mid\downarrow, e\rangle .
$$

The Pauli matrices $\eta_x, \eta_y, \eta_z$ act in the selected pair $\{|\uparrow, g\rangle, |\downarrow, e\rangle\}$. Diagonalize $H_{\mathrm{res}}$ to get the eigenenergy separation.

$$
\boxed{G = \sqrt{\delta_{\mathrm{eff}}^2 + 4|M|^2},
\qquad
\text{Gap at resonance }(\delta_{\mathrm{eff}} = 0) = 2|M|.}
$$


## 11.5 Longitudinal shifts and transverse flips in a four-level model {#sec-longitudinal-and-transverse}

Expand any four-level Hermitian Hamiltonian in 16 tensor products of spin matrices $\sigma_i$ ($i=0,x,y,z$) and valley matrices $\tau_j$ ($j=0,x,y,z$), with $\sigma_0 = I_s$ and $\tau_0 = I_v$.

$$
H_{\mathrm{eff}}(X) = \sum_{i=0,x,y,z}\sum_{j=0,x,y,z} c_{ij}(X)\,\sigma_i \otimes \tau_j .
$$

- $c_{00}$ (one term): common energy.
- $c_{i0}$ (three, $i\neq 0$): spin-only terms such as the Zeeman term.
- $c_{0j}$ (three, $j\neq 0$): valley-only terms such as $\Delta_{\mathrm{int}}$.
- $c_{ij}$ (nine, $i, j\neq 0$): joint spin–valley operators. The Hermitian expansion has real coefficients $c_{ij}$.

The list of allowed products only defines a parametrization. Assigning $c_{ij}(X)$ requires a physical derivation or data. Assuming $\lambda\sigma_x\otimes\tau_x$ without either gives no predictive content. A basis change transforms the operators, so specify the basis before interpreting a symbol such as $\sigma_x\otimes\tau_x$.

### Two different operators: $\tau_z$ and $\tau_z^{\mathrm{eig}}$

Keep track of the superscript on the valley Pauli matrices.

- **$\tau_z$ (no superscript)** is diagonal in the bare-valley basis $\{|+z\rangle, |-z\rangle\}$ ($|+z\rangle\langle +z| - |-z\rangle\langle -z|$).
- **$\tau_z^{\mathrm{eig}}$ (superscript eig)** is diagonal in the instantaneous eigenbasis $\{|e\rangle, |g\rangle\}$ ($|e\rangle\langle e| - |g\rangle\langle g|$). In the fixed basis it is $\tau_z^{\mathrm{eig}} = \cos\phi_v\,\tau_x - \sin\phi_v\,\tau_y$.

### Does the SpinBus term $\sigma_z\otimes\tau_x$ flip spin?

Equation (5) of Künne et al. (2024) includes the complex coupling $\Delta_x, \Delta_y$ and a valley term $\kappa_x, \kappa_y$ multiplied by spin $\sigma_z$. Restore the identities $I_s, I_v$ to write the $4\times 4$ tensor product below. In our convention the upper-right valley entry corresponds to $\Delta_x - i\Delta_y$. [6]

$$
H_{\mathrm{SpinBus}} \supset
\frac{E_Z}{2}\,\sigma_z\otimes I_v
+ I_s\otimes(\Delta_x\tau_x + \Delta_y\tau_y)
+ \sigma_z\otimes(\kappa_x\tau_x + \kappa_y\tau_y).
$$

Keep only the $x$ component ($\Delta_x > 0, \Delta_y = \kappa_y = 0$) and go to the valley eigenbasis $\{|e\rangle, |g\rangle\}$. The matrix $\tau_x$ becomes $\tau_z^{\mathrm{eig}}$. The full Hamiltonian is then diagonal.

$$
H_{\mathrm{SpinBus}}^{(\mathrm{eig})}
= \Delta_x\,(I_s\otimes\tau_z^{\mathrm{eig}})
+ \sigma_z\otimes\left(\frac{E_Z}{2}\,I_v + \kappa_x\,\tau_z^{\mathrm{eig}}\right) .
$$

Insert $\tau_z^{\mathrm{eig}} = \pm 1$ for the two valleys.

- **Excited valley $|e\rangle$ ($\tau_z^{\mathrm{eig}} = +1$).** The spin Hamiltonian is $(E_Z/2 + \kappa_x)\sigma_z$, giving a Zeeman splitting of $E_Z + 2\kappa_x$.
- **Ground valley $|g\rangle$ ($\tau_z^{\mathrm{eig}} = -1$).** The spin Hamiltonian is $(E_Z/2 - \kappa_x)\sigma_z$, giving a Zeeman splitting of $E_Z - 2\kappa_x$.

The term $\kappa_x\,\sigma_z\otimes\tau_x$ produces valley-dependent spin splitting. The effective $g$ factors and spin precession frequencies then depend on the valley. The difference in Zeeman splittings is $E_Z^{(e)}-E_Z^{(g)}=4\kappa_x$. Its spin factor $\sigma_z$ is diagonal, giving $\langle\uparrow|\sigma_z|\downarrow\rangle = 0$, so the flip matrix element $M$ is zero. Even if $\boldsymbol\kappa$ and $\boldsymbol\Delta$ are not parallel and a term $\sigma_z\otimes\tau_x^{\mathrm{eig}}$ appears in the valley basis, the spin factor $\sigma_z$ still gives $M = 0$.

To get $M \neq 0$ and open $2|M|$, a term such as $\lambda\,\sigma_x\otimes\tau_x^{\mathrm{eig}}$ needs a transverse spin operator $\sigma_x, \sigma_y$ and a valley off-diagonal operator $\tau_x^{\mathrm{eig}}, \tau_y^{\mathrm{eig}}$. The full SpinBus equation contains separate transverse spin terms.

![**Figure 11.4.** Longitudinal and transverse terms ($E_Z = 50\,\mu\mathrm{eV}$). (a) The term $\kappa_x\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$ ($\kappa_x = 2\,\mu\mathrm{eV}$) changes the splittings to $E_Z \pm 2\kappa_x$. Since $M = 0$, the levels cross at $E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$. (b) The transverse term $\lambda\,\sigma_x\otimes\tau_x^{\mathrm{eig}}$ ($|M| = 2\,\mu\mathrm{eV}$) mixes the states and opens $2|M| = 4\,\mu\mathrm{eV}$.](figures/spinbus-vs-flipflop.png){#fig-spinbus-vs-flipflop}

**Example 11.3. Energies with the longitudinal SpinBus term.** Use $E_Z = 50\,\mu\mathrm{eV}$, $\Delta_x = 20\,\mu\mathrm{eV}$ ($E_{\mathrm{VS}} = 40\,\mu\mathrm{eV}$), and $\kappa_x = 0.5\,\mu\mathrm{eV}$.

- **Excited valley.** The spin-up energy is $+25 + 20 + 0.5 = +45.5\,\mu\mathrm{eV}$ and the spin-down energy is $-25 + 20 - 0.5 = -5.5\,\mu\mathrm{eV}$. Their difference is $51.0\,\mu\mathrm{eV}$.
- **Ground valley.** The spin-up energy is $+25 - 20 - 0.5 = +4.5\,\mu\mathrm{eV}$ and the spin-down energy is $-25 - 20 + 0.5 = -44.5\,\mu\mathrm{eV}$. Their difference is $49.0\,\mu\mathrm{eV}$.

The difference in splittings is $2.0\,\mu\mathrm{eV}$ ($=4\kappa_x$). Because $M = 0$ there is no flip pathway between $|\uparrow, g\rangle$ and $|\downarrow, e\rangle$.

### Correlations from the same interface

The complex coupling $\Delta_{\mathrm{int}}(X)$, intervalley dipole and resonance element $M(X)$, and valley-dependent $g$ factor coefficient $g_v(X)$ ($\kappa_x, \kappa_y$) can all depend on the same steps and alloy disorder. Some also depend on variables such as magnetic-field gradients. Simulations that sample $\Delta_{\mathrm{int}}(X)$, $M(X)$, and $g_v(X)$ independently make an additional assumption. Their joint distribution needs microscopic calculations or device data. [2, 3, 6]


## 11.6 Resonant mixing and the stationary-dot relaxation hot spot {#sec-static-hot-spot}

Gate noise or lattice vibrations (phonons) can couple to the position $\xi$ without acting directly on spin. Then $\langle\downarrow, g|H_{\mathrm{noise}}|\uparrow, g\rangle = 0$ for pure product states. Yet when $E_Z \approx E_{\mathrm{VS}}$ in a stationary silicon dot, $T_1$ can fall sharply. This is the **spin-relaxation hot spot** observed by Yang et al. (2013) and analyzed by Huang and Hu (2014). [4, 5]

### 1. Spin and valley mix

Away from resonance ($|\delta_{\mathrm{eff}}| \gg |M|$), apply first-order nondegenerate perturbation theory $|n\rangle \simeq |n^{(0)}\rangle + \sum_{k\neq n}\frac{\langle k^{(0)}|V|n^{(0)}\rangle}{E_n^{(0)}-E_k^{(0)}}|k^{(0)}\rangle$ to $A = |\uparrow, g\rangle$, $B = |\downarrow, e\rangle$, and $V = H_{\mathrm{sv}}^{\mathrm{proj}}$. With $E_A - E_B = \delta_{\mathrm{eff}}$ and $\langle B|H_{\mathrm{sv}}^{\mathrm{proj}}|A\rangle = M^*$, the eigenstate $|\widetilde{\uparrow, g}\rangle$ near $|\uparrow, g\rangle$ gains a component $|\downarrow, e\rangle$ with the opposite spin $\downarrow$.

$$
|i\rangle = |\widetilde{\uparrow, g}\rangle
\simeq |\uparrow, g\rangle + \frac{M^*}{\delta_{\mathrm{eff}}}\,|\downarrow, e\rangle .
$$

### 2. The admixture opens a valley relaxation channel

For electrical noise or phonons coupling through $H_{\mathrm{env}} = \xi \otimes F$, consider the transition from $|i\rangle$ to the absolute ground state $|f\rangle = |\downarrow, g\rangle$.

$$
\langle\downarrow, g\mid \xi \mid i\rangle
\simeq \underbrace{\langle\downarrow, g\mid \xi \mid\uparrow, g\rangle}_{=\,0\text{ (different spins)}}
+ \frac{M^*}{\delta_{\mathrm{eff}}}\underbrace{\langle\downarrow, g\mid \xi \mid\downarrow, e\rangle}_{\neq\,0\text{ (same spin, valley relaxation)}}.
$$

- **Why can $|\downarrow, e\rangle \to |\downarrow, g\rangle$ relax?** Both states have spin $\downarrow$. The interface-induced dipole $\langle g|\xi|e\rangle \neq 0$ can couple directly to electrical or phonon fluctuations.
- **Where does the faster channel enter?** Valley relaxation can be faster than spin relaxation, depending on the matrix element and bath spectrum. Operation normally starts in the lowest valley $|\uparrow, g\rangle$. The spin excitation $|\uparrow, g\rangle$ can decay because its eigenstate borrows a component of $|\downarrow, e\rangle$ with an allowed valley relaxation channel.
- **How can an eigenstate that's 99% $|\uparrow, g\rangle$ decay to $|\downarrow, g\rangle$?** An isolated eigenstate keeps its populations, and a product-state preparation can oscillate reversibly. With a bath and $k_BT\ll E_i-E_f$, thermal re-excitation can be neglected. At weak coupling, Fermi's golden rule gives the downward rate $\Gamma_1 = 1/T_1$. [4]

$$
\Gamma_{i\to f} = \frac{1}{T_1}
= \frac{2\pi}{\hbar}\left|\langle f\mid \xi \mid i\rangle\right|^2
\sum_\nu |\langle\nu|F|0\rangle|^2\,\delta_{\mathrm D}(E_i - E_f - E_\nu + E_0)
 .
$$

With just this channel, $\Gamma_{i\to f}\simeq w_B\,\Gamma_v(\omega_{if})$. The rate $\Gamma_v(\omega_{if})$ uses the valley matrix element and the bath spectrum at the actual emission frequency $\omega_{if}=(E_i-E_f)/\hbar$. Equating it to a separately measured rate in the uncoupled valley problem requires a nearly constant spectrum over the frequency range. With a constant downward rate, the initial population falls as $e^{-t/T_1}$.

### 3. Exact mixing at the hot spot

Perturbation theory fails as $\delta_{\mathrm{eff}}$ approaches zero. Diagonalize $H_{\mathrm{res}}$ of Section 11.4. The weight of $|\downarrow, e\rangle$ on the lower and upper branches is $(1 + \delta_{\mathrm{eff}}/G)/2$ and $(1 - \delta_{\mathrm{eff}}/G)/2$, respectively ($G = \sqrt{\delta_{\mathrm{eff}}^2 + 4|M|^2}$). At $\delta_{\mathrm{eff}} = 0$ with $M\ne0$, both weights are $1/2$. With one dominant channel and a flat bath spectrum, $\Gamma_1\simeq\Gamma_v/2$ as in Figure 11.5(c). Follow a single energy branch through resonance and its character changes from spin to valley.

Even with constant $M$, the decreasing detuning concentrates mixing near resonance. The resulting peak comes from the eigenstate weights. There is no need to impose a Gaussian envelope on $M$. [4]

![**Figure 11.5.** (a) Exact $|\downarrow,e\rangle$ weights on the two branches versus $\delta_{\mathrm{eff}}/|M|$. Both reach $0.5$ at resonance. (b) Mixing by $M$ and a phonon-assisted decay $\Gamma_v$. (c) For the branch with greater spin character, $\Gamma_1 / \Gamma_v$ in the one-channel, flat-spectrum model. The perturbative result $(|M|/\delta_{\mathrm{eff}})^2$ (dashed) works far away. Exact diagonalization saturates at $1/2$ on resonance.](figures/mixing-and-relaxation.png){#fig-mixing-and-relaxation}

> **One quantum jump and an ensemble $e^{-t/T_1}$ curve.** In the phonon-emission picture, a single electron can jump to $|\downarrow, g\rangle$ at a random time, emitting energy $E_Z$. The exponential $e^{-t/T_1}$ describes the average density matrix $\rho(t)$ over repeated preparations. Starting in $|\uparrow\rangle$ ($z=+1$) at low temperature, a fraction $e^{-t/T_1}$ has not jumped and $1 - e^{-t/T_1}$ has. The result is $z(t) = 2e^{-t/T_1} - 1$. The Bloch vector passes through the interior with radius $< 1$, crosses the origin $z = 0$ at $t = T_1 \ln 2$, and approaches the pure ground-state pole $z = -1$ as $t \gg T_1$.

**Example 11.4. How far does $T_1$ fall?** Use $|M| = 0.40\,\mu\mathrm{eV}$ and an approximately constant valley relaxation rate $\Gamma_v = 1.0\times 10^8\,\mathrm{s}^{-1}$ ($T_{1,v} = 10\,\mathrm{ns}$) over the emission frequencies. As detuning $\delta_{\mathrm{eff}}$ shrinks, compare admixture $|\downarrow, e\rangle$ and lifetime $T_1 \approx (w_B \Gamma_v)^{-1}$.

| Detuning $\delta_{\mathrm{eff}}$ | Gap $G$ | Perturbative $(|M|/\delta_{\mathrm{eff}})^2$ | Exact weight $w_B$ | Spin lifetime $T_1$ |
|---:|---:|---:|---:|---:|
| $8.0\,\mu\mathrm{eV}$ | $8.04\,\mu\mathrm{eV}$ | $0.250\%$ | $0.248\%$ | $4030\,\mathrm{ns}$ ($4.0\,\mu\mathrm{s}$) |
| $2.0\,\mu\mathrm{eV}$ | $2.15\,\mu\mathrm{eV}$ | $4.00\%$ | $3.58\%$ | $280\,\mathrm{ns}$ |
| $0.4\,\mu\mathrm{eV}$ | $0.89\,\mu\mathrm{eV}$ | $100\%$ (breakdown) | $27.6\%$ | $36.2\,\mathrm{ns}$ |
| $0.0\,\mu\mathrm{eV}$ (resonance) | $0.80\,\mu\mathrm{eV}$ | $\infty$ (breakdown) | $50.0\%$ | $20.0\,\mathrm{ns}$ |

At $8.0\,\mu\mathrm{eV}$ the lifetime is about $4\,\mu\mathrm{s}$, falling to $20\,\mathrm{ns}$ on resonance, a factor of about 200. After $T_1$, the initial state's population is about $37\%$.

Chapter 12 takes the block $H_{\mathrm{res}}$ and coupling $M$ on a shuttle past two sides of a low-gap pocket. The phases accumulated between the two resonances can affect the final population.


## Concept Checks

1. What two problems arise when you simply assume $\lambda\,\sigma_x\otimes\tau_x$ for $H_{\mathrm{sv}}^{\mathrm{proj}}$?
2. The SpinBus term $\kappa_x\,\sigma_z\otimes\tau_x$ changes spin splitting between valleys. Does it open a flip-flop gap at $E_Z = E_{\mathrm{VS}}$?
3. Can we attribute $\Delta_{\mathrm{int}}$ to interface roughness and treat the coupling $M$ from gradient $b_\perp$ as independent?
4. Why can the relaxation rate peak even without multiplying $M$ by a Gaussian?

**Answer 1.** A parametrization requires evidence or a projection of mechanisms such as intrinsic SOC or gradient $\times$ intervalley dipole. The meaning of $\sigma_x\otimes\tau_x$ also depends on the basis.

**Answer 2.** In the eigenbasis the term $\kappa_x\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$ changes splittings to $E_Z \pm 2\kappa_x$. The spin factor $\sigma_z$ is diagonal, giving $\langle\uparrow|\sigma_z|\downarrow\rangle = 0$, so $M$ vanishes.

**Answer 3.** The synthetic coupling $M_{\mathrm{syn}} = \frac{g\mu_B}{2}b_\perp \langle g|\xi|e\rangle$ contains the interface-dependent position element. When $\langle g|\xi|e\rangle = 0$, the gradient pathway vanishes. Disorder can affect $\Delta_{\mathrm{int}}$, $M$, and $g_v$ together.

**Answer 4.** The perturbative amplitude has denominator $\delta_{\mathrm{eff}} = E_Z - E_{\mathrm{VS}}$. Even at constant $M$, exact $|\downarrow, e\rangle$ mixing grows to $50\%$ per eigenstate at resonance. The allowed valley decay channel then produces the peak.

## Problems

**Problem 1. Interference of virtual paths.** The direct term is zero. Two paths have denominator $E - E_q = -1000\,\mu\mathrm{eV}$ and numerator products $+400\,(\mu\mathrm{eV})^2$ and $-300\,(\mu\mathrm{eV})^2$.
(a) Add their contributions to get $M$ and the gap $2|M|$.
(b) Double the orbital gap ($E - E_q = -2000\,\mu\mathrm{eV}$) at fixed numerators. What happens to $M$ and the gap?

**Problem 2. Cancellation between synthetic and intrinsic SOC.** Take position matrix element $\langle g|\xi|e\rangle = 1.5\,\mathrm{nm}$ and intrinsic resonance element $M_{\mathrm{SOC}} = -40\,\mathrm{neV}$ ($g = 2$, $\mu_B = 57.88\,\mu\mathrm{eV/T}$).
(a) For $b_\perp = 0.80\,\mathrm{mT/nm}$, find $M_{\mathrm{syn}}$, $|M_{\mathrm{tot}}| = |M_{\mathrm{syn}} + M_{\mathrm{SOC}}|$, and $2|M_{\mathrm{tot}}|$.
(b) What $b_\perp$ ($\mathrm{mT/nm}$) gives perfect cancellation $M_{\mathrm{tot}} = 0$?

**Problem 3. Diagonal shifts $w_{22}, w_{33}$ and complex coupling $M$.** In the $4\times 4$ model of Section 11.4, take $E_Z = 50\,\mu\mathrm{eV}$ and $E_{\mathrm{VS}} = 48\,\mu\mathrm{eV}$, corrections $w_{22} = -0.5\,\mu\mathrm{eV}$ and $w_{33} = +0.5\,\mu\mathrm{eV}$, and coupling $M = (0.6 + 0.8i)\,\mu\mathrm{eV}$.
(a) Find $\delta_{\mathrm{eff}}$ and the gap $G$.
(b) Holding $E_Z$ and $w_{22}, w_{33}$ fixed, find $E_{\mathrm{VS}}$ at $\delta_{\mathrm{eff}} = 0$ and the minimum gap.

**Problem 4. Zeeman-frequency difference in the SpinBus model.** Take $E_Z = 40\,\mu\mathrm{eV}$ and $\kappa_x = 0.020\,\mu\mathrm{eV}$ ($20\,\mathrm{neV}$).
(a) Find $E_Z^{(e)}, E_Z^{(g)}$ and their difference $\Delta E_Z = E_Z^{(e)} - E_Z^{(g)}$ for $|e\rangle$ and $|g\rangle$.
(b) Use $h = 2\pi\hbar \simeq 4.136\,\mu\mathrm{eV\cdot ns}$ to find the frequency difference $\Delta f_Z = \Delta E_Z / h$ in MHz.

**Problem 5. Weak mixing and the hot spot.** Use $|M| = 0.40\,\mu\mathrm{eV}$ and compare $\delta_{\mathrm{eff}} = 8.0\,\mu\mathrm{eV}$ with $\delta_{\mathrm{eff}} = 0$.
(a) At $\delta_{\mathrm{eff}} = 8.0\,\mu\mathrm{eV}$ find the weight of $|\downarrow, e\rangle$ in the eigenstate near $|\uparrow, g\rangle$, perturbatively and exactly.
(b) For one dominant channel and a nearly constant spectrum, how much larger is $\Gamma_1(\delta_{\mathrm{eff}}=0)$ on resonance than at $\delta_{\mathrm{eff}} = 8.0\,\mu\mathrm{eV}$?

**Problem 6. Ensemble $T_1$ decay and purity.** Start at low temperature in $|\uparrow\rangle$ ($z(0) = +1$) and allow only $T_1$ relaxation. The $z$ component is $z(t) = 2e^{-t/T_1} - 1$ and the purity is $\operatorname{Tr}(\rho^2) = \frac{1 + z(t)^2}{2}$.
(a) Find $t$ at the origin $z = 0$ and the purity there.
(b) At $t = T_1$ find $z(T_1)$ and $\operatorname{Tr}(\rho^2)$.


~~~{=latex}
\Needspace{58mm}
~~~

### Solutions

**Solution 1.**

(a) Add the two path amplitudes.
$$
M = \frac{+400}{-1000} + \frac{-300}{-1000} = -0.40 + 0.30 = -0.10\,\mu\mathrm{eV}.
$$
The minimum gap is $2|M| = 0.20\,\mu\mathrm{eV}$.

(b) Double the denominator to $-2000\,\mu\mathrm{eV}$. The amplitudes halve, giving $M = -0.20 + 0.15 = -0.05\,\mu\mathrm{eV}$ and minimum gap $2|M| = 0.10\,\mu\mathrm{eV}$.

**Solution 2.**

(a) With $g\mu_B/2 = 57.88\,\mu\mathrm{eV/T}$, substitute $b_\perp = 0.80\times 10^{-3}\,\mathrm{T/nm}$:
$$
M_{\mathrm{syn}} = 57.88 \times (0.80\times 10^{-3}) \times 1.5 \simeq +0.06946\,\mu\mathrm{eV} = +69.46\,\mathrm{neV}.
$$
Add the intrinsic amplitude $-40\,\mathrm{neV}$ to get $M_{\mathrm{tot}} \simeq (69.46 - 40.0)\,\mathrm{neV} = +29.46\,\mathrm{neV}$ and gap $2|M_{\mathrm{tot}}| \simeq 58.9\,\mathrm{neV}$.

(b) Solve $M_{\mathrm{syn}} = +40\,\mathrm{neV} = 0.040\,\mu\mathrm{eV}$:
$$
b_\perp = \frac{0.040\,\mu\mathrm{eV}}{57.88\,\mu\mathrm{eV/T} \times 1.5\,\mathrm{nm}}
\simeq 4.61 \times 10^{-4}\,\mathrm{T/nm} = 0.461\,\mathrm{mT/nm}.
$$

**Solution 3.**

(a) The bare detuning is $\delta = E_Z - E_{\mathrm{VS}} = 50 - 48 = +2.0\,\mu\mathrm{eV}$. Include the shifts:
$$
\delta_{\mathrm{eff}} = \delta + w_{22} - w_{33} = 2.0 + (-0.5 - 0.5) = +1.0\,\mu\mathrm{eV}.
$$
The coupling magnitude $|M| = \sqrt{0.6^2 + 0.8^2} = 1.0\,\mu\mathrm{eV}$ gives gap $G = \sqrt{1.0^2 + 4(1.0)^2} = \sqrt{5} \simeq 2.24\,\mu\mathrm{eV}$.

(b) Resonance occurs at $\delta_{\mathrm{eff}} = E_Z - E_{\mathrm{VS}} - 1.0 = 0 \implies E_{\mathrm{VS}} = 49.0\,\mu\mathrm{eV}$ with gap $2|M| = 2.0\,\mu\mathrm{eV}$.

**Solution 4.**

(a) $E_Z^{(e)} = E_Z + 2\kappa_x = 40.04\,\mu\mathrm{eV}$ and $E_Z^{(g)} = E_Z - 2\kappa_x = 39.96\,\mu\mathrm{eV}$. The difference is $\Delta E_Z = 4\kappa_x = 0.080\,\mu\mathrm{eV}$ ($80\,\mathrm{neV}$).

(b) The Larmor frequency difference is
$$
\Delta f_Z = \frac{0.080\,\mu\mathrm{eV}}{4.136\,\mu\mathrm{eV\cdot ns}} \simeq 0.0193\,\mathrm{GHz} = 19.3\,\mathrm{MHz}.
$$
Even a stay of $26\,\mathrm{ns}$ in the excited valley adds phase $\pi$ ($180^\circ$) relative to the ground-valley path.

**Solution 5.**

(a) Perturbation theory gives $(|M|/\delta_{\mathrm{eff}})^2 = (0.40/8.0)^2 = 0.05^2 = 0.0025$ ($0.250\%$). For $\delta_{\mathrm{eff}} > 0$ the upper branch is close to $|\uparrow, g\rangle$. The exact result is
$$
w_B = \frac{1}{2}\!\left(1 - \frac{8.0}{\sqrt{8.0^2 + 4(0.40)^2}}\right) \simeq 0.00248\;(0.248\%).
$$

(b) At resonance $w_B = 0.500$ ($50\%$). Using the same valley rate and the unrounded off-resonance weight gives a ratio of about $201.5$.

~~~{=latex}
\Needspace{40mm}
~~~

**Solution 6.**

(a) $z(t) = 2e^{-t/T_1} - 1 = 0 \implies e^{-t/T_1} = 1/2 \implies t = T_1 \ln 2 \simeq 0.693\,T_1$. The purity $\operatorname{Tr}(\rho^2) = (1 + 0)/2 = 0.500$ is the minimum for a two-level state.

(b) At $t = T_1$, $z(T_1) = 2e^{-1} - 1 \simeq -0.264$. The purity $\operatorname{Tr}(\rho^2) = (1 + (-0.264)^2)/2 \simeq 0.535$ rises toward the pure ground state.

### References

1. P.-O. Löwdin, *Journal of Chemical Physics* **19**, 1396–1401 (1951). Subspace projection and effective Hamiltonians. [DOI](https://doi.org/10.1063/1.1748067)
2. A. Hosseinkhani and G. Burkard, *Physical Review B* **104**, 085309 (2021). Interface steps, intervalley dipoles, and spin–valley mixing. [DOI](https://doi.org/10.1103/PhysRevB.104.085309)
3. A. Hosseinkhani and G. Burkard, *Physical Review B* **106**, 075415 (2022). Interference of synthetic and intrinsic SOC. [DOI](https://doi.org/10.1103/PhysRevB.106.075415)
4. P. Huang and X. Hu, *Physical Review B* **90**, 235315 (2014). Spin–valley mixing and electrical-noise-induced relaxation hot spots. [DOI](https://doi.org/10.1103/PhysRevB.90.235315)
5. C. H. Yang et al., *Nature Communications* **4**, 2069 (2013). Tuning valley splitting and spin-relaxation hot spots. [DOI](https://doi.org/10.1038/ncomms3069)
6. M. Künne et al., *Nature Communications* **15**, 4977 (2024). SpinBus Hamiltonian and valley-dependent spin splitting, Eq. (5). [DOI](https://doi.org/10.1038/s41467-024-49182-4)
7. T. Salamone et al., *Physical Review B* **113**, 115304 (2026). Two-band $\mathbf k\cdot\mathbf p$ model and intervalley dipole matrix elements. [DOI](https://doi.org/10.1103/vhwf-qbnc)
