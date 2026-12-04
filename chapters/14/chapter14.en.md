---
title: "A Minimal Four-Level Model and Forward Simulation"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 14"
---

# Chapter 14. A Minimal Four-Level Model and Forward Simulation

Move a dot by $10\,\mathrm{nm}$. Given the path, magnetic field, and complex valley coupling, how do we obtain the probabilities, coherence, and six-axis fidelities of Chapter 13? Build a four-level matrix in a fixed basis, solve the time-dependent Schrödinger equation along the route, and choose what to measure at the end. This passage from a device model and preparation to observables is a **forward simulation**.

We'll choose one model route, compare bases, and refine the time step. Then we'll vary the two couplings and average over position errors. The accompanying Python code reproduces the tables and figures.

## 14.1 Building the four-level Hamiltonian {#sec-minimal-four-level}

In the fixed bare-valley basis put spin on the outer index and valley on the inner index. See [Appendix B.1](../../appendices/B/appendixB.en.md#sec-b-bases) for basis order and [Appendix B.5](../../appendices/B/appendixB.en.md#sec-b-worked) for a partial-trace check after reordering.

$$
\mathcal B_{\mathrm{fixed}} = \bigl(|\uparrow, +z\rangle,\, |\uparrow, -z\rangle,\, |\downarrow, +z\rangle,\, |\downarrow, -z\rangle\bigr).
$$

Spin labels $\uparrow, \downarrow$ refer to a fixed laboratory axis. Valley labels $\pm z$ refer to the silicon conduction-band valleys along [001] and its opposite. Keep one ground orbital to obtain the minimal model

$$
H_4(X) = H_s(X) \otimes I_v + I_s \otimes H_v(X) + H_{\mathrm{sv}}^{\mathrm{proj}}(X),
$$

$$
H_s(X) = \frac{\mu_B}{2}\,\boldsymbol\sigma \cdot \mathbf g\mathbf B(X),
\qquad
H_v(X) = \begin{pmatrix} 0 & \Delta_{\mathrm{int}}(X) \\ \Delta_{\mathrm{int}}^*(X) & 0 \end{pmatrix}.
$$

In spin coordinates the effective Zeeman field is $\mathbf g\mathbf B$, with $\mathbf g=gI$ here. A common scalar shift changes only the global phase. As in Chapter 7, $\Delta_{\mathrm{int}}$ occupies the upper-right entry. Reversing this convention also changes the eigenvectors and phase signs.

The third term couples spin and valley. Intrinsic SOC, field gradients, and orbital mixing can contribute after projection onto the ground orbital. The example isolates two effects using $M$ and $\kappa$.

| Component | How a device constrains it | Model used here |
|--------------------------|----------------------------------------|----------------------------------------|
| Valley block $H_v$ | $E_{\mathrm{VS}}=2\lvert\Delta_{\mathrm{int}}\rvert$ in this basis [1, 2] | $\Delta_{\mathrm{int}}=(-x+5i)\,\mu\mathrm{eV}$, $x=X/(1\,\mathrm{nm})$ |
| Motion and Zeeman term | Gate trajectory, Zeeman spectra | $10\,\mathrm{nm}$ shuttle, $E_Z=12\,\mu\mathrm{eV}$ |
| Coupling phase | Disorder model or spectroscopy [1, 2] | Chapter 9 path, phase turn $90^\circ$ |
| Projected coupling | SOC and field gradients [4, 5] | $\kappa=0.10\,\mu\mathrm{eV}$, $M=0.30\,\mu\mathrm{eV}$ |
| Charge noise | Position, field, and confinement noise | Shared position offset $\sigma_X=0.50\,\mathrm{nm}$ |

The same disorder can influence valley coupling, $M$, and the valley-dependent $g$ factor. Independent sampling of these quantities is a model assumption.

If $H_{\mathrm{sv}}^{\mathrm{proj}}$ already includes a valley-dependent Zeeman response, account for it only once when defining $H_s$. Add excited orbitals if the drive populates them appreciably.


## 14.2 One explicit route {#sec-toy-path}

Take time $T = 1.2\,\mathrm{ns}$ to move from $X = -5\,\mathrm{nm}$ to $+5\,\mathrm{nm}$ at constant speed $v = 10/1.2 \simeq 8.33\,\mathrm{m/s}$. Translate the straight complex path of Chapter 9 so its center lies at $X = 0$.

$$
X(t) = \left(-5 + 10\,\frac{t}{T}\right)\mathrm{nm},
\qquad
\Delta_{\mathrm{int}}(X) = \left[-\frac{X}{1\,\mathrm{nm}} + 5i\right]\mu\mathrm{eV},
\qquad
E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|.
$$

At $X = 0$ the minimum splitting is $E_{\mathrm{VS}}(0) = 10\,\mu\mathrm{eV}$. At $X = \pm 5\,\mathrm{nm}$ it is $E_{\mathrm{VS}} = 2\sqrt{50}\,\mu\mathrm{eV} \simeq 14.14\,\mu\mathrm{eV}$. Choose $E_Z = 12\,\mu\mathrm{eV}$ and solve $E_{\mathrm{VS}}(X) = E_Z$, or $2\sqrt{x^2+25} = 12$. With dimensionless coordinate $x = X/(1\,\mathrm{nm})$, the solutions $x^2=11$ locate the two resonances in Figure 14.1.

$$
X_\pm = \pm\sqrt{11}\,\mathrm{nm} \simeq \pm 3.32\,\mathrm{nm}
\qquad
\bigl(t_- \simeq 0.202\,\mathrm{ns},\; t_+ \simeq 0.998\,\mathrm{ns}\bigr).
$$

![**Figure 14.1.** (a) Model coupling path $\Delta_{\mathrm{int}}(X) = (-X/(1\,\mathrm{nm}) + 5i)\,\mu\mathrm{eV}$. Brown points satisfy $E_{\mathrm{VS}} = E_Z$. (b) Between the two intersections in real space, the valley splitting lies below the Zeeman splitting.](figures/path-and-resonances.png){#fig-path-and-resonances}

\Needspace{78mm}

Diagonalize $H_v$ at each position and choose a positive real first component.
$$
U_v(X) = \bigl(|e(X)\rangle,\, |g(X)\rangle\bigr)
= \frac{1}{\sqrt{2}}\begin{pmatrix}
1 & 1\\ e^{-i\phi_v(X)} & -e^{-i\phi_v(X)}
\end{pmatrix},
\qquad \phi_v(X)=\arg\Delta_{\mathrm{int}}(X).
$$
The transformation $U=I_s\otimes U_v$ gives order $(|\uparrow,e\rangle,|\uparrow,g\rangle,|\downarrow,e\rangle,|\downarrow,g\rangle)$. Write $\Sigma=E_Z+E_{\mathrm{VS}}$ and $\delta=E_Z-E_{\mathrm{VS}}$. The matrix below places the longitudinal coefficient $\kappa$ on the diagonal and the coupling $M$ between the resonant states $|\uparrow,g\rangle$ and $|\downarrow,e\rangle$.

$$
H_{\mathrm{prod}}(X) =
\begin{pmatrix}
\Sigma/2 + \kappa & 0 & 0 & 0\\
0 & \delta/2 - \kappa & M & 0\\
0 & M^* & -\delta/2 - \kappa & 0\\
0 & 0 & 0 & -\Sigma/2 + \kappa
\end{pmatrix},
\qquad
H_4(X) = U(X)\,H_{\mathrm{prod}}(X)\,U^\dagger(X).
$$

Hold $\kappa = 0.10\,\mu\mathrm{eV}$ and $M = 0.30\,\mu\mathrm{eV}$ fixed. A real constant $M$ refers to the displayed phase convention. Rephase $|g\rangle$ and $|e\rangle$ by $e^{i\chi_g(X)}$ and $e^{i\chi_e(X)}$ and the same coupling is written $M\mapsto e^{i(\chi_e-\chi_g)}M$.

- States $|\uparrow, g\rangle$ and $|\downarrow, e\rangle$ receive the same shift $-\kappa$. Their crossing $\delta = 0$ stays put.
- The Zeeman splitting changes to $E_Z + 2\kappa = 12.2\,\mu\mathrm{eV}$ in $|e\rangle$ and $E_Z - 2\kappa = 11.8\,\mu\mathrm{eV}$ in $|g\rangle$. This produces a spin phase difference between valley branches.
- The resonant gap is $2|M|=0.60\,\mu\mathrm{eV}$. Since the valley phase also changes, keep all four components during propagation.




## 14.3 Time propagation and numerical checks {#sec-time-propagation}

### Compare fixed and moving bases

First propagate $i\hbar\dot\Psi(t) = H_4(X(t))\Psi(t)$ in the fixed bare-valley basis. In our units $\hbar = 0.6582119569\,\mu\mathrm{eV\cdot ns}$. Propagate $|\uparrow, g_i\rangle$ and $|\downarrow, g_i\rangle$ with ground-valley initialization as two columns. Any input superposition such as $|\pm x\rangle, |\pm y\rangle$ gives a linear combination of their outputs. The fixed-basis matrix $H_4$ already generates the evolution.

Now transform by $\Psi(t) = U(t)\mathbf c(t)$ to the moving product basis. The product rule of Section 9.4 gives the extra term $-i\hbar U^\dagger \dot U$.

$$
i\hbar\dot{\mathbf c}(t) = \bigl[H_{\mathrm{prod}}(X(t)) - i\hbar U^\dagger(t)\dot U(t)\bigr]\mathbf c(t),
\qquad
-i\hbar U^\dagger\dot U = -\frac{\hbar\dot\phi_v}{2}\,I_s \otimes \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}.
$$

The spin basis is fixed. The valley phase changes at rate $\dot\phi_v = \operatorname{Im}(\Delta_{\mathrm{int}}^*\dot\Delta_{\mathrm{int}})/|\Delta_{\mathrm{int}}|^2$, so the extra term connects $|e\rangle$ and $|g\rangle$ at a given spin. Comparing both results in the same basis, adaptive DOP853 with relative tolerance $10^{-11}$ and absolute tolerance $10^{-12}$ gives a maximum arrival amplitude difference of $7.6\times 10^{-12}$. The norms and orthogonality of the two output columns agree with their ideal values to $6.1\times10^{-12}$.

\Needspace{130mm}

### Refine the midpoint step

As an independent method, divide $[0, T]$ into $N$ steps. At midpoint $t_{j+1/2}$ evaluate the matrix and multiply by $\exp[-i H_4(t_{j+1/2})\Delta t/\hbar]$ in time order. [6] Hermiticity gives a unitary step, so norm errors are at roundoff level. An inaccurate step can still preserve norm. Halve $\Delta t$ and inspect how the final observables converge (Figure 14.2(b)).

\Needspace{55mm}

| Steps $N$ | Step $\Delta t$ ($\mathrm{ns}$) | Largest error across six observables | Error reduction |
|---:|---:|---:|---:|
| $40$ | $0.03000$ | $1.97 \times 10^{-4}$ | — |
| $80$ | $0.01500$ | $4.91 \times 10^{-5}$ | $4.02\times$ |
| $160$ | $0.00750$ | $1.23 \times 10^{-5}$ | $4.00\times$ |
| $320$ | $0.00375$ | $3.06 \times 10^{-6}$ | $4.00\times$ |

Use the adaptive integration as the reference. Halving the step reduces the difference by about $1/4$, showing second-order convergence $O(\Delta t^2)$ here.

![**Figure 14.2.** (a) Three populations $P_e, P_\downarrow, P_{\downarrow,e}$ in the instantaneous valley basis during the shuttle for input $|\uparrow, g\rangle$. Vertical lines mark $t_\pm$. (b) The maximum final-observable error falls as $O(\Delta t^2)$ as the midpoint step $\Delta t$ decreases.](figures/populations-and-convergence.png){#fig-populations-and-convergence}


\clearpage

## 14.4 What each coupling does to the observables {#sec-observables-and-ablation}

At $X_f = +5\,\mathrm{nm}$, calculate populations $P_e, P_\downarrow, P_{\downarrow,e}$ for input $|\uparrow, g_i\rangle$, spin coherence $C_{xy}$ for $|+x, g_i\rangle$, and the six-axis fidelity before ($F_{\mathrm{avg}}$) and after ($F_{\mathrm{cal}}$) undoing Zeeman rotation $R_z(E_Z T/\hbar)$. The same $R_z(-E_ZT/\hbar)$ is used for every input. Set $\kappa=0.10\,\mu\mathrm{eV}$ with the longitudinal term on and $M=0.30\,\mu\mathrm{eV}$ with the flip-flop term on. The last row includes both and averages over offsets.

\Needspace{62mm}

| Couplings | $P_e$ | $P_\downarrow$ | $P_{\downarrow,e}$ | $C_{xy}$ | Before correction $F_{\mathrm{avg}}$ | After Zeeman correction $F_{\mathrm{cal}}$ |
|-----------------------------------|---------:|---------:|------------:|---------:|-----------------:|-----------------:|
| Decoupled | $0.00093$ | $0$ | $0$ | $1.00000$ | $0.33549$ | $1.00000$ |
| Longitudinal only | $0.00114$ | $0$ | $0$ | $0.99991$ | $0.37055$ | $0.97823$ |
| Flip-flop only | $0.18805$ | $0.18732$ | $0.18726$ | $0.90146$ | $0.33510$ | $0.93490$ |
| Both couplings | $0.18825$ | $0.18732$ | $0.18726$ | $0.90687$ | $0.35806$ | $0.92413$ |
| Both with position noise | $0.19075$ | $0.18974$ | $0.18968$ | $0.90546$ | $0.35841$ | $0.92304$ |

Reshape the final amplitudes into a $2\times 2$ array $A$ with spin rows and valley columns. The reduced state $\rho_s=AA^\dagger$ gives $C_{xy}=2|(\rho_s)_{\downarrow\uparrow}|$ and the fidelity against the chosen target.

1. **Decoupled ($M = \kappa = 0$).** The valley can be excited by the changing phase ($P_e = 0.00093$). The spin remains unentangled with valley and undergoes Zeeman rotation $\theta_Z = E_Z T/\hbar \simeq 21.88\,\mathrm{rad}$. Thus $C_{xy} = 1$ and undoing the rotation gives $F_{\mathrm{cal}} = 1$. The uncorrected $0.33549$ comes from deterministic $\cos\theta_Z \simeq -0.9935$.
2. **Longitudinal only ($M = 0, \kappa = 0.10\,\mu\mathrm{eV}$).** Commutation with $\sigma_z\otimes I_v$ gives exactly $0$ spin flips ($P_\downarrow = P_{\downarrow,e} = 0$). The two conditional valley states nearly overlap, giving $C_{xy}=0.99991$. The ground-valley splitting $E_Z - 2\kappa = 11.8\,\mu\mathrm{eV}$ differs from the bare $E_Z$, so the residual phase $-2\kappa T/\hbar \simeq -0.365\,\mathrm{rad}$ lowers $F_{\mathrm{cal}}$ to $0.97823$. Calibrating that phase raises the mean fidelity to about $0.99997$. Most of the original drop was a repeatable phase error.
3. **With transverse coupling $M = 0.30\,\mu\mathrm{eV}$.** Amplitudes from the two crossings can interfere at arrival. The integration gives $P_{\downarrow,e}=0.18726$, $P_\downarrow=0.18732$, and $P_e=0.18825$. Their unrounded difference $P_e-P_{\downarrow,e}\simeq0.00098$ is the $|\uparrow,e\rangle$ population.

![**Figure 14.3.** Four coupling choices ($T = 1.2\,\mathrm{ns}$). (a) A spin-flip population $P_\downarrow, P_{\downarrow,e}$ appears only with transverse term $M \neq 0$. (b) Longitudinal term $\kappa$ shifts the ground-valley Zeeman splitting to $E_Z-2\kappa$. Correcting only $E_Z$ lowers $F_{\mathrm{cal}}$.](figures/ablation-comparison.png){#fig-ablation-comparison}


\clearpage

## 14.5 Which quantity should we average under noise? {#sec-noise-averaging}

Let a single shot have constant offset $\xi_X$, Gaussian over shots with mean $0$ and spread $\sigma_X = 0.50\,\mathrm{nm}$. Each shot follows $X(t) + \xi_X$. Here preparation and valley projection use the actual endpoints. With a fixed experimental readout point, include the ramp to it.

Apply the same $\xi_X$ to every spatial map. Here $E_Z$, $M$, and $\kappa$ stay constant while $\Delta_{\mathrm{int}}$ and the associated eigenbasis vary. Energy relaxation ($T_1, T_{1,v}$) is omitted. A dissipative model needs bath rates and a master equation such as a Lindblad equation.

### Average the density matrix $\bar\rho_s$ before the length $C_{xy}$

When the offset $\xi_X$ is unknown for each shot, average the reduced spin density matrices first. Then calculate the nonlinear coherence magnitude.

$$
\bar\rho_s = \mathbb E[\rho_s(\xi_X)],
\qquad
C_{xy} = 2\bigl|(\bar\rho_s)_{\downarrow\uparrow}\bigr|.
$$

State fidelity $F=\langle\psi_{\mathrm{tar}}|\rho_s|\psi_{\mathrm{tar}}\rangle$ against a fixed pure target and fixed-axis $P_\downarrow$ are linear in the state, so their shot values can be averaged. The valley projector $\Pi_e=|e_f\rangle\langle e_f|$ depends on the actual destination. Evaluate $P_e=\operatorname{Tr}[\rho_f(I_s\otimes\Pi_e)]$ for each shot and then average. Use the same Zeeman correction $R_z(-E_ZT/\hbar)$ throughout. A protocol with measured per-shot position and conditional correction needs those steps in the model.

- **Why do lengths give the wrong answer?** Suppose half the shots end in $|+x\rangle$ and half in $|-x\rangle$. Both have length $1$, so averaging lengths gives $1$. The unconditioned state is $\bar\rho_s = I_s/2$ with coherence $C_{xy} = 0$. No improvement in integration accuracy fixes the order of averaging.
- **Quadrature check.** Compare 16 and 24 Gauss–Hermite points for the table of Section 14.4. Every observable differs by less than $10^{-13}$. For Monte Carlo sampling, also vary the seed and increase the number of shots to estimate statistical error.

![**Figure 14.4.** (a) Individual transverse vectors at offsets $\xi_X \in [-1, 1]\,\mathrm{nm}$ (gray) and the vector from the $\sigma_X = 0.50\,\mathrm{nm}$ Gaussian-averaged state $\bar\rho_s$ (brown cross). (b) Ensemble $C_{xy}$ and corrected $F_{\mathrm{cal}}$ versus position spread $\sigma_X$.](figures/noise-averaging.png){#fig-noise-averaging}


\clearpage

## 14.6 Five validation steps and what the literature supplies {#sec-five-stage-roadmap}

Start where you know the answer. This makes it easier to locate an error in the valley block, the spin coupling, or the observables (Figure 14.5).

1. **Static and fixed-phase valley tests.** For $\Delta_{\mathrm{int}} = 5i\,\mu\mathrm{eV}$ check eigenenergies $\pm 5\,\mu\mathrm{eV}$ ($E_{\mathrm{VS}} = 2|\Delta|$). For a fixed-phase route with varying magnitude, such as $\Delta(t) = [50 - 45\sin(\pi t/T)]e^{i\pi/4}\,\mu\mathrm{eV}$ and $E_{\mathrm{VS}}: 100 \to 10 \to 100\,\mu\mathrm{eV}$, check $P_e < 10^{-12}$. Common eigenvectors give exactly zero excitation. A larger numerical result calls for checking eigenvector ordering, preparation, and basis changes.
2. **Valley rotation and a single crossing.** Run the finite route of Chapter 9 at $T = 2\,\mathrm{ns}$ and recover $P_e = 5.30194\times 10^{-4}$. For a separate linear crossing $\delta(t)=\alpha t$ with $\alpha=5\,\mu\mathrm{eV/ns}$, off-diagonal coupling $1\,\mu\mathrm{eV}$, and $t$ from $-35$ to $+35\,\mathrm{ns}$, the numerical diabatic survival is $0.15475$. The infinite-time result is $0.14820$.
3. **Four-level resonance, controls, and basis equivalence.** With $\kappa$ alone, check the true crossing at $E_Z = E_{\mathrm{VS}}$ and $P_\downarrow = 0$. With transverse $M \neq 0$, check the gap $2|M|$ and matched $P_B = 0.4169573$ from the two- and four-level calculations on the fixed-phase parabolic route of Chapter 12 at $v=1.0\,\mathrm{m/s}$. For a varying phase, compare the final amplitudes as in Section 14.3.
4. **Observables and reference rotations.** Extract $P_e, P_\downarrow, C_{xy}, F_{\mathrm{avg}}, F_{\mathrm{cal}}$ together. In the limit $M = \kappa = 0$, check that $C_{xy} = 1, F_{\mathrm{cal}} = 1$ can be recovered even with $P_e > 0$. Introducing $T_1$, imperfect readout, or postselection changes what the numbers represent.
5. **Noise and device inputs.** Check density-matrix averaging and quadrature convergence. For a device, constrain the coupling phase, projected operators, noise, and readout using separate experiments or microscopic calculations.

![**Figure 14.5.** Five checks for the four-level simulator. Start with cases you can solve, then verify basis transformations and observables before testing noise and device inputs.](figures/validation-roadmap.png){#fig-validation-roadmap}

\Needspace{120mm}

### What each reference helps explain

Lima and Burkard show why equal splittings can yield different excitations. Volmer et al. link splitting data to return signals in a device.

| Reference | Main result | Further input needed |
|-----------------------------|-------------------------------------|----------------------------------------|
| **Losert et al. (2024)** *PRX Quantum* [1] | Alloy disorder $\to$ correlated complex $\Delta_{\mathrm{int}}(X)$ landscape $\to$ small-gap and phase-driven excitation | Projected spin–valley coupling |
| **Lima & Burkard (2025)** *PRB* [7] | Same $E_{\mathrm{VS}}(t)$, different eigenvector paths and excitations | Spatial eigenvectors |
| **Oda et al. (2026)** *PRL* [3] | Local LZ speed control suppresses excitation and later spin dephasing | Device paths, noise, available speeds |
| **Hosseinkhani & Burkard (2021, 2022)** *PRB* [4, 5] | Steps create intervalley dipoles and SOC contributions interfere in $T_1$ and EDSR | Gradient direction and interface |
| **Huang & Hu (2014)** *PRB* [8] | Mixing $+$ electric noise give a $T_1$ hot spot | Noise spectrum and bath coupling |
| **Künne et al. (2024)** *Nat. Commun.* [9] | SpinBus model with complex valley term and longitudinal splitting $\sigma_z\tau_j$ | Device field and Zeeman response |
| **Volmer et al. (2026)** *Nat. Commun.* [2] | Conveyor $E_{\mathrm{VS}}$ maps ($1.5\text{--}200\,\mu\mathrm{eV}$) and coherence signatures | Extra phase and coupling constraints |
| **Salamone et al. (2026)** *PRB* [10] | Two-band $\mathbf k\cdot\mathbf p$ predicts $E_{\mathrm{VS}}$, mixing, and dipoles comparable to tight binding | Interface, confinement, model validation |


\clearpage

## Concept Checks {#sec-concept-check}

1. Why does writing $H_4(X) = H_s \otimes I_v + I_s \otimes H_v + H_{\mathrm{sv}}^{\mathrm{proj}}$ fall short of defining a particular device?
2. Each midpoint step $\exp[-i H_4(t_{j+1/2})\Delta t/\hbar]$ preserves $\|\Psi\| = 1$. Does this certify integration accuracy?
3. For $M = 0, \kappa = 0.10\,\mu\mathrm{eV}$, flips are $0$ and $C_{xy} = 0.99991$. Why is $F_{\mathrm{cal}}$ after bare Zeeman correction $0.978$ rather than $1.000$?
4. Why average density matrices $\bar\rho_s = \mathbb E[\rho_s]$ before taking the transverse length $C_{xy}(\xi_X)$?

## Problems {#sec-exercises}

**Problem 1. Gap in the middle block.** On the route $E_Z = 12\,\mu\mathrm{eV}, M = 0.30\,\mu\mathrm{eV}, \kappa = 0.10\,\mu\mathrm{eV}$ at $X = 0$ ($E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$), find diagonal entries for $A = |\uparrow, g\rangle$ and $B = |\downarrow, e\rangle$ and the gap with coupling $M$.

**Problem 2. The moving-basis term $\hbar|\dot\phi_v|/2$.** For $T = 1.2\,\mathrm{ns}$ and $\Delta_{\mathrm{int}}(X) = [-X/(1\,\mathrm{nm}) + 5i]\,\mu\mathrm{eV}$, find phase rate $\dot\phi_v$ and valley coupling $\hbar|\dot\phi_v|/2$ at the minimum $X = 0$. What states do this term and $M$ each connect?

**Problem 3. Ensemble coherence and fidelity.** After correction, the spin is $|+x\rangle$ with probability $0.8$ and $|-x\rangle$ with probability $0.2$.
(a) From average $\bar\rho_s$, find coherence $C_{xy}$ and state fidelity $F$ against $|+x\rangle$.
(b) What $C_{xy}$ would averaging lengths give? Can (a) determine average gate fidelity $F_{\mathrm{avg}}$?

**Problem 4. Moving the resonance with the field.** On path $\Delta_{\mathrm{int}}(X) = (-X/(1\,\mathrm{nm}) + 5i)\,\mu\mathrm{eV}$ increase the field so $E_Z = 13\,\mu\mathrm{eV}$.
(a) Find $X_\pm$ and slope $|\partial_X \delta|$. Use $x=X/(1\,\mathrm{nm})$ to differentiate $E_{\mathrm{VS}}=2\sqrt{x^2+25}\,\mu\mathrm{eV}$.
(b) Why does increasing $\kappa\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$ from $0.10\,\mu\mathrm{eV}$ to $0.50\,\mu\mathrm{eV}$ leave $X_\pm$ fixed?

**Problem 5. Second-order midpoint convergence.** At $N = 40$ ($\Delta t = 0.030\,\mathrm{ns}$), Section 14.3 gives maximum error $1.97\times 10^{-4}$.
(a) Use $O(\Delta t^2)$ scaling to predict the error at $N = 160$ and compare with the table.
(b) Estimate $N$ needed to go below $1.0\times 10^{-6}$. Compare with a direct calculation.

**Problem 6. Uncorrected fidelity $0.3355$ in the decoupled limit $M = \kappa = 0$.** With $M = \kappa = 0$ and coherence $C_{xy} = 1.000$, the uncorrected six-axis average fidelity is only $0.3355$. Use $E_Z = 12\,\mu\mathrm{eV}$, $T = 1.2\,\mathrm{ns}$, and $\hbar = 0.65821\,\mu\mathrm{eV\cdot ns}$ to find angle $\theta_Z = E_Z T/\hbar$, $\cos\theta_Z$, and hence derive this average fidelity.


\clearpage

### Answers to Concept Checks

**Answer 1.** Determine the phase path $\Delta_{\mathrm{int}}(X)$, projected operator $H_{\mathrm{sv}}^{\mathrm{proj}}(X)$, correlations among $\Delta$, $M$, and $g_v$, and the charge-noise response from data or microscopic calculations.

**Answer 2.** Every Hermitian exponential is unitary at any $\Delta t$. Large $\Delta t$ can miss changes during a step. Halve $\Delta t$ and check $O(\Delta t^2)$ convergence of the observables.

**Answer 3.** The term $\kappa\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$ preserves populations but makes the $|g\rangle$ splitting $E_Z - 2\kappa = 11.8\,\mu\mathrm{eV}$. Undoing bare $E_Z = 12.0\,\mu\mathrm{eV}$ leaves deterministic phase $-2\kappa T/\hbar \simeq -0.365\,\mathrm{rad}$, reducing $F_{\mathrm{cal}}$.

**Answer 4.** The offset $\xi_X$ is unknown. The state is the mixture $\bar\rho_s = \mathbb E[\rho_s]$. For opposite pure states $|+x\rangle, |-x\rangle$, length averaging gives $1$, while the ensemble coherence is $0$.

\Needspace{43mm}

### Solutions

**Solution 1.**

At $X = 0$, $\delta = E_Z - E_{\mathrm{VS}} = 12 - 10 = +2.0\,\mu\mathrm{eV}$. Before $\kappa$ the entries are $\pm\delta/2 = \pm 1.0\,\mu\mathrm{eV}$. Subtract $\kappa = 0.10\,\mu\mathrm{eV}$ from both, giving $+0.90\,\mu\mathrm{eV}$ for $A$ and $-1.10\,\mu\mathrm{eV}$ for $B$. The difference stays $2.0\,\mu\mathrm{eV}$. With $M = 0.30\,\mu\mathrm{eV}$ the gap is $\sqrt{(2.0)^2 + 4(0.30)^2} = \sqrt{4.36} \simeq 2.088\,\mu\mathrm{eV}$.

**Solution 2.**

At $X = 0$ we have $\Delta_{\mathrm{int}} = 5i\,\mu\mathrm{eV}$ ($|\Delta_{\mathrm{int}}|^2 = 25\,(\mu\mathrm{eV})^2$) and $\dot\Delta_{\mathrm{int}} = -(10\,\mu\mathrm{eV})/T$. This gives $\operatorname{Im}(\Delta_{\mathrm{int}}^*\dot\Delta_{\mathrm{int}}) = 50\,(\mu\mathrm{eV})^2/T$. Use $T = 1.2\,\mathrm{ns}$:
$$
\dot\phi_v = \frac{50}{25 \times 1.2} \simeq 1.667\,\mathrm{rad/ns},
\qquad
\frac{\hbar|\dot\phi_v|}{2} = \frac{0.6582 \times 1.667}{2} \simeq 0.549\,\mu\mathrm{eV}.
$$
The basis term links $|e\rangle$ and $|g\rangle$ at fixed spin. The coupling $M$ connects $|\uparrow, g\rangle$ and $|\downarrow, e\rangle$, changing both labels.

**Solution 3.**

(a) The mean $x$ component is $r_x = 0.8(+1) + 0.2(-1) = 0.60$, giving $C_{xy} = 0.60$. Fidelity against $|+x\rangle$ is $F = (1 + 0.60)/2 = 0.80$.

(b) Both lengths are $1$, so the incorrect average is $1.00$. Part (a) describes only input $|+x\rangle$. The six-axis average also needs the other five inputs.

\Needspace{49mm}

**Solution 4.**

(a) Put $x=X/(1\,\mathrm{nm})$ to get $2\sqrt{x^2+25}=13$ and $X_\pm=\pm\sqrt{17.25}\,\mathrm{nm}\simeq\pm4.15\,\mathrm{nm}$. Since $E_Z$ is constant, $|\partial_X\delta|=|\partial_X E_{\mathrm{VS}}|$. At the crossings, $|\partial_X E_{\mathrm{VS}}|=(4\sqrt{17.25}/13)\,\mu\mathrm{eV/nm}\simeq1.28\,\mu\mathrm{eV/nm}$.

(b) In $H_{\mathrm{prod}}$ the longitudinal term shifts the energies of both $|\uparrow, g\rangle$ and $|\downarrow, e\rangle$ by $-\kappa$. It cancels in $\delta_{\mathrm{eff}} = (\delta/2 - \kappa) - (-\delta/2 - \kappa) = \delta$, leaving no dependence on $\kappa$.

\Needspace{44mm}

**Solution 5.**

(a) Increasing $N$ by factor $4$ ($40 \to 160$) changes $\Delta t$ to $1/4$. The $O(\Delta t^2)$ error falls by $1/16$ to $1.97\times 10^{-4} / 16 \simeq 1.23\times 10^{-5}$, agreeing with the table at the given precision.

(b) $1.97\times 10^{-4}\,(40/N)^2 < 1.0\times 10^{-6} \implies N > 40\sqrt{197} \simeq 561.4$ gives estimate $N\simeq 562$. Direct runs give $1.0033\times10^{-6}$ at $N=559$ and $9.9971\times10^{-7}$ at $N=560$. Taking $N=640$ gives $7.65\times10^{-7}$ with room to spare.

\Needspace{54mm}

**Solution 6.**

The accumulated rotation is
$$
\theta_Z = \frac{E_Z T}{\hbar} = \frac{12.0 \times 1.2}{0.65821} \simeq 21.8775\,\mathrm{rad} \simeq 3.482\text{ cycles}.
$$
Subtract $2\pi$ three times to get $3.028\,\mathrm{rad}$ ($173.5^\circ$), so $\cos\theta_Z \simeq -0.99354$. The four equatorial fidelities $F_{xy} = (1 + \cos\theta_Z)/2 \simeq 0.00323$ are almost $0$. Average them with the two $z$ fidelities $1.000$ to obtain $(2\times 1.000 + 4\times 0.00323)/6 \simeq 0.33549$.

## Looking back {#sec-epilogue}

Four points connect Chapters 7–14.

1. A map of $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$ gives energy separations. Valley excitation also depends on coupling phase $\phi_v(X)$ and the trajectory of the eigenvectors.
2. A resonance at $E_Z \simeq E_{\mathrm{VS}}$ needs projected matrix element $M \neq 0$ to couple the states. Longitudinal $\kappa$ and transverse $M$ play different roles.
3. Match preparation and readout to the experiment. Use projectors to find spin and valley occupations. Spin coherence measures transverse components. Six-axis fidelity characterizes a channel, while PSB reads through charge. Average the spin density matrix before calculating ensemble coherence.
4. Reliable computation and a realistic device model require separate checks. Start from a fixed basis $\to$ justify the projection $\to$ validate limiting cases $\to$ constrain device inputs and uncertainties.

[Appendix A](../../appendices/A/appendixA.en.md) uses the same forward calculation to determine how small design changes affect the observables.

\Needspace{83mm}

### References

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). Alloy disorder and complex valley-coupling landscapes. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Local valley splitting and conveyor spin coherence. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. Y. Oda, M. P. Losert, and J. P. Kestner, *Physical Review Letters* **136**, 020802 (2026). Suppression of valley excitation and valley-induced spin dephasing. [DOI](https://doi.org/10.1103/s624-dvvs)
4. A. Hosseinkhani and G. Burkard, *Physical Review B* **104**, 085309 (2021). Interface steps, intervalley dipoles, and spin–valley mixing. [DOI](https://doi.org/10.1103/PhysRevB.104.085309)
5. A. Hosseinkhani and G. Burkard, *Physical Review B* **106**, 075415 (2022). Interference of synthetic and intrinsic SOC. [DOI](https://doi.org/10.1103/PhysRevB.106.075415)
6. SciPy documentation. [solve_ivp and DOP853](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html), [matrix exponential expm](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.expm.html).
7. J. R. F. Lima and G. Burkard, *Physical Review B* **111**, 235439 (2025). Equal gaps and different eigenvector routes. [DOI](https://doi.org/10.1103/y4xf-zjjx)
8. P. Huang and X. Hu, *Physical Review B* **90**, 235315 (2014). Spin–valley mixing and relaxation hot spots. [DOI](https://doi.org/10.1103/PhysRevB.90.235315)
9. M. Künne et al., *Nature Communications* **15**, 4977 (2024). SpinBus and valley-dependent spin splitting. [DOI](https://doi.org/10.1038/s41467-024-49182-4)
10. T. Salamone et al., *Physical Review B* **113**, 115304 (2026). Two-band $\mathbf k\cdot\mathbf p$ and intervalley dipoles. [DOI](https://doi.org/10.1103/vhwf-qbnc)
