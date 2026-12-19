---
title: "Notation, Bases, and Units"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Appendix B"
---

# Appendix B. Notation, Bases, and Units

Before comparing a paper with a simulation, check basis order, matrix-element placement, signs, and units. Here are the conventions for Chapters 1–5, 7–14, and Appendix A. At the end we compute the same probability in three bases and verify a four-level partial trace.

## B.1 Coordinates and bases {#sec-b-bases}

| Symbol | Meaning | Where to look |
|-----------------|----------------------------------------------------------|-----------------|
| $\mathbf r=(x,y,z)$ | Laboratory or crystal coordinates. In the examples, $z$ is the growth axis [001]. | Chapters 7 and 11 |
| $X,\ X(t)$ | Dot-center position along a path. $v=\dot X$ is its signed velocity. | Chapters 7–14 |
| $\xi = x - X$ | Lateral electron position relative to the dot center $X$. | Chapter 11 |
| $\lvert+z\rangle,\lvert-z\rangle$ | Fixed bare-valley labels near $\pm k_0$ along the growth axis. | Chapters 7–10 and 14 |
| $\lvert e(X)\rangle,\lvert g(X)\rangle$ | Excited and ground valley eigenstates at $X$, with columns ordered $(e,g)$. | Chapters 9 and 11–14 |
| $\lvert\uparrow\rangle,\lvert\downarrow\rangle$ | Spin states on the specified axis. For $g>0$ silicon, $\uparrow$ is the higher spin energy ($+E_Z/2$) and $\downarrow$ is the ground state ($-E_Z/2$). | Chapters 1–5 and 11–14 |
| $\lvert 0\rangle,\lvert 1\rangle$ | Logical qubit labels in Part I circuits: $\lvert 0\rangle\equiv\lvert\downarrow\rangle$ (ground) and $\lvert 1\rangle\equiv\lvert\uparrow\rangle$ (excited). | Chapters 1–5 |
| $\mathcal P,\ \mathcal Q$ | The low-energy subspace ($\dim\mathcal P=4$) and its orthogonal complement, with projectors $P,Q$ and $P+Q=I$. | Chapter 11 |

**Spin and growth axes.** The label $\pm z$ in a valley ket belongs to the crystal. The Zeeman term sets the local spin axis. For scalar $g$, the axis can turn as $\mathbf B(X)$ turns. Chapter 14 fixes the spin axis, so its moving basis changes only the valley coordinates.

**Zeeman sign and logical-qubit mapping.** Because an electron carries negative charge ($-e$), its spin magnetic moment $\boldsymbol\mu_s$ is antiparallel to its spin angular momentum. Taking the local magnetic field $\mathbf B$ as the $+z$ quantization axis gives $H_Z = -\boldsymbol\mu_s\cdot\mathbf B = +\frac{1}{2}g\mu_B B_0\,\sigma_z = +\frac{E_Z}{2}\,\sigma_z$. For silicon electrons ($g\simeq +2>0$), $\lvert\downarrow\rangle$ ($\sigma_z=-1$) is the ground state and $\lvert\uparrow\rangle$ ($\sigma_z=+1$) is the excited state, whereas in GaAs ($g\simeq -0.44<0$) the energy ordering is reversed. Throughout these notes, all matrices and Pauli operators ($\sigma_i$) keep the physical spin eigenbasis order $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$ so that $H_Z=+(E_Z/2)\sigma_z$ and $\dot{\mathbf r}=\boldsymbol\omega_L\times\mathbf r$ ($\boldsymbol\omega_L=\frac{g\mu_B}{\hbar}\mathbf B$) hold uniformly; in Part I circuit notation, the ground state is written $\lvert 0\rangle\equiv\lvert\downarrow\rangle$ and the excited state $\lvert 1\rangle\equiv\lvert\uparrow\rangle$. Pauli operators are distinguished as $\sigma_i$ (spin), $\tau_i^{\mathrm{ch}}$ (left/right charge), $\tau_i^{\mathrm S}$ (singlet charge block), and $\tau_i$ (valley).

| Convention | Matrix basis order | Zeeman Hamiltonian ($g>0$ Si) | Logical mapping | Literature check |
|:---|:---|:---|:---|:---|
| **Standard in these notes** | $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$ | $H_Z=+\frac{E_Z}{2}\sigma_z$ ($\lvert\downarrow\rangle$ ground) | $\lvert 0\rangle=\lvert\downarrow\rangle,\;\lvert 1\rangle=\lvert\uparrow\rangle$ | Single-qubit CZ fix for $U_{ZZ}(\pi)$ is $R_z(+\pi/2)$ |
| **Ground-first matrix convention** | $(\lvert 0\rangle,\lvert 1\rangle)=(\lvert\downarrow\rangle,\lvert\uparrow\rangle)$ | $H_Z=-\frac{E_Z}{2}Z$ | $\lvert 0\rangle=(1,0)^{\mathsf T}$ | Flips $Z$-rotation and CZ phase-correction signs |
| **GaAs literature ($g<0$)** | $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$ | $\lvert\uparrow\rangle$ is the ground state | Check each paper | Ground/excited spin labels reversed relative to Si |


**Four-component order.** Spin is the outer index and valley the inner index in $\text{spin}\otimes\text{valley}$. NumPy starts at zero. To make valley the outer index, apply $(0,2,1,3)$ to either order below.

| Index | Fixed-valley product basis ($\mathcal B_{\mathrm{fixed}}$) | Instantaneous-valley product basis |
|:------:|:------------------------------------------------|:-------------------------------|
| 0 | $\lvert\uparrow,+z\rangle$ | $\lvert\uparrow,e\rangle$ |
| 1 | $\lvert\uparrow,-z\rangle$ | $\lvert\uparrow,g\rangle$ ($=A$) |
| 2 | $\lvert\downarrow,+z\rangle$ | $\lvert\downarrow,e\rangle$ ($=B$) |
| 3 | $\lvert\downarrow,-z\rangle$ | $\lvert\downarrow,g\rangle$ |

Put the two valley eigenvectors in the columns of $U_v=(\lvert e\rangle,\lvert g\rangle)$. With a fixed spin axis, use $U=I_s\otimes U_v$ to transform between fixed $\Psi$ and instantaneous $\mathbf c$ coefficients via $\Psi=U\mathbf c$ and $\mathbf c=U^\dagger\Psi$. If $U(t)$ varies with time, the generator in the moving basis is $U^\dagger H U-i\hbar U^\dagger\dot U$. In the fixed basis evolve with $H$. Transform the readout projector consistently when comparing the two calculations (Sections 9.4 and 14.3).

\clearpage

## B.2 Matrix elements, gaps, and conventions in the literature {#sec-b-energies}

| Symbol | How to read it |
|-------------------------------|----------------------------------------------------------------------------------|
| $\Delta_{\mathrm{int}}$ | In order $(+z,-z)$, $\langle+z\mid H_v\mid-z\rangle$. It is the upper-right complex entry. |
| $\phi_v$ | $\arg\Delta_{\mathrm{int}}$. In $\lvert g\rangle$ the coefficient of $-z$ has phase $\pi-\phi_v$ relative to $+z$. |
| $\mathbf h_v$ | Effective field $(\operatorname{Re}\Delta_{\mathrm{int}},\, -\operatorname{Im}\Delta_{\mathrm{int}},\, 0)$. Its equatorial azimuth is $-\phi_v$. The ground state $\lvert g\rangle$ points opposite ($\pi-\phi_v$) (Section 8.5). |
| $\sigma_\Delta,\ a_x, a_y$ | Variance parameter for $\Delta_R, \Delta_I$ ($\operatorname{Var}=\sigma_\Delta^2/2$) and spatial correlation lengths in Section 8.2. Section 13.5 also uses $a_x,a_y$ for envelope widths. |
| $E_{\mathrm{VS}}$ | $2\lvert\Delta_{\mathrm{int}}\rvert$ when the two diagonal terms have only a common shift. |
| $\eta,\ \eta_v$ | Local adiabaticity ratios: $\eta=\lvert\dot{\hat{\mathbf n}}\rvert/(2\omega_L)$ for spin-axis rotation (Section 4.2) and $\eta_v=\hbar\lvert\dot\phi_v\rvert/(2E_{\mathrm{VS}})$ for valley-phase rotation (Section 9.4). |
| $\Delta_*,\ \dot\Delta_*,\ \alpha$ | Coupling and derivative at minimum-gap time $t_*$. The subscript $*$ labels the time; superscript $*$ means conjugate. Sweep rate $\alpha=\dot\delta_{\mathrm{eff}}$ is $\lvert\alpha\rvert=2\lvert\dot\Delta_*\rvert$ for the local valley linearization in Section 10.3. |
| $E_Z$ | Positive Zeeman splitting, with spin energies $\pm E_Z/2$. For scalar $g$, $E_Z=\lvert g\rvert\mu_B\lvert\mathbf B\rvert$. |
| $\delta,\ \delta_{\mathrm{eff}}$ | Bare difference $\delta=E_Z-E_{\mathrm{VS}}$ and corrected difference $\delta_{\mathrm{eff}}$ between the reduced block's diagonal entries. |
| $b_\perp,\ b_\parallel$ | Field gradients along the shuttle. Transverse drives EDSR and contributes to synthetic SOC; longitudinal changes the Zeeman gap. The energy gradient $\partial_X E_Z$ in [Section 13.5](../../chapters/13/chapter13.en.md#sec-charge-noise) has different units. |
| $\langle g\mid\xi\mid e\rangle$ | Intervalley position element from interface and orbital mixing. Multiply by $-e$ for the dipole moment (Section 11.3). |
| $M,\ 2\lvert M\rvert$ | $M=\langle A\mid H_{\mathrm{sv}}^{\mathrm{proj}}\mid B\rangle$ with $A=\lvert\uparrow,g\rangle$ and $B=\lvert\downarrow,e\rangle$. At $\delta_{\mathrm{eff}}=0$ the gap is $2\lvert M\rvert$. |
| $\kappa$ | Coefficient of $\sigma_z\otimes\tau_z^{\mathrm{eig}}$ in Section 11.5 and Chapter 14. The two valley-resolved Zeeman splittings shift by $\pm2\kappa$. Both $A,B$ shift by $-\kappa$. |
| $J$ (exchange) / $J,\ Jv,\ w^\mathsf T J,\ \mathcal L(A,D)$ | In Chapters 2–3 and 5, two-electron singlet–triplet exchange splitting $J=E_T-E_S$ ($H_J=\frac{J}{4}\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2$, Section 3.3). In Appendix A, the Jacobian $J$, its JVP/VJP products, and the exponential Fréchet derivative $\int_0^1 e^{(1-s)A}De^{sA}\,ds$. |

In the fixed basis, $H_v=\operatorname{Re}\Delta_{\mathrm{int}}\,\tau_x-\operatorname{Im}\Delta_{\mathrm{int}}\,\tau_y$. The upper-right entry of $\tau_y$ is $-i$, so the minus sign recovers $\Delta_{\mathrm{int}}$. Here $\tau_z$ distinguishes $+z$ and $-z$. In the eigenbasis $\tau_z^{\mathrm{eig}}=\lvert e\rangle\langle e\rvert-\lvert g\rangle\langle g\rvert$ distinguishes the levels. These two operators are generally different when expressed in one basis.

**Resonant block and rephasing.** Subtract the common diagonal energy to get the block and eigenenergy separation

$$
H_{\mathrm{res}}=
\begin{pmatrix}
\delta_{\mathrm{eff}}/2 & M\\
M^*&-\delta_{\mathrm{eff}}/2
\end{pmatrix},
\qquad
G=\sqrt{\delta_{\mathrm{eff}}^2+4|M|^2}.
$$

An on-resonance gap $0.60\,\mu\mathrm{eV}$ means a coupling magnitude $|M|=0.30\,\mu\mathrm{eV}$. Swap $A,B$ and the sign of $\delta_{\mathrm{eff}}$ changes, with $M^*$ now in the upper-right. Rephase the kets as $|A\rangle\mapsto e^{i\chi_A}|A\rangle$ and $|B\rangle\mapsto e^{i\chi_B}|B\rangle$ without swapping and the coupling becomes $M\mapsto e^{i(\chi_B-\chi_A)}M$. Both changes preserve $G$.

\Needspace{68mm}

### Reading conventions in papers and code

| Quantity | Here | Other conventions | What to check |
|---------------------|-----------------------------------------|-------------------------------------------|----------------------------------|
| Valley Pauli terms | $\operatorname{Re}\Delta_{\mathrm{int}}\tau_x - \operatorname{Im}\Delta_{\mathrm{int}}\tau_y$ | $\Delta_x\tau_x + \Delta_y\tau_y$ (Künne et al., Eq. (5) [1]) | Upper-right entry $\Delta_x - i\Delta_y$, so $\Delta_y=-\operatorname{Im}\Delta_{\mathrm{int}}$ for the same basis and matrices |
| Avoided-crossing gap | Coupling $M$, gap $2\lvert M\rvert$ | A directly specified gap $\Delta_{\mathrm{gap}}$ gives matrix element magnitude $\Delta_{\mathrm{gap}}/2$. Volmer et al.'s $\Delta_{\mathrm{sv}}$ denotes $\lvert M\rvert$ (Eq. (4) [2]). | Exponent numerator $2\pi\lvert M\rvert^2=\pi\Delta_{\mathrm{gap}}^2/2$ |
| LZ survival | Chapter 10 $P_{\mathrm{nonad}}$, Chapter 12 $p$, below $P_{\mathrm D}$ | $P_{\mathrm{LZ}}$ may denote either outcome | Test whether the $M=0$ limit is $1$ or $0$ |
| Eigenvector order | Columns $(e,g)$, descending | NumPy/SciPy `eigh`: ascending $(g,e)$ | Last column is $\lvert e\rangle$ |
| Tensor order | Spin outer $\otimes$ valley inner | Valley outer $\otimes$ spin inner, or energy order | Apply $(0,2,1,3)$ to the state and all operators |

## B.3 Units, constants, and useful Si/SiGe scales {#sec-b-units}

| Quantity | Conversion (2022 CODATA [3]) |
|-------------------------|--------------------------------------------------------------------------------|
| Planck constant | $h\simeq 4.135667697\,\mu\mathrm{eV}\cdot\mathrm{ns}$, $\hbar=h/(2\pi)\simeq 0.6582119570\,\mu\mathrm{eV}\cdot\mathrm{ns}$ (the code uses 0.6582119569) |
| Bohr magneton | $\mu_B\simeq 57.883818\,\mu\mathrm{eV/T}$ |
| Energy and frequency | $E=hf$. $1\,\mu\mathrm{eV}\simeq 241.799\,\mathrm{MHz}$. |
| Angular frequency | $\omega=2\pi f=E/\hbar$. $1\,\mu\mathrm{eV}\simeq 1.51927\,\mathrm{rad/ns}$. |
| Frequency and time | $1\,\mathrm{GHz}=1\,\mathrm{ns}^{-1}$, $1\,\mathrm{MHz}=10^{-3}\,\mathrm{ns}^{-1}$ |
| Speed | $1\,\mathrm{nm/ns}=1\,\mathrm{m/s}$ |
| Sweep rate | $1\,\mu\mathrm{eV/ns}=10^3\,\mu\mathrm{eV}/\mu\mathrm{s}$. On a one-dimensional path, $\dot\delta=(\partial_X\delta)\dot X$. |

Use $h$ for cycles and $\hbar$ for radians.

\Needspace{88mm}

### Useful scales for Si/SiGe dots

| Quantity | Typical value or conversion | Sections |
|---------------------------|-------------------------------------------------------------|-----------|
| Lattice constant and step | $a_0\simeq 0.5431\,\mathrm{nm}$, monatomic step $h_{\mathrm{step}}=a_0/4\simeq 0.1358\,\mathrm{nm}$ | 7.2, 7.4 |
| Valley wave number and phase | $k_0\approx 0.85(2\pi/a_0)$ ($2\pi/k_0\approx 0.64\,\mathrm{nm}$), $\lvert\Delta\phi_{\mathrm{step}}\rvert = 2k_0 h_{\mathrm{step}}\simeq 0.85\pi\simeq 153^\circ$ | 7.2, 7.4 |
| Conduction-band mass | Longitudinal $m_l^*\approx 0.92\,m_0$, transverse $m_t^*\approx 0.19\,m_0$ | 7.1, 8.1 |
| Zeeman scale ($g\approx 2$) | $B=1\,\mathrm{T}\implies E_Z\simeq 115.77\,\mu\mathrm{eV}$ ($f_L\simeq 27.99\,\mathrm{GHz}$); $0.1\,\mathrm{T}\implies 11.58\,\mu\mathrm{eV}$ | 12.6 |
| Gradient conversion ($g\approx 2$) | $b=1\,\mathrm{mT/nm}\implies \frac{g\mu_B}{2}b\simeq 57.88\,\mathrm{neV/nm}$, $g\mu_B b\simeq 115.77\,\mathrm{neV/nm}$ | 11.3, 13.5 |

**Check 1. One phase in cycles and radians.** Hold a gap $1\,\mu\mathrm{eV}$ for $1\,\mathrm{ns}$. It gives $0.241799$ cycles. Multiply by $2\pi$ to get $1.51927\,\mathrm{rad}$, equal to $Et/\hbar$. This angle enters $e^{-iEt/\hbar}$.

**Check 2. Dimensionless LZ exponent.** For constant $M$ and a linear sweep of $\delta_{\mathrm{eff}}$ at rate $\alpha=\dot\delta_{\mathrm{eff}}$, the infinite-time diabatic survival probability is the $P_{\mathrm{nonad}}$ of Chapter 10 and $p$ of Chapter 12.

$$
P_{\mathrm D}=\exp\!\left[-\frac{2\pi |M|^2}{\hbar|\alpha|}\right].
$$

At $\partial_X\delta_{\mathrm{eff}}=3\,\mu\mathrm{eV/nm}$ and $v=1\,\mathrm{m/s}$, $\alpha=3\,\mu\mathrm{eV/ns}$. Both $\hbar|\alpha|$ and $|M|^2$ are in $(\mu\mathrm{eV})^2$. For $|M|=0.30\,\mu\mathrm{eV}$ the survival is $P_{\mathrm D}\simeq 0.751$ and the opposite outcome has probability $0.249$. See Chapters 10 and 12 for finite intervals and double passages.

\clearpage

## B.4 Observables and glossary {#sec-b-observables}

\begingroup
\setlength{\LTpre}{3pt}
\setlength{\LTpost}{3pt}
\small

Let $\rho_f$ be the final density matrix. Define $\Pi_e=|e_f\rangle\langle e_f|$ and $\Pi_\downarrow=|\downarrow_f\rangle\langle\downarrow_f|$ at arrival in the same basis as the state.

| Symbol | Observable | Calculation or readout |
|---------------------------|----------------------------------------|-------------------------------------------------------|
| $P_e$ | Valley excitation probability | $\operatorname{Tr}[\rho_f(I_s\otimes\Pi_e)]$. Instantaneous indices 0 plus 2. |
| $P_\downarrow$ | Spin-down population | $\operatorname{Tr}[\rho_f(\Pi_\downarrow\otimes I_v)]$. A flip probability for $\uparrow$ input and matched readout axis. |
| $P_{\downarrow,e}$ | Joint spin-down and excited-valley population | $\operatorname{Tr}[\rho_f(\Pi_\downarrow\otimes\Pi_e)]$. Instantaneous index 2. |
| $C_{xy}$ | Transverse spin coherence | With $\rho_s=\operatorname{Tr}_v\rho_f$, use $2\lvert(\rho_s)_{\downarrow\uparrow}\rvert$. |
| $F$ | State fidelity | For pure target $\psi$, use $\langle\psi\mid\rho_s\mid\psi\rangle$. |
| $F_{\mathrm{avg}},\ F_{\mathrm{cal}},\ F_{\mathrm{proc}}$ | Average gate / calibrated / process fidelity | Six Bloch axes (before or after correction). For a qubit CPTP channel and a common target, $F_{\mathrm{avg}}=(2F_{\mathrm{proc}}+1)/3$ (Sections 13.3 and 14.4). |
| $P_S,\ P_{\mathrm{read}}$ | Singlet return / sensor classification probability | Ideal return and its measured classification. For fixed classification rates, $P_{\mathrm{read}}=b+(a-b)P_S$ (Section 13.4). |
| $T_1,\ T_{1,v},\ T_2^*$ | Spin relaxation / valley relaxation / inhomogeneous dephasing time | Spin population equilibration, excited-valley lifetime, and coherence time for quasistatic noise (Chapters 11 and 13). |

For instantaneous components $\mathbf c=(c_0,c_1,c_2,c_3)^{\mathsf T}$, $P_e=|c_0|^2+|c_2|^2$ and $P_{\downarrow,e}=|c_2|^2$. Average $\rho_s$ before taking the transverse magnitude (Section 14.5). A spin–valley flip-flop changes both labels.

### Glossary

| Term | Use in this book |
|----------------------------------------|---------------------------------------------------|
| Valley splitting | Energy spacing of the coupled valley eigenstates |
| Fixed bare-valley basis / instantaneous valley eigenbasis | Crystal valley labels / local diagonal basis |
| Alloy disorder / spatial correlation | Random occupation of lattice sites / statistical dependence across positions |
| Avoided crossing / minimum gap / flank crossing | Repelled branches / their closest spacing / a crossing on either side of a pocket ([Section 12.1](../../chapters/12/chapter12.en.md#sec-resonance-locations)) |
| Adiabatic following / diabatic survival | Following an eigenbranch / retaining an uncoupled state |
| Intrinsic / synthetic spin–orbit coupling | Microscopic SOC / position-dependent Zeeman coupling |
| Intervalley dipole / spin-relaxation hot spot | Dipole element between valley states / enhanced relaxation near resonance |
| Partial trace / Pauli spin blockade / readout contrast | Unobserved subsystem / spin-selective tunneling / measured signal separation |
| Virtual $Z$ correction / common random numbers | Software $Z$ phase update / reusing the same draws |
| Automatic differentiation / Jacobian / Fréchet derivative | Chain-rule evaluation / matrix of partials / linear derivative of a matrix function |

\endgroup

\clearpage

## B.5 Basis and partial-trace checks {#sec-b-worked}

### Check 1. One valley state in three bases

Use fixed order $(+z,-z)$ with $\Delta_{\mathrm{int}}=(3+4i)\,\mu\mathrm{eV}$ and normalized input $\psi=(1,i)^{\mathsf T}/\sqrt2$. Find the excited-state probability three ways.

1. **Fixed order $(+z,-z)$.** Put $\Delta_{\mathrm{int}}$ in the upper-right. Energies $\pm5\,\mu\mathrm{eV}$ give gap $10\,\mu\mathrm{eV}$. Using $e^{-i\phi_v}=\Delta_{\mathrm{int}}^*/|\Delta_{\mathrm{int}}|=0.6-0.8i$,
$$
H_v=\begin{pmatrix}0&3+4i\\3-4i&0\end{pmatrix}\mu\mathrm{eV},
\qquad
|e\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\0.6-0.8i\end{pmatrix},
\qquad
\langle e\mid\psi\rangle=0.1+0.3i .
$$
   Thus $P_e=0.10$. Inserting $\Pi_e=|e\rangle\langle e|$ into $\langle\psi|\Pi_e|\psi\rangle$ gives the same result.
2. **Instantaneous order $(e,g)$.** With $U_v=(|e\rangle,|g\rangle)$, we get $H_v'=U_v^\dagger H_v U_v=\operatorname{diag}(5,-5)\,\mu\mathrm{eV}$ and $\Pi_e'=\operatorname{diag}(1,0)$. The first component of $\mathbf c=U_v^\dagger\psi=(0.1+0.3i,\,0.9-0.3i)^{\mathsf T}$ gives $P_e=0.10$.
3. **Fixed order $(-z,+z)$.** Use $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ to swap the components. Transform the Hamiltonian and projector with the state.
$$
\psi'=S\psi,\qquad H_v'=SH_vS^\dagger,\qquad
\Pi_e'=S\Pi_eS^\dagger,\qquad
(\psi')^\dagger\Pi_e'\psi'=\psi^\dagger\Pi_e\psi=0.10 .
$$
   The upper-right entry is now $(3-4i)\,\mu\mathrm{eV}$ and energies remain $\pm5\,\mu\mathrm{eV}$. Swapping only $\psi$ and keeping $\Pi_e$ gives $P_e=0.90$. Both numbers lie between zero and one, so checking the range cannot catch the bug.

\Needspace{48mm}

### Check 2. The four-level partial trace is basis invariant

Take the state of Example 13.2 ($p_g=0.8, p_e=0.2, \theta_g=1.0, \theta_e=\theta_g+\pi/2$) and use spin as the outer index:

$$
\bigl(\lvert\uparrow,e\rangle,\ \lvert\uparrow,g\rangle,
\ \lvert\downarrow,e\rangle,\ \lvert\downarrow,g\rangle\bigr).
$$

Reshape the components into a $2\times 2$ array $A$ to get $\rho_s=A A^\dagger$. Now reorder with $(0,2,1,3)$ to make valley the outer index. With valley rows and spin columns, $\rho_s = A_{\mathrm{vo}}^\mathsf T A_{\mathrm{vo}}^*$. Or transform to the fixed bare-valley basis using $\Psi = (I_s\otimes U_v)\mathbf c$. All three give the same $\rho_s$ and $C_{xy} = \sqrt{0.68} \simeq 0.824621$.

\Needspace{125mm}

~~~python
import numpy as np

# 1. 2-level valley basis check (E_VS = 10 ueV, P_e = 0.10 in all three bases)
H = np.array([[0, 3+4j], [3-4j, 0]])
psi = np.array([1, 1j]) / np.sqrt(2)
energies, U = np.linalg.eigh(H)  # columns: g, e in ascending order
S = np.array([[0, 1], [1, 0]])
p = abs(np.vdot(U[:, -1], psi))**2
p_swapped = abs(np.vdot(S @ U[:, -1], S @ psi))**2
np.testing.assert_allclose([energies[1] - energies[0], p, p_swapped],
                           [10, 0.10, 0.10])

# 2. Four-level basis checks (Example 13.2, C_xy = sqrt(0.68))
th_g, th_e = 1.0, 1.0 + np.pi / 2
a_e, a_g = np.sqrt(0.2), np.sqrt(0.8)
c_so = np.array([a_e, a_g, a_e*np.exp(1j*th_e), a_g*np.exp(1j*th_g)])
c_so /= np.sqrt(2)
rho_so = c_so.reshape(2, 2) @ c_so.reshape(2, 2).conj().T
A_vo = c_so[[0, 2, 1, 3]].reshape(2, 2)
rho_vo = A_vo.T @ A_vo.conj()
psi_fix = np.kron(np.eye(2), U[:, [1, 0]]) @ c_so
rho_fix = psi_fix.reshape(2, 2) @ psi_fix.reshape(2, 2).conj().T
np.testing.assert_allclose(rho_so, rho_vo, atol=1e-14)
np.testing.assert_allclose(rho_so, rho_fix, atol=1e-14)
np.testing.assert_allclose(2 * abs(rho_so[1, 0]), np.sqrt(0.68), atol=1e-14)
~~~

NumPy's `eigh` returns columns in ascending order $(g,e)$. When converting to $(e,g)$, reorder both vectors and energies, for example with the column index `U[:, [1, 0]]`.


### References

1. M. Künne et al., *Nature Communications* **15**, 4977 (2024). Eq. (5). [DOI](https://doi.org/10.1038/s41467-024-49182-4)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Eq. (4). [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. NIST, *2022 CODATA Recommended Values of the Fundamental Physical Constants*. [NIST PDF](https://physics.nist.gov/cuu/pdf/all.pdf)
