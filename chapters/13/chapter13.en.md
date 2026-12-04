---
title: "Observables in Shuttling Experiments"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 13"
---

# Chapter 13. Observables in Shuttling Experiments

Chapter 12 calculated the probability of a simultaneous spin and valley flip. In the lab you see a charge-sensor trace. You classify particular traces as singlet returns and estimate their fraction over thousands of repetitions. A drop in the oscillation amplitude could reflect spin flips, spin dephasing, or residual valley excitation that changes tunneling during readout.

If a simulation gives $20\%$ valley excitation, should spin coherence drop by $20\%$? It depends on the preparation and how you read the output. We'll calculate valley excitation, spin flips, coherence, six-axis transfer fidelities before and after phase correction, and the charge-sensor signal. Then we'll consider charge noise, valley relaxation, and the interpretation of experimental maps.

## 13.1 Preparing the input and projecting the output {#sec-preparation-and-projectors}

At $X_i$ let $\rho_{s,i}$ be the spin to transport and $|g_i\rangle$ the local valley ground state. Far from spin–valley resonance, with weak mixing and separate preparations, the input is $\rho_i = \rho_{s,i} \otimes |g_i\rangle\langle g_i|$.

At $X_f$ the four-level state is $\rho_f$. Choose a projector for each outcome of interest.

$$
\begin{aligned}
P_e &= \operatorname{Tr}\!\left[\rho_f\,(I_s \otimes |e_f\rangle\langle e_f|)\right],\\
P_{\downarrow} &= \operatorname{Tr}\!\left[\rho_f\,(|\downarrow_f\rangle\langle\downarrow_f| \otimes I_v)\right],\\
P_{\downarrow,e} &= \operatorname{Tr}\!\left[\rho_f\,(|\downarrow_f\rangle\langle\downarrow_f| \otimes |e_f\rangle\langle e_f|)\right].
\end{aligned}
$$

- **$P_e$, valley excitation.** Sum over spins $|\uparrow\rangle, |\downarrow\rangle$ using $I_s$ and count population in the local excited valley $|e_f\rangle$. Even after propagating in $\{|+z\rangle, |-z\rangle\}$, project onto $|e_f\rangle$ from the destination Hamiltonian.
- **$P_\downarrow$, spin-down population.** Sum over valley using $I_v$. For an $|\uparrow\rangle$ input and a matched spin axis at the destination, this is the spin-flip probability.
- **$P_{\downarrow,e}$, joint population.** Count only spin down and excited valley together. The flip-flop of Chapter 12 is one pathway to this outcome.

> **Strong mixing and the readout ramp.** Even when $X_f$ lies near $E_Z \approx E_{\mathrm{VS}}$, the projectors define the product-basis components. If spectroscopy or readout selects a full dressed eigenstate of the four-level Hamiltonian, use that projector or the actual measurement operator. Include the ramp dynamics if the ramp to the readout point changes the state.

**Example 13.1. Three probabilities from four populations.** Spin up has ground- and excited-valley populations $0.70$ and $0.20$. Spin down has $0.05$ in each valley. The projectors give $P_e = 0.20 + 0.05 = 25\%$, $P_\downarrow = 0.05 + 0.05 = 10\%$, and $P_{\downarrow,e} = 5\%$.

Equal populations can hide different phases. In $|+x, g\rangle$ and $|-x, g\rangle$ the ground-valley populations are $0.50$ per spin, with $0$ in the excited valley. The spin states are orthogonal.


## 13.2 What happens to spin coherence when valley is unread? {#sec-reduced-spin}

For ideal spin readout insensitive to valley, trace over valley to get the reduced spin density matrix $\rho_s = \operatorname{Tr}_v \rho_f$. Section 13.4 handles valley-dependent readout separately. The off-diagonal element $(\rho_s)_{\downarrow\uparrow}$ of $\rho_s$ is the sum of the spin-coherence entries in the ground- and excited-valley blocks.

$$
(\rho_s)_{\downarrow\uparrow}
= \langle\downarrow, g\mid\rho_f\mid\uparrow, g\rangle
+ \langle\downarrow, e\mid\rho_f\mid\uparrow, e\rangle .
$$

The ladder operator $\sigma_+ = (\sigma_x + i\sigma_y)/2 = |\uparrow\rangle\langle\downarrow|$ has expectation $\langle\sigma_+\rangle = \operatorname{Tr}(\rho_s\sigma_+) = (\rho_s)_{\downarrow\uparrow} = (\langle\sigma_x\rangle + i\langle\sigma_y\rangle)/2$. For a pure equatorial state such as $|+x\rangle$, the largest $|(\rho_s)_{\downarrow\uparrow}|$ is $1/2$. Multiply by $2$ to define spin coherence $C_{xy}$ on a scale from $0$ to $1$.

$$
\boxed{
\langle\sigma_x\rangle + i\langle\sigma_y\rangle
= 2\langle\sigma_+\rangle = 2(\rho_s)_{\downarrow\uparrow},
\qquad
C_{xy} = 2|\langle\sigma_+\rangle| = \sqrt{\langle\sigma_x\rangle^2 + \langle\sigma_y\rangle^2}.
}
$$

The quantity $C_{xy}$ is the length of the Bloch-vector projection onto the $xy$ plane. For $|+x\rangle$, $1$. For $|\uparrow\rangle$, $0$. Both states are pure, so $C_{xy}$ and the purity $\operatorname{Tr}(\rho_s^2)$ measure different things.

**Can a mixed state precess?** With a transverse component and a common $Z$ rotation, the vector inside the sphere retains length $C_{xy}$ in the plane and height $r_z$ while precessing about $z$. An axial state such as $|\uparrow\rangle$ stays put. Ongoing phase noise can reduce $C_{xy}$. One Bloch vector describes one spin's averages. A singlet's two-spin correlations require a joint description.

**Example 13.2. Same valley excitation $20\%$, different coherence.** Start with $|+x\rangle = (|\uparrow\rangle + |\downarrow\rangle)/\sqrt{2}$ and $|g_i\rangle$ and finish with valley populations $p_g = 0.8$ and $p_e = 0.2$. Neglect flips and take the valley branching probabilities to be input-spin independent. For $\theta_g$ and $\theta_e$ keep the spin axis $z$ fixed. If the two branches rotate by $\theta_g = 1.000\,\mathrm{rad}$ and $\theta_e = \theta_g + \delta\theta$ about $Z$, the joint pure state is

$$
|\Psi_f\rangle
= \sqrt{0.8}\,\frac{|\uparrow\rangle + e^{i\theta_g}|\downarrow\rangle}{\sqrt{2}}\,|g_f\rangle
+ \sqrt{0.2}\,\frac{|\uparrow\rangle + e^{i\theta_e}|\downarrow\rangle}{\sqrt{2}}\,|e_f\rangle.
$$

Each valley component's overall phase drops out of the partial trace. Call the spin states in the two fractions $|\psi_g\rangle$ and $|\psi_e\rangle$. The reduced state is $\rho_s = 0.8\,|\psi_g\rangle\langle\psi_g| + 0.2\,|\psi_e\rangle\langle\psi_e|$. The complex factor $L$ multiplying the transverse vector and the coherence $C_{xy} = |L|$ are

$$
L = p_g e^{i\theta_g} + p_e e^{i\theta_e}
= e^{i\theta_g}\bigl(0.8 + 0.2\,e^{i\delta\theta}\bigr),
\qquad
C_{xy} = |L| = \bigl|0.8 + 0.2\,e^{i\delta\theta}\bigr|.
$$

The overall factor $e^{i\theta_g}$ has $|e^{i\theta_g}| = 1$. It rotates the entire vector without changing its length. The relative phase $\delta\theta = \theta_e - \theta_g$ sets the angle between the two weighted vectors in Figure 13.1.

\Needspace{69mm}

![**Figure 13.1.** (a) Equatorial vectors for Example 13.2 ($p_g = 0.8, p_e = 0.2, \theta_g = 1.0\,\mathrm{rad}, \delta\theta = \pi/2$). The common phase $\theta_g$ rotates the sum. The excited-valley vector leads by $\pi/2$, leaving length $C_{xy} \simeq 0.825$ and angle $\theta_{\mathrm{eff}} \simeq 1.245\,\mathrm{rad}$. (b) Coherence $C_{xy}$ as phase $\theta_e - \theta_g$ varies at fixed excitation $p_e$.](figures/valley-conditioned-coherence.png){#fig-valley-conditioned-coherence}

- **$\delta\theta = 0$, equal spin phases:** $C_{xy} = |0.8 + 0.2| = 1.000$ ($100\%$). There is $20\%$ valley excitation without any loss of spin coherence.
- **$\delta\theta = \pi/2$ ($90^\circ$):** $L = e^{i\cdot 1.000}(0.8 + 0.2i) \implies C_{xy} = \sqrt{0.8^2 + 0.2^2} = \sqrt{0.68} \simeq 0.8246$ ($82.5\%$), with effective angle $\theta_{\mathrm{eff}} = 1.000 + \arctan(0.2/0.8) \simeq 1.245\,\mathrm{rad}$.
- **$\delta\theta = \pi$ ($180^\circ$):** The vectors oppose one another, giving $C_{xy} = |0.8 - 0.2| = 0.600$ ($60.0\%$).

The excitation is $P_e = 20\%$ in all three cases, while coherence takes values $100\%$, $82.5\%$, and $60.0\%$. We are adding weighted spin expectation vectors. The partial trace removes the cross terms between orthogonal valleys and keeps the spin phase inside each valley block.




## 13.3 Six-axis fidelity before and after phase correction {#sec-fidelity-and-calibration}

For a pure target $|\psi_{\mathrm{tar}}\rangle$, the fidelity is $F = \langle\psi_{\mathrm{tar}}|\rho_s|\psi_{\mathrm{tar}}\rangle$, or $F = (1 + \mathbf r_{\mathrm{tar}}\cdot\mathbf r_f)/2$ in Bloch form. In Example 13.2 ($\delta\theta = \pi/2$), the ideal transfer preserves the input. The uncorrected fidelity for an equatorial input $|\pm x\rangle, |\pm y\rangle$ is $F_{\mathrm{uncal}} = (1 + \operatorname{Re} L)/2 = (1 + 0.8246\cos 1.245)/2 \simeq 0.632$.

If the common rotation is repeatable, undo $\theta_{\mathrm{eff}} \simeq 1.245\,\mathrm{rad}$ with a virtual $Z$ gate (Part I, Chapter 3). Fix the angle using independent calibration data and apply it to every test input. The equatorial fidelity rises to $F_{\mathrm{cal}} = (1 + |L|)/2 = (1 + 0.8246)/2 \simeq 0.912$.

| Input | $F$ before correction | $F$ after virtual $Z$ | Sensitivity |
|---|---:|---:|---|
| $|+x\rangle,\ |-x\rangle$ | $0.632$ | $0.912$ | Sensitive to $Z$ phase and $C_{xy}$ |
| $|+y\rangle,\ |-y\rangle$ | $0.632$ | $0.912$ | Sensitive to $Z$ phase and $C_{xy}$ |
| $|\uparrow\rangle,\ |\downarrow\rangle$ | $1.000$ | $1.000$ | Populations preserved by $Z$ rotation |
| **Six-state mean ($F_{\mathrm{avg}}$)** | **$0.755$** | **$0.942$** | After correction: $F_{\mathrm{proc}} = 0.912$ |

Figure 13.2(b) compares five measures of the same transfer. The $z$ populations are preserved at $100\%$, while equatorial $C_{xy}$ is $82.5\%$. Ground-valley return is $80.0\%$ for any input. Average the six fidelities to get $75.5\%$ before correction and $94.2\%$ after it. The virtual $Z$ undoes the deterministic rotation. The shortened transverse length $C_{xy} = |L|$ remains.

![**Figure 13.2.** (a) Fidelity for six input axes in Example 13.2 ($\delta\theta = \pi/2$). One virtual $Z$ raises all four equatorial fidelities from $0.632$ to $0.912$ (mean $0.755 \to 0.942$). The two $z$ inputs are insensitive to phase. (b) Five measures of the same transfer.](figures/axis-fidelity.png){#fig-axis-fidelity}

### Why six inputs give the spherical average

Prepare valley in a fixed state and keep all outcomes so the spin channel is trace preserving. Undo the target unitary, then write the affine Bloch map $\mathbf r \mapsto T\mathbf r + \mathbf t$. The mean of the two inputs on axis $\pm i$ is $(1 + T_{ii})/2$ because the translation $\mathbf t$ cancels between opposite inputs. The six-axis average is

$$
F_{\mathrm{avg},6} = \frac{1}{2} + \frac{\operatorname{Tr} T}{6},
\qquad
F_{\mathrm{avg}} = \frac{2F_{\mathrm{proc}} + 1}{3}.
$$

This equals the spherical average, the **average gate fidelity** $F_{\mathrm{avg}}$. Process fidelity $F_{\mathrm{proc}}$ is the overlap with the ideal normalized Choi state (after correction, $F_{\mathrm{proc}} = (3\times 0.9415 - 1)/2 \simeq 0.912$ in this example). One singlet-return probability does not determine a six-state average. For a postselected process report the success probability alongside conditional fidelity. [1]




## 13.4 Singlet return and Pauli spin blockade readout {#sec-singlet-return-and-psb}

Prepare the reference and moving spins in $|S\rangle = (|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)/\sqrt{2}$. Rotate only the moving spin by $\theta$ about $Z$ relative to the reference. The ideal singlet-return probability is

$$
P_S = \left|\langle S\mid (I \otimes R_z(\theta))\mid S\rangle\right|^2
= \frac{1 + \cos\theta}{2}.
$$

For the valley-dependent rotations without flips in Example 13.2, $P_S = (1 + \operatorname{Re} L)/2$. Vary the analysis phase $\vartheta$: $\operatorname{Re} L$ becomes $\operatorname{Re}(e^{-i\vartheta} L)$. The peak-to-peak return contrast is $|L| = C_{xy}$, and the sinusoidal amplitude is $|L|/2$.

\Needspace{108mm}

### How an excited valley can lift spin blockade

In **Pauli spin blockade** (PSB) readout, the charge sensor checks whether the dot pair goes from $(1,1)$ to $(0,2)$ (Part I, Chapter 2). [2]

- **Ordinary blockade.** Both electrons are in $|g\rangle$. The lowest orbital–valley state $|g, g\rangle$ in $(0,2)$ is exchange symmetric. The Pauli principle allows spin singlet $S(1,1)$ to enter $(0,2)$. A symmetric triplet $T(1,1)$ is blocked from $(0,2)$ and stays in $(1,1)$ (Figure 13.3(a), top).
- **Residual valley excitation.** If the moving electron stays in $|e\rangle$, the $(0,2)$ configuration can have the antisymmetric combination $(|g,e\rangle - |e,g\rangle)/\sqrt{2}$ and a spin triplet. If that level lies in the readout window and tunneling is allowed, triplet $T(1,1)$ can enter $T(0,2)$ and be classified as a singlet. The spin can be preserved at $100\%$ even as readout contrast falls. The magnitude depends on the window, tunnel matrix element, valley lifetime, and measurement time.

**Example 13.3. Actual singlet versus sensor classification.** Take the true-positive probability $a = 0.95$ and false-positive probability $b = 0.10$. The two-rate model gives

$$
P_{\mathrm{read}} = a P_S + b(1 - P_S) = b + (a - b)P_S.
$$

As $P_S$ goes from $0.20$ to $0.80$, the classified probability goes from $0.27$ to $0.78$. Peak-to-peak contrast falls from $0.60$ to $0.51$, a ratio $a - b = 0.85$. The intercept $b$ is the classified fraction for all-triplet input. If $a, b$ vary with valley, use valley-conditioned probabilities or a more general POVM.

![**Figure 13.3.** (a) Ordinary PSB in $|g\rangle$ and triplet leakage via an antisymmetric valley state when $|e\rangle$ is occupied. (b) For $a = 0.95, b = 0.10$, true singlet probability $P_S$ (teal) and observed $P_{\mathrm{read}}$ (dashed brown), with ranges $0.60$ and $0.51$.](figures/readout-contrast.png){#fig-readout-contrast}


\clearpage

## 13.5 Charge noise and random valley relaxation {#sec-charge-noise}

Suppose oxide or interface traps displace the dot by $\delta X(t)$. Sample the fixed valley and field maps at the same actual position $X(t) + \delta X(t)$. To first order the same fluctuation $\delta X$ enters both energies.

$$
\delta\Delta_{\mathrm{int}} \simeq (\partial_X \Delta_{\mathrm{int}})\,\delta X,
\qquad
\delta E_Z \simeq (\partial_X E_Z)\,\delta X.
$$

- **Correlated detuning noise.** The resonance detuning fluctuates as $\delta(E_Z - E_{\mathrm{VS}}) \simeq (\partial_X E_Z - \partial_X E_{\mathrm{VS}})\,\delta X$. Equal-sign slopes partly cancel and opposite signs reinforce. Problem 5 compares the numbers.
- **Beyond rigid displacement.** Gate fluctuations can also cause a fluctuation $\delta\mathcal{E}_z(t)$ in the vertical electric field or change the envelope widths $a_x$ and $a_y$. Interface overlap, the valley splitting $E_{\mathrm{VS}}$, and the $g$ factor can then vary even when the dot center is fixed. Model the common voltage response and check for double counting.

A longitudinal gradient turns position noise into fluctuations in Zeeman splitting and hence spin dephasing. A transverse gradient $b_\perp$ gives the AC field for EDSR when we shake the dot. If $\langle g|\xi|e\rangle$ is nonzero it can also contribute to $M_{\mathrm{syn}}$ during shuttling; the total depends on interference with intrinsic SOC (Section 11.3).

**Example 13.4. Gaussian $C_{xy}(T)$ decay from quasistatic charge noise.** Fix the spin axis and the ground valley, with gradient $\partial_X E_Z = 0.20\,\mu\mathrm{eV/nm}$. Within a shot the displacement is almost constant. Across shots it is Gaussian with mean $0$ and standard deviation $\sigma_X = 0.30\,\mathrm{nm}$. At time $T$ the phase spread and coherence are

$$
\sigma_\theta(T) = \frac{|\partial_X E_Z|\,\sigma_X T}{\hbar},
\qquad
C_{xy}(T) = \left|\left\langle e^{i\delta\theta}\right\rangle\right| = e^{-\sigma_\theta(T)^2/2} = e^{-(T/T_2^*)^2}.
$$

At $T = 10\,\mathrm{ns}$, we get $\sigma_\theta = 0.20 \times 0.30 \times 10 / 0.6582 \simeq 0.912\,\mathrm{rad}$ and $C_{xy}(10\,\mathrm{ns}) = e^{-0.912^2/2} \simeq 0.660$, with characteristic time $T_2^* = \sqrt{2}\hbar / (|\partial_X E_Z|\sigma_X) \simeq 15.5\,\mathrm{ns}$. Outside the quasistatic regime, the phase variance can have a different time dependence.

\Needspace{100mm}

**Example 13.5. A valley can relax and leave a phase behind.** Take $p_{e,0}=0.30$ and an excited-valley frequency higher by $\Delta f_Z=10\,\mathrm{MHz}$. The spin precesses about the same $z$ axis in either valley. The relative phase between the two branches grows at a rate $\Delta\omega=2\pi\Delta f_Z\simeq 0.0628\,\mathrm{rad/ns}$. At common field $B$, different $g$ factors give $\Delta\omega=(g_e-g_g)\mu_B B/\hbar$. Neglect spin flips and re-excitation. Allow one decay with mean lifetime $T_{1,v}$.

Read at $T$. A shot that decays at $t<T$ accumulates extra phase $\Delta\omega\,t$. A shot that has not decayed by $T$ gets $\Delta\omega\,T$. Two shots that decay at $5\,\mathrm{ns}$ and $25\,\mathrm{ns}$ can both finish in the ground valley and still have spin phases differing by $1.26\,\mathrm{rad}$.

Write the rate as $\Gamma=1/T_{1,v}$ and remove the common ground-valley phase. The average phase factor $\chi_e(T)$ for initially excited shots combines the decayed and surviving shots.

$$
\begin{aligned}
\chi_e(T)
&= \int_0^T \Gamma e^{-\Gamma t} e^{i\Delta\omega t}\,dt
  + e^{-\Gamma T}e^{i\Delta\omega T}\\
&= \frac{\Gamma-i\Delta\omega e^{-(\Gamma-i\Delta\omega)T}}
         {\Gamma-i\Delta\omega}.
\end{aligned}
$$

\Needspace{47mm}

The full coherence is $C_{xy}(T)=|(1-p_{e,0})+p_{e,0}\chi_e(T)|$ and the residual excited population is $P_e(T)=p_{e,0}e^{-\Gamma T}$. For times long compared with the lifetime, $P_e(T)$ is nearly zero, but the phase average is

$$
C_{xy}(\infty)
= \left|(1-p_{e,0})+\frac{p_{e,0}}{1-i\Delta\omega T_{1,v}}\right|.
$$

| Lifetime $T_{1,v}$ | $\Delta\omega T_{1,v}$ | Long-time $C_{xy}$ |
|---:|---:|---:|
| $1\,\mathrm{ns}$ | $0.0628$ | $0.999$ |
| $10\,\mathrm{ns}$ | $0.628$ | $0.925$ |
| $200\,\mathrm{ns}$ | $12.57$ | $0.702$ |

Fast decay returns the state before the phases separate. For slow decay and a sufficiently long observation time, the excited branch spreads in phase and only the initial ground-valley weight $0.700$ contributes much coherence. At $T_{1,v}=200\,\mathrm{ns}$ and readout $T=50\,\mathrm{ns}$, we still have $P_e(T)\simeq 0.234$ and $C_{xy}(T)\simeq 0.472$. With no decay during $50\,\mathrm{ns}$ the phase difference is $\pi$ and gives $C_{xy}=0.400$. Readout time matters even in the same model.

> **Exponential versus Gaussian decay.** The time $T_1$ describes relaxation of spin populations. The Markovian exponential model can give $1/T_2 = 1/(2T_1) + 1/T_\phi$. The Gaussian envelope $e^{-(T/T_2^*)^2}$ of Example 13.4 comes from quasistatic noise and does not follow that exponential relation.

![**Figure 13.4.** (a) Gaussian coherence decay in Example 13.4 ($\partial_X E_Z = 0.20\,\mu\mathrm{eV/nm}$) for displacements $\sigma_X = 0.10, 0.30, 0.50\,\mathrm{nm}$. Curves and 15,000 Monte Carlo samples agree. (b) Example 13.5 ($p_{e,0}=30\%$, $\Delta f_Z=10\,\mathrm{MHz}$). Long-time coherence (solid) and readout at $T=50\,\mathrm{ns}$ (dashed). Dots sample random decay times for comparison with the long-time result.](figures/noise-and-valley-decay.png){#fig-noise-and-valley-decay}


\Needspace{38mm}

## 13.6 What can we infer from experiment? {#sec-comparing-experiment}

Volmer et al. (*Nature Communications*, 2026) compared a spectroscopic splitting map with singlet returns after conveyor shuttling. [3]

- **Fig. 3(a)** overlays the $E_{\mathrm{VS}}$ profile and the Zeeman splittings for fields $1.7$, $0.3$, and $0.1\,\mathrm{T}$.
- **Figs. 3(b–d)** show returns as distance and one-way time vary. **Figs. 3(e–g)** give Fourier components versus distance. At $0.1\,\mathrm{T}$, the first mapped resonance is near $230\,\mathrm{nm}$ and the return contrast falls near $240\,\mathrm{nm}$. Fourier components weaken in the same region in Fig. 3(g).
- Oda et al. (*PRL*, 2026) studied local speed control when a small valley gap causes excitation and subsequent spin dephasing. [4]

![**Figure 13.5.** Four steps from measurement to a Hamiltonian. A map of $E_{\mathrm{VS}}$ and spin coherence constrain the inference. They do not fix the phase $\phi_v(X)$ and the full local operator $H_{\mathrm{sv}}^{\mathrm{proj}}(X)$ without further assumptions or data.](figures/inference-hierarchy.png){#fig-inference-hierarchy}

\clearpage

### From measurements to a Hamiltonian

Count sensor classifications first. Fit curves to extract an energy or a decay time. Then ask which Hamiltonians account for the signal. Volmer et al.'s $\Delta_{\mathrm{sv}}$ is the off-diagonal element's magnitude $|M|$ in Chapters 11–12. The on-resonance splitting is $2|M|$. See [Appendix B.2](../../appendices/B/appendixB.en.md#sec-b-energies). [3]

| Step | Category | Example from Volmer et al. (2026) | Interpretation |
|----------|------------------|-------------------------------------------|-----------------------------|
| **1** | **Direct observations** | Sensor trace, fraction classified as singlet, local spectroscopy | The fraction includes preparation, transport, and readout |
| **2** | **Fits and interpolation** | $40\,\mathrm{nm}\times 400\,\mathrm{nm}$ interpolated $E_{\mathrm{VS}}$ map ($1.5\text{--}200\,\mu\mathrm{eV}$), slope $|\partial_X E_{\mathrm{VS}}| \approx 3\,\mu\mathrm{eV/nm}$ near resonance, and $T_1, T_2^*$ | Depend on fit assumptions and interpolation |
| **3** | **Model-dependent interpretation** | Simulation of Fig. 3(f) at $0.3\,\mathrm{T}$ assumes $\Delta_{\mathrm{sv}}\lesssim300\,\mathrm{neV}$ [3] | Input range for the off-diagonal coupling |
| **4** | **Further constraints needed** | Spatial valley coupling phase and full operator $H_{\mathrm{sv}}^{\mathrm{proj}}(X)$ | Require added spectroscopy or microscopic modeling, with checks for a new device |



One approach uses valley-resolved $g$-factor maps and a theoretical relation to infer the complex coupling. See the separate preprint cited as reference 59 in [3]. The phase inference uses both the model relation and the basis-phase convention (Section 7.6).



A map of $E_{\mathrm{VS}}$ and coherence data do not uniquely specify the four-level Hamiltonian. First, $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$ leaves the phase path $\phi_v(X)$ free. Second, the signal can combine excitation $+\Delta g$, flips $M$, hot-spot relaxation $T_1$, reduced PSB contrast, and charge noise. Separating those terms requires more measurements or microscopic constraints.

Chapter 14 constructs a minimal fixed-basis forward model, evaluates the projectors and spin channel, and proceeds through five validation steps.


\clearpage

## Concept Checks {#sec-concept-check}

1. Give two ways $C_{xy}$ can decrease even if the excited-valley population is nearly zero at arrival.
2. How do a repeatable phase $\theta_{\mathrm{eff}}$ and readout contrast $a - b$ change a singlet-return fringe? How can you separate them?
3. If an input $|\uparrow\rangle$ gives fidelity $1$, did every spin superposition transfer perfectly?
4. With spin preserved at $100\%$, why can residual $|e\rangle$ lower PSB contrast?

## Problems {#sec-exercises}

**Problem 1. Changing only the relative phase.** In Example 13.2 ($p_g = 0.8, p_e = 0.2$), set $\theta_e - \theta_g = \pi$ and apply a virtual $Z$. Find (a) $C_{xy}$ and the equatorial fidelity, then (b) six-axis $F_{\mathrm{avg},6}$ and process fidelity $F_{\mathrm{proc}}$.

**Problem 2. Partial trace for arbitrary $\delta\theta = 120^\circ$.** Use the phase model with $p_g = 0.75, p_e = 0.25$, ground-valley angle $\theta_g = 0.800\,\mathrm{rad}$, and $\theta_e - \theta_g = 120^\circ$ ($2\pi/3$).
(a) Find $C_{xy} = |L|$ and effective angle $\theta_{\mathrm{eff}}$.
(b) Find both six-axis average fidelities, before and after correction.

**Problem 3. Inverting the readout calibration.** In Example 13.3 ($a = 0.95, b = 0.10$), a fraction $P_{\mathrm{read}} = 0.61$ is classified as singlet. Find $P_S$. Why does one inverse formula fail if contrast depends on valley?

**Problem 4. Coherent hold $\Delta g$ and random decay $T_{1,v}$.** Take $p_{e,0}=0.30$ and a frequency difference $\Delta f_Z = 15\,\mathrm{MHz}$.
(a) With no decay, find $t_\pi$ ($\mathrm{ns}$) for phase $\pi$ and evaluate $C_{xy}(t_\pi)$.
(b) For random decay with mean $T_{1,v} = 40\,\mathrm{ns}$, find $\Delta\omega T_{1,v}$ and long-time coherence $C_{xy}(\infty)$. Compare taking $T\to\infty$ first at each finite $T_{1,v}$ and then letting $T_{1,v}\to\infty$, with holding $T$ fixed while letting $T_{1,v}\to\infty$.

**Problem 5. Common position noise $\delta X$.** Near a resonance take $\partial_X E_Z = 0.20\,\mu\mathrm{eV/nm}$ and $\partial_X E_{\mathrm{VS}} = 0.23\,\mu\mathrm{eV/nm}$, with position deviation $\sigma_X = 0.30\,\mathrm{nm}$ as in Example 13.4.
(a) Sample both energies at $X + \delta X$. Find the standard deviation of $\delta = E_Z - E_{\mathrm{VS}}$.
(b) Compare with treating the energy fluctuations as independent.

**Problem 6. Position stability for a coherence target.** In Example 13.4 ($\partial_X E_Z = 0.20\,\mu\mathrm{eV/nm}$, $T = 10\,\mathrm{ns}$), require $C_{xy}(10\,\mathrm{ns})$ of at least $99\%$ ($0.99$). What is the largest $\sigma_X$ in $\mathrm{pm}$?


\clearpage

### Answers to Concept Checks

**Answer 1.** Position noise in a gradient causes Gaussian $T_2^*$ decay even without valley excitation. Alternatively, excitation followed by decay at a random $t_{\mathrm{decay}}$ can leave $P_e$ near zero but a random relative spin phase.

**Answer 2.** Sweep $\vartheta$. A common rotation shifts the fringe horizontally; readout contrast $a - b$ scales its amplitude. Calibrate $a$ and $b$ independently to distinguish reduced readout contrast from loss of $|L|$.

**Answer 3.** A rotation about $Z$ or dephasing ($T_\phi$) preserves $|\uparrow\rangle, |\downarrow\rangle$, leaving $z$ fidelity $1$. Test an equatorial input such as $|+x\rangle$ to probe phase. The six-input average standardizes the comparison.

**Answer 4.** For both electrons in $|g\rangle$, the symmetric valley $|g,g\rangle$ blocks triplet entry to $(0,2)$. With $|e\rangle$ occupied, the antisymmetric $(|g,e\rangle - |e,g\rangle)/\sqrt{2}$ can permit triplet entry to $T(0,2)$ and false singlet classification. This increases $b$ and reduces $a - b$.

\Needspace{55mm}

### Solutions

**Solution 1.**

(a) The vectors point in opposite directions and give $C_{xy} = |0.8 - 0.2| = 0.600$. With common rotation removed, each equatorial fidelity is $F_{\mathrm{cal},xy} = (1 + 0.600)/2 = 0.800$.

(b) The $z$ inputs both give $1.000$, so the six-axis average is $F_{\mathrm{avg},6} = (4\times 0.800 + 2\times 1.000)/6 \simeq 0.867$. By $F_{\mathrm{avg}} = (2F_{\mathrm{proc}} + 1)/3$ the process fidelity is $F_{\mathrm{proc}} = (3\times 0.8667 - 1)/2 = 0.800$.

\Needspace{46mm}

**Solution 2.**

(a) From $e^{i\cdot 120^\circ} = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$:
$$
0.75 + 0.25\!\left(-\frac{1}{2} + i\frac{\sqrt{3}}{2}\right)
= 0.625 + i\,\frac{\sqrt{3}}{8} \simeq 0.625 + i\,0.2165.
$$
This gives $C_{xy} = \sqrt{(5/8)^2 + (\sqrt{3}/8)^2} = \sqrt{0.4375} \simeq 0.6614$ ($66.1\%$). The added angle is $\arctan(0.2165/0.625) \simeq 0.3335\,\mathrm{rad}$ ($19.1^\circ$) and the full angle is $\theta_{\mathrm{eff}} = 0.800 + 0.3335 \simeq 1.134\,\mathrm{rad}$.

(b) Both $z$ inputs have fidelity $1.000$.

- **Before:** $F_{\mathrm{uncal},xy} = \frac{1 + 0.6614\cos(1.1335)}{2} \simeq 0.640$, $F_{\mathrm{avg},6} = (4\times 0.6401 + 2)/6 \simeq 0.760$ ($76.0\%$).
- **After:** $F_{\mathrm{cal},xy} = \frac{1 + 0.6614}{2} \simeq 0.831$, $F_{\mathrm{avg},6} = (4\times 0.8307 + 2)/6 \simeq 0.887$ ($88.7\%$).

**Solution 3.**

Solve $P_{\mathrm{read}} = b + (a - b)P_S$ for $P_S = (0.61 - 0.10)/(0.95 - 0.10) = 0.600$. With valley-dependent readout, different coefficients $a_g, b_g, a_e, b_e$ multiply each valley's singlet and triplet populations. One sensor fraction cannot recover all of those populations.

\Needspace{64mm}

**Solution 4.**

(a) From $\Delta\omega = 2\pi\Delta f_Z = 2\pi\times 0.015 \simeq 0.09425\,\mathrm{rad/ns}$, $t_\pi = \pi/\Delta\omega = 1/(2\Delta f_Z) \simeq 33.3\,\mathrm{ns}$. At this time $\delta\theta = \pi$, giving $C_{xy}(t_\pi) = |0.70 - 0.30| = 0.400$ ($40.0\%$).

(b) Use $\Delta\omega\,T_{1,v} = 2\pi(0.015\,\mathrm{ns}^{-1})(40\,\mathrm{ns}) = 1.2\pi$ in the complex sum.
$$
0.70 + \frac{0.30}{1 - 1.2\pi i}
= 0.70 + 0.30\,\frac{1 + 1.2\pi i}{1 + (1.2\pi)^2}
\simeq 0.719721 + 0.074346i.
$$
The result is $C_{xy} = \sqrt{0.719721^2 + 0.074346^2} \simeq 0.724$ ($72.4\%$). Waiting long enough at each lifetime makes $C_{xy}(\infty)$ approach $1-p_{e,0}=0.700$ as the lifetime increases. At fixed $T$, sending $T_{1,v}\to\infty$ gives $C_{xy}(T)=|0.70+0.30e^{i\Delta\omega T}|$. This oscillates with $T$ and equals $0.400$ at the $t_\pi$ in (a).

\Needspace{42mm}

**Solution 5.**

(a) Let $\Delta\delta$ denote the fluctuation in the detuning $\delta = E_Z - E_{\mathrm{VS}}$. With shared position noise, the difference of the slopes gives $\Delta\delta = -(0.03\,\mu\mathrm{eV/nm})\,\delta X$. Hence $\sigma_\delta = 0.009\,\mu\mathrm{eV}$ ($9\,\mathrm{neV}$).

(b) Independent fluctuations add in variance, giving $\sigma_{\delta,\mathrm{indep}} = 0.30\sqrt{0.20^2 + 0.23^2} \simeq 0.0914\,\mu\mathrm{eV}$ ($91.4\,\mathrm{neV}$). Ignoring this cancellation overestimates the detuning noise by a factor of about ten.

**Solution 6.**

Use $C_{xy}(10\,\mathrm{ns}) = e^{-\sigma_\theta^2/2} \ge 0.99 \implies \sigma_\theta \le \sqrt{-2\ln(0.99)} \simeq 0.1418\,\mathrm{rad}$. With $\sigma_\theta = |\partial_X E_Z|\sigma_X T / \hbar$:
$$
\sigma_X \le \frac{0.1418 \times 0.6582}{0.20 \times 10} \simeq 0.0467\,\mathrm{nm} = 46.7\,\mathrm{pm}.
$$

\Needspace{55mm}

### References

1. M. A. Nielsen, *Physics Letters A* **303**, 249–252 (2002). Average gate fidelity and process fidelity. [DOI](https://doi.org/10.1016/S0375-9601(02)01272-0)
2. J. R. Petta et al., *Science* **309**, 2180–2184 (2005). Singlet preparation and spin-blockade readout in a double dot. [DOI](https://doi.org/10.1126/science.1116955)
3. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Valley maps, conveyor coherence (Fig. 3), and reference 59. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
4. Y. Oda, M. P. Losert, and J. P. Kestner, *Physical Review Letters* **136**, 020802 (2026). Speed control, valley excitation, and spin dephasing. [DOI](https://doi.org/10.1103/s624-dvvs)
