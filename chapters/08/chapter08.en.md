---
title: "A Quantum Dot Moving Through Disorder"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 8"
---

# Chapter 8. A Quantum Dot Moving Through Disorder

In Chapter 7, a single atomic step changed both the magnitude and phase of the intervalley coupling $\Delta_{\mathrm{int}}$. Now suppose the interface is flat on average. Ge atoms still occupy random lattice sites in the barrier. How similar are the couplings at two neighboring dot positions? If the dot moves in a straight line, what path does its coupling trace in the complex plane? What happens to the valley quantization axis?

## 8.1 The same composition can hide different atomic arrangements {#sec-alloy-disorder}

Grow a SiGe barrier with 30% Ge on average. Across the whole specimen the fraction is close to 30%. Within the few tens of nanometers covered by one dot, there might be a few dozen Ge atoms more or less than the average. Even in the next region of the same atomic layer, the arrangement will differ. This variation in which lattice sites are occupied by Si and Ge is **alloy disorder**.

Repeating the same shuttle through the same device brings the dot over the same atoms. Losert et al. (2024) write the coupling at $\mathbf R = (X, Y)$ as the sum of a deterministic component $\Delta_0$ from the mean composition and a disorder correction $\delta\Delta$ from the actual atomic arrangement. [1]

$$
\Delta_{\mathrm{int}}(\mathbf R) = \Delta_0(\mathbf R) + \delta\Delta(\mathbf R).
$$

If we knew all atomic positions, $\delta\Delta(\mathbf R)$ would be a definite function. We use statistics because those positions are not known. Averaging over an ensemble of possible arrangements gives $\langle \delta\Delta \rangle = 0$. At an individual point the correction $\delta\Delta(\mathbf R)$ can still be large. When a smooth interface makes $|\Delta_0|$ small, $\delta\Delta$ can control the entire coupling. This is the **disorder-dominated regime**. [1]

**Example 8.1. Adding $\Delta_0$ and $\delta\Delta$.** Suppose the mean coupling is $\Delta_0 = 10\,\mu\mathrm{eV}$ and the disorder contribution has magnitude $|\delta\Delta| = 6\,\mu\mathrm{eV}$. Its direction in the complex plane matters.

- **Reinforcing ($\delta\Delta = +6\,\mu\mathrm{eV}$):** $\Delta_{\mathrm{int}} = 16\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 32\,\mu\mathrm{eV}$.
- **Perpendicular ($\delta\Delta = +6i\,\mu\mathrm{eV}$):** $\Delta_{\mathrm{int}} = (10 + 6i)\,\mu\mathrm{eV} \implies |\Delta_{\mathrm{int}}| = \sqrt{136} \simeq 11.66\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} \simeq 23.3\,\mu\mathrm{eV}$.
- **Opposing ($\delta\Delta = -6\,\mu\mathrm{eV}$):** $\Delta_{\mathrm{int}} = 4\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 8\,\mu\mathrm{eV}$.
- Exact cancellation requires equal magnitudes and opposite directions. Here, $\delta\Delta=-10\,\mu\mathrm{eV}$ gives $E_{\mathrm{VS}}=0$. A real trajectory may only pass close to zero and meet a small positive splitting.

### How can one electron's wave function span hundreds of thousands of lattice sites?

The electron is treated as a point particle. Its position distribution can still be broad. Compare the confinement in a hydrogen atom with the much gentler potential of a semiconductor quantum dot.

- **What spreads out?** Repeat a position measurement over many preparations. You sample a distribution approximated by the envelope density $|F(\mathbf r)|^2$. The Bloch factor from Section 7.2 adds structure at the atomic scale.
- **Hydrogen.** The Bohr radius $0.053\,\mathrm{nm}$ sets the scale on which the ground-state wave function decays. It is not a sharp boundary.
- **A Si/SiGe quantum dot.** Squeezing an electron into a smaller region raises its kinetic energy. Spreading it in a parabolic well raises its potential energy. The balance sets the length $\ell_0=\sqrt{\hbar/(m_t^*\omega)}$. For an orbital spacing $\hbar\omega$ of $1\text{--}3\,\mathrm{meV}$, $\ell_0$ is about $12\text{--}20\,\mathrm{nm}$.

**Example 8.2. How many lattice sites fit under the envelope?** Take a silicon dot with lateral orbital confinement energy $\hbar\omega = 2.0\,\mathrm{meV}$ ($m_t^* = 0.19\,m_0$).

1. The lateral harmonic-oscillator length is
$$
\ell_0 = \sqrt{\frac{\hbar}{m_t^* \omega}} = \sqrt{\frac{\hbar^2}{m_t^* (\hbar\omega)}} \simeq 14.16\,\mathrm{nm}.
$$
We can use $2\ell_0\simeq28.3\,\mathrm{nm}$ as a representative width in each lateral direction. The Gaussian envelope extends beyond it.
2. Estimate the volume as a box of width $30\,\mathrm{nm}$, length $30\,\mathrm{nm}$, and well thickness $8\,\mathrm{nm}$, giving $7200\,\mathrm{nm}^3$. The lattice-site density in silicon is about $50\,\mathrm{nm}^{-3}$ [3], so the box contains roughly
$$
30 \times 30 \times 8 \times 50 \simeq 3.6 \times 10^5\text{ sites}.
$$
This is a scale estimate. In the coupling integral, each site has its own envelope weight and height-dependent complex phase.

## 8.2 Neighboring dot positions share the same atoms {#sec-spatial-correlation}

We can assign Si or Ge randomly to individual lattice sites in a model. Can we also assign independent couplings to points on a fine grid of dot-center positions? Think about the difference between a lattice site and a dot center.

Shift the center by $1\,\mathrm{nm}$. Two envelopes tens of nanometers wide still overlap strongly. The same atoms enter both coupling integrals with nearly the same weights. That is why nearby dots tend to have similar couplings. The shading in Figure 8.1(a) shows the shared weight.

![**Figure 8.1.** (a) Lateral probability densities for a dot at neighboring positions A and B. Atoms in the shaded overlap region contribute to both integrals. (b) Gaussian correlation versus distance $\delta x / a_x$. It falls to about 0.61 at $\delta x = a_x$, 0.14 at $2a_x$, and 0.01 at $3a_x$.](figures/spatial-correlation.png){#fig-spatial-correlation}

This tendency for nearby values to resemble one another is **spatial correlation**. We quantify it with a **covariance**. Let $\Delta_R(\mathbf R)$ and $\Delta_I(\mathbf R)$ be the real and imaginary parts of the coupling.

**Why look at the two components separately?** Substitute Euler's formula $e^{-2ik_0 z} = \cos(2k_0 z) - i\sin(2k_0 z)$ into the coupling integral of Section 7.4.

$$
\Delta_R(\mathbf R) \simeq \int d^3r\; \cos(2k_0 z)\,U_{\mathrm{qw}}(\mathbf r)\,|F_{\mathbf R}(\mathbf r)|^2,
\qquad
\Delta_I(\mathbf R) \simeq -\int d^3r\; \sin(2k_0 z)\,U_{\mathrm{qw}}(\mathbf r)\,|F_{\mathbf R}(\mathbf r)|^2.
$$

The same potential is weighted by a cosine for the real part and by a negative sine for the imaginary part. Both integrals contain the same envelope, so both components can be correlated across nearby positions. Independence between the two components and equal variances are separate assumptions of the Losert model. For example, the real-part covariance measures how much an above-average value at A tends to accompany an above-average value at B.

### Spatial covariance in the Losert disorder model

For the disorder-dominated regime, Losert et al. (2024) model $\Delta_R$ and $\Delta_I$ as independent zero-mean Gaussian random fields with variance $\sigma_\Delta^2/2$. Their covariance at displacement $\delta\mathbf R = (\delta x, \delta y)$ is [1, Eq. (6)]

$$
\operatorname{Cov}\bigl(\Delta_R(\mathbf R), \Delta_R(\mathbf R + \delta\mathbf R)\bigr)
= \operatorname{Cov}\bigl(\Delta_I(\mathbf R), \Delta_I(\mathbf R + \delta\mathbf R)\bigr)
= \frac{\sigma_\Delta^2}{2}
\exp\!\left[-\frac{\delta x^2}{2a_x^2} - \frac{\delta y^2}{2a_y^2}\right].
$$

The parameters $a_x, a_y$ are the correlation scales in the two directions. Let's move along $x$ only ($\delta y=0$).

- **Small displacement ($\delta x \ll a_x$).** The exponential is near $1$ and the covariance is near its maximum $\sigma_\Delta^2/2$. The couplings are similar.
- **Displacement much larger than the dot ($\delta x \gg a_x$).** The overlap shrinks and the covariance approaches $0$. In the Gaussian model the values become nearly independent.
- **Where to use this model.** The Gaussian covariance describes the disorder-dominated model with Gaussian envelopes. A different gate shape or a dominant interface step calls for a separate check. [1]

![**Figure 8.2.** Simulated valley splitting $E_{\mathrm{VS}}(X)$ over $200\,\mathrm{nm}$, sampled every $1\,\mathrm{nm}$ ($\sigma_\Delta = 35\,\mu\mathrm{eV}$). (a) Independent draws produce unphysical spikes on the $1\,\mathrm{nm}$ grid. (b) With spatial correlation scale $a_x = 15\,\mathrm{nm}$, the profile develops broad peaks and dips. Small-gap pockets ($9.5\,\mu\mathrm{eV}$) occur where $\Delta_R \approx 0$ and $\Delta_I \approx 0$ together make $E_{\mathrm{VS}}$ small.](figures/white-noise-vs-correlated.png){#fig-white-noise-vs-correlated}

**Example 8.3. Correlation versus displacement.** For a lateral correlation length $a_x = a_y = 15\,\mathrm{nm}$ and variance parameter $\sigma_\Delta = 40\,\mu\mathrm{eV}$, move the dot along $x$. Find the covariance and correlation coefficient $\rho(\delta x) = \exp(-\delta x^2 / 2a_x^2)$.

- At one position ($\delta x = 0$), the real-part variance is $\sigma_\Delta^2/2 = 40^2 / 2 = 800\,(\mu\mathrm{eV})^2$.
- For the different displacements:

| Displacement $\delta x$ | $\delta x / a_x$ | Correlation $\rho(\delta x)$ | Covariance ($(\mu\mathrm{eV})^2$) | Interpretation |
|---:|---:|---:|---:|----------|
| $1\,\mathrm{nm}$ | $0.07$ | $0.998$ ($99.8\%$) | $798$ | Very similar couplings |
| $5\,\mathrm{nm}$ | $0.33$ | $0.946$ ($94.6\%$) | $757$ | Over 90% correlation |
| $15\,\mathrm{nm}$ | $1.00$ | $0.607$ ($60.7\%$) | $485$ | One correlation scale |
| $30\,\mathrm{nm}$ | $2.00$ | $0.135$ ($13.5\%$) | $108$ | Weak correlation |
| $45\,\mathrm{nm}$ | $3.00$ | $0.011$ ($1.1\%$) | $8.9$ | Little residual correlation |

## 8.3 A real-space path and its complex-plane image {#sec-complex-trajectory}

When a paper says a shuttle path bends around the origin, it may mean the path of the **coupling $\Delta_{\mathrm{int}}(X)$ in the complex plane**. The physical motion can be perfectly straight.

- **Real space.** The electron travels down the $X$ axis along the conveyor gates, for example $X = 0 \to 10 \to 15 \to 20\,\mathrm{nm}$.
- **Complex plane.** The axes are $\Delta_R$ and $\Delta_I$, both in $\mu\mathrm{eV}$. At each real-space position $X$, plot the corresponding coupling $(\Delta_R(X), \Delta_I(X))$. Joining the points in travel order traces a curve.

$$
E_{\mathrm{VS}}(X) = 2\sqrt{\Delta_R(X)^2 + \Delta_I(X)^2},
\qquad
\phi_v(X) = \arg\bigl(\Delta_R(X) + i\Delta_I(X)\bigr).
$$

- **What's at the origin $(0, 0)$?** The real-space reference $X = 0$ is arbitrary. The complex-plane origin is reached wherever $\Delta_R(X) = 0$ and $\Delta_I(X) = 0$ both hold, giving $E_{\mathrm{VS}}(X) = 0$.
- **Radius:** $|\Delta_{\mathrm{int}}(X)| = E_{\mathrm{VS}}(X)/2$. Move closer to the origin and $E_{\mathrm{VS}}$ becomes smaller. Farther out, $E_{\mathrm{VS}}$ is larger.
- **Angle:** $\phi_v(X)$. If the trajectory passes close to the origin, this angle can swing quickly. A path coming in and going back out along the same radial line keeps the same angle. Figures 8.3 and 8.4 illustrate these possibilities.

![**Figure 8.3.** A straight shuttle and the corresponding complex coupling. (a) The electron moves along $X = 0 \to 10 \to 15 \to 20\,\mathrm{nm}$. (b) Plot $(\Delta_R, \Delta_I)$ along that path. At $X=0\,\mathrm{nm}$ the value $(50,0)\,\mu\mathrm{eV}$ lies off scale to the right. In the interval $10\text{--}20\,\mathrm{nm}$ the path skirts $(0,0)$ at height $5\,\mu\mathrm{eV}$. The angle $\phi_v$ goes through $45^\circ \to 90^\circ \to 135^\circ$, changing by $90^\circ$ in just $10\,\mathrm{nm}$.](figures/realspace-to-complex-map.png){#fig-realspace-to-complex-map}

**Example 8.4. Following the numerical path in Figure 8.3.** For the straight shuttle $X = 0 \to 10 \to 15 \to 20\,\mathrm{nm}$, here are the coupling, splitting, and phase. Use linear interpolation over $10\text{--}20\,\mathrm{nm}$.

| Position $X$ (nm) | Coupling $\Delta_{\mathrm{int}}$ ($\mu\mathrm{eV}$) | Radius $\lvert\Delta_{\mathrm{int}}\rvert$ ($\mu\mathrm{eV}$) | Splitting $E_{\mathrm{VS}}$ ($\mu\mathrm{eV}$) | Phase $\phi_v$ |
|---:|---:|---:|---:|---:|
| $0$ | $50 + 0i$ | $50.00$ | $100.0$ | $0^\circ$ |
| $10$ | $+5 + 5i$ | $7.07$ | $14.14$ | $45^\circ$ |
| $15$ | $0 + 5i$ | $5.00$ | $10.00$ | $90^\circ$ |
| $20$ | $-5 + 5i$ | $7.07$ | $14.14$ | $135^\circ$ |

The dot travels just $10\,\mathrm{nm}$ from $X = 10\,\mathrm{nm}$ to $20\,\mathrm{nm}$. In the complex plane the coupling moves from $(5, 5)$ to $(-5, 5)$ just above the origin, and $\phi_v$ turns by $90^\circ$. What if the coupling approached the origin and retraced its steps along a radial line? Figure 8.4 compares the two.

![**Figure 8.4.** Two model paths give exactly the same $E_{\mathrm{VS}}(X)$ throughout. (a) Brown (varying phase) traces $A(4+i) \to M(i) \to B(-4+i)\,\mu\mathrm{eV}$ just above the origin. Teal (fixed phase) takes the corresponding radius along the positive real axis, $4.12 \to 1 \to 4.12\,\mu\mathrm{eV}$ out and back. (b) The $E_{\mathrm{VS}}(X)$ profiles coincide. (c) The brown phase $\phi_v$ traces $14^\circ \to 90^\circ \to 166^\circ$, a change of $152^\circ$. The teal phase stays at $0^\circ$.](figures/gap-phase.png){#fig-gap-phase}

A small $E_{\mathrm{VS}}$ alone tells us little about valley excitation. On the teal path the radius reaches $1\,\mu\mathrm{eV}$ ($E_{\mathrm{VS}} = 2\,\mu\mathrm{eV}$), but $\phi_v$ is constant. The brown path has the same $E_{\mathrm{VS}}$ and a phase swing of $152^\circ$. Chapter 9 quantifies the difference. On the teal path the Hamiltonian is always a positive multiple of one Pauli matrix. An isolated system that starts in its ground state then acquires only a phase.

### How common are small-$E_{\mathrm{VS}}$ pockets?

In the disorder-dominated model of Section 8.2 ($\Delta_0 \approx 0$), $\Delta_R$ and $\Delta_I$ are independent zero-mean Gaussians of variance $\sigma_\Delta^2/2$. The length of this two-component Gaussian vector follows a **Rayleigh distribution**. At a single position we can find the mean $E_{\mathrm{VS}} = 2\sqrt{\Delta_R^2 + \Delta_I^2}$ and the probability that it is below $E_c$ in closed form. [1]

$$
\bar{E}_{\mathrm{VS}} = \sqrt{\pi}\,\sigma_\Delta \simeq 1.77\,\sigma_\Delta,
\qquad
P(E_{\mathrm{VS}} < E_c) = 1 - \exp\!\left(-\frac{E_c^2}{4\sigma_\Delta^2}\right).
$$

For $\sigma_\Delta=30\,\mu\mathrm{eV}$, the mean splitting is $53.2\,\mu\mathrm{eV}$. At one point the probability of falling below $10\,\mu\mathrm{eV}$ is $2.74\%$, and below $20\,\mu\mathrm{eV}$ it is $10.5\%$. The mean can hide small gaps.

The chance of ever encountering a small gap on a long route also depends on spatial correlation. Twenty independent samples would give a probability $1-(1-0.0274)^{20}\simeq42.6\%$ of encountering a gap below $10\,\mu\mathrm{eV}$ at least once. A real trajectory has correlated samples, so its length and correlation structure matter. If the mean $\Delta_0$ is appreciable and the Gaussian-component assumptions still hold, the magnitude follows a **Rice distribution**. [4]

## 8.4 What models and measurements can tell us {#sec-disorder-experiments}

**Case 1. Linking the complex trajectory to valley excitation (Losert et al., *PRX Quantum*, 2024, Fig. 2).**
Losert et al. simulated maps of $\operatorname{Re}\Delta$, $\operatorname{Im}\Delta$, and $E_{\mathrm{VS}}$ using alloy disorder. Their Fig. 2(a)–(f) pairs straight shuttle routes with their complex trajectories and valley excitation probabilities. A straight physical path can give a winding complex curve. The simulations found more excitation on segments that passed close to zero and changed $\phi_v$ rapidly. [1]

**Case 2. A smooth $E_{\mathrm{VS}}$ landscape in a real conveyor (Volmer et al., *Nature Communications*, 2026).**
Volmer et al. mapped $E_{\mathrm{VS}}$ across $40\,\mathrm{nm}\times 400\,\mathrm{nm}$. High and low splittings persisted along sections of the route, with a reported range of about $1.5\text{--}200\,\mu\mathrm{eV}$. A low splitting means a small $|\Delta_{\mathrm{int}}|$. Determining how the two components vary or testing their separate covariances requires further information. [2]

In their 2024 experiment, Volmer et al. found that the spatial correlation length of the valley splitting was comparable to the dot size. [5] In their 2026 discussion, Volmer et al. mention using a $g$-factor map to infer the complex coupling and point to a separate preprint, arXiv:2603.01844, their reference 59. The splitting correlation can be computed from the measured splittings. Extracting phase requires combining additional observations with a model. [2]

## 8.5 Spin and valley quantization axes on the Bloch sphere {#sec-bloch-axis}

To set up the dynamics in Chapter 9, write the valley Hamiltonian $H_v = \Delta_R \tau_x - \Delta_I \tau_y$ from Section 7.3 beside the spin Zeeman Hamiltonian.

$$
H_s = \frac{g\mu_B}{2}\,\mathbf B \cdot \boldsymbol\sigma,
\qquad
H_v(X) = \mathbf h_v(X) \cdot \boldsymbol\tau,
\qquad
\mathbf h_v(X) = \bigl(\Delta_R(X),\; -\Delta_I(X),\; 0\bigr).
$$

Both are two-level Hamiltonians. In each, three coefficients of Pauli matrices form a vector.

![**Figure 8.5.** Spin and valley Bloch spheres. (a) Electron spin in a field $\mathbf B$ along $+x$ ($g>0$, $xz$ section). The excited state $|e\rangle$ points with $\mathbf B$ along $+x$, and the ground state $|g\rangle$ points along $-x$. (b) Valley equator ($xy$ plane) for $\Delta = 5i\,\mu\mathrm{eV}$ ($\phi_v = 90^\circ$). The vector $\mathbf h_v = (0, -5, 0)$ points along $-y$, so $|g\rangle$ points along $+y$. (c) Along Example 8.4 ($X = 10 \to 15 \to 20\,\mathrm{nm}$), $\phi_v$ goes through $45^\circ \to 90^\circ \to 135^\circ$. The ground-state vector $|g(X)\rangle$ sweeps through $135^\circ \to 90^\circ \to 45^\circ$, turning by $90^\circ$.](figures/spin-valley-axes.png){#fig-spin-valley-axes}

- **Is $\mathbf h_v$ a magnetic field?** The vector $\mathbf h_v$ collects the Pauli coefficients of the complex coupling $\Delta_{\mathrm{int}}$ produced by the electric potential $U_{\mathrm{qw}}$. This effective field is measured in energy units ($\mu\mathrm{eV}$).
- **Quantization axis.** The field $\mathbf B$ sets the spin axis. On the valley sphere, whose north and south poles are $|+z\rangle$ and $|-z\rangle$, respectively, the direction of $\mathbf h_v(X)$ sets the instantaneous eigenbasis $\{|e(X)\rangle, |g(X)\rangle\}$ at position $X$.
- **Azimuth and its sign.** The $z$ component of $\mathbf h_v$ is zero, so $\mathbf h_v(X)$ lies in the equatorial $xy$ plane. The $y$ component is $-\Delta_I$. When $\Delta_{\mathrm{int}}$ has angle $+\phi_v$ in the complex plane, the azimuth of $\mathbf h_v$ is $-\phi_v$.
- **Why does the ground state $|g\rangle$ point against the field in both pictures?** For $g>0$, the electron's magnetic moment $\boldsymbol\mu=-g\mu_B\boldsymbol\sigma/2$ points opposite to its spin. The Zeeman Hamiltonian is $H_s = -\boldsymbol\mu \cdot \mathbf B = \frac{g\mu_B}{2}\mathbf B\cdot\boldsymbol\sigma$, so the ground-state Bloch vector points opposite to $\mathbf B$. In the valley convention $H_v = \mathbf h_v \cdot \boldsymbol\tau$, the eigenvalue is $+|\mathbf h_v| = +|\Delta_{\mathrm{int}}|$ for a Bloch vector parallel to $\mathbf h_v$ (the excited state $|e\rangle$), and $-|\mathbf h_v| = -|\Delta_{\mathrm{int}}|$ for the antiparallel vector (the ground state $|g\rangle$).
- **What rotates in the valley picture?** An equatorial rotation changes the relative phase of the components $|+z\rangle$ and $|-z\rangle$ in a superposition. In Section 7.5 the ground-state relative phase is $\pi-\phi_v(X)$.

As the dot moves through the alloy, position $X$ changes the length $|\Delta_{\mathrm{int}}|$ and direction $-\phi_v$ of $\mathbf h_v(X)$. A close pass like the brown path in Figure 8.4 can swing the instantaneous ground-state direction $|g(X)\rangle$ quickly. Can an electron in $|\psi(t)\rangle$ follow that moving ground state $|g(X(t))\rangle$, or will it wind up in $|e(X(t))\rangle$? Chapter 9 answers with the time-dependent Schrödinger equation.

## Concept Checks

1. Why is drawing $\Delta_{\mathrm{int}}(X)$ independently on a grid with spacing $1\,\mathrm{nm}$ inappropriate?
2. The dot moves straight and its $(\Delta_R, \Delta_I)$ trajectory passes near the origin. What can happen to $E_{\mathrm{VS}}$ and $\phi_v$?
3. What pattern do nearby values show in the measured $E_{\mathrm{VS}}$ map of Volmer et al. (2026)? Does it determine the component covariances?
4. Is $\mathbf h_v$ a magnetic field? Why does $|g\rangle$ point against the field ($\mathbf B$ or $\mathbf h_v$) for spin and valley?

**Answer 1.** The finite-size electron envelope spans tens of nanometers. Nearby positions share much of the same alloy disorder. Both $\Delta_R$ and $\Delta_I$ therefore have spatial covariance and vary smoothly on the envelope scale.

**Answer 2.** By $E_{\mathrm{VS}}=2|\Delta|$ the splitting shrinks near the origin. The phase $\phi_v$ can change rapidly on a close pass. It stays fixed for radial motion. Compare the two paths in Figure 8.4.

**Answer 3.** Nearby measured splittings form stretches of similar values. This is consistent with spatial correlation. Since $E_{\mathrm{VS}}/2$ measures the radius, the component covariances require phase information or additional modeling.

**Answer 4.** The vector $\mathbf h_v$ has energy units and represents the electric-potential coupling. For spin ($g>0$), the negative charge ($-e$) gives the $+$ sign of $H_s = -\boldsymbol\mu\cdot\mathbf B = +\frac{g\mu_B}{2}\mathbf B\cdot\boldsymbol\sigma$. For valleys the direction follows from the sign convention in $H_v = +\mathbf h_v \cdot \boldsymbol\tau$.

## Problems

**Problem 1. Confinement and the number of lattice sites.** Find the oscillator length $\ell_0 = \sqrt{\hbar / (m_t^*\omega)}$ ($m_t^* = 0.19\,m_0$) for orbital energies (a) $\hbar\omega = 1.0\,\mathrm{meV}$ and (b) $\hbar\omega = 4.0\,\mathrm{meV}$. Estimate the number of sites in a box with a $2\ell_0 \times 2\ell_0$ square base and a height of $8\,\mathrm{nm}$ with density $50\,\mathrm{nm}^{-3}$.

**Problem 2. Adding the mean and disorder couplings.** The mean is $\Delta_0 = 20\,\mu\mathrm{eV}$ and the correction $\delta\Delta$ has magnitude $15\,\mu\mathrm{eV}$. For phases of $\delta\Delta$ equal to (a) $0^\circ$, (b) $90^\circ$, and (c) $180^\circ$, find the splitting $E_{\mathrm{VS}}$ and the total phase $\phi_v$.

**Problem 3. Covariance in two dimensions.** Use the Gaussian model in Section 8.2 with $a_x = a_y = 15\,\mathrm{nm}$.

(a) Move by $a_x$ along $x$ and by $a_y$ along $y$ ($\delta x = a_x, \delta y = a_y$). What fraction of the onsite variance is the covariance?

(b) Move only along $x$. At what separation $\delta x$ (in nm) does the correlation coefficient fall to $10\%$ ($0.10$)?

**Problem 4. Small-gap probabilities.** In the disorder-dominated regime $\Delta_0 = 0$, take $\sigma_\Delta = 30\,\mu\mathrm{eV}$.

(a) Find the mean splitting $\bar{E}_{\mathrm{VS}}$ at a single position.

(b) At one position, find the probabilities of $E_{\mathrm{VS}} < 10\,\mu\mathrm{eV}$ and $E_{\mathrm{VS}} < 20\,\mu\mathrm{eV}$.

**Problem 5. A straight path near zero.** Let the dimensionless position be $u \in [0, 10]$ and the coupling be $\Delta_{\mathrm{int}}(u) = [(5-u)+2i]\,\mu\mathrm{eV}$.

(a) Where ($u_*$) is $E_{\mathrm{VS}}$ smallest? What is the minimum splitting?

(b) At $u = 0, 5, 10$, find $E_{\mathrm{VS}}$ and $\phi_v$. Find the total phase change $\Delta\phi_v = \phi_v(10) - \phi_v(0)$.

(c) At $u = 0, 5, 10$, give the equatorial azimuth of $\mathbf h_v$ ($-\phi_v$) and of $|g\rangle$.

**Problem 6. From coupling to Bloch vector and eigenstates.** Take $\Delta_{\mathrm{int}} = (-3 + 4i)\,\mu\mathrm{eV}$.

(a) Find $\mathbf h_v = (\Delta_R, -\Delta_I, 0)$, its magnitude $|\mathbf h_v|$, and $E_{\mathrm{VS}}$.

(b) Find the complex-plane angle $\phi_v$ and the azimuth of $\mathbf h_v$.

(c) Write $|g\rangle$ and $|e\rangle$ in the fixed bare-valley basis.

### Solutions

~~~{=latex}
\begingroup
\setlength{\parskip}{3pt plus 1pt}
\setlength{\abovedisplayskip}{5pt plus 1pt}
\setlength{\belowdisplayskip}{5pt plus 1pt}
~~~

~~~{=latex}
\begin{samepage}
~~~

**Solution 1.** Use $\ell_0 \propto 1/\sqrt{\hbar\omega}$ from $\hbar\omega = 2.0\,\mathrm{meV} \implies \ell_0 \simeq 14.16\,\mathrm{nm}$ in Example 8.2.

- **(a)** $\hbar\omega = 1.0\,\mathrm{meV}$: $\ell_0 \simeq 20.0\,\mathrm{nm}$, width $2\ell_0 \simeq 40.0\,\mathrm{nm}$, about $40 \times 40 \times 8 \times 50 = 6.4 \times 10^5$ sites.
- **(b)** $\hbar\omega = 4.0\,\mathrm{meV}$: $\ell_0 \simeq 10.0\,\mathrm{nm}$, width $2\ell_0 \simeq 20.0\,\mathrm{nm}$, about $20 \times 20 \times 8 \times 50 = 1.6 \times 10^5$ sites.

Quadrupling the orbital spacing halves the width. The lateral area and site count in the box drop by a factor of four.

~~~{=latex}
\end{samepage}
~~~

~~~{=latex}
\begin{samepage}
~~~

**Solution 2.**

- **(a)** $0^\circ$ ($\delta\Delta = +15\,\mu\mathrm{eV}$): $\Delta_{\mathrm{int}} = 35\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 70\,\mu\mathrm{eV}$, $\phi_v = 0^\circ$.
- **(b)** $90^\circ$ ($\delta\Delta = +15i\,\mu\mathrm{eV}$): $\Delta_{\mathrm{int}} = (20 + 15i)\,\mu\mathrm{eV} \implies |\Delta_{\mathrm{int}}| = \sqrt{400 + 225}\,\mu\mathrm{eV} = 25\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$, $\phi_v = \arctan(15/20) \simeq 36.9^\circ$.
- **(c)** $180^\circ$ ($\delta\Delta = -15\,\mu\mathrm{eV}$): $\Delta_{\mathrm{int}} = 5\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$, $\phi_v = 0^\circ$.

~~~{=latex}
\end{samepage}
~~~

**Solution 3.**
(a) The covariance is $\exp\!\left(-\frac{a_x^2}{2a_x^2} - \frac{a_y^2}{2a_y^2}\right) = \exp(-1/2 - 1/2) = e^{-1} \simeq 0.368$ times the variance (about $36.8\%$).

(b) Take the logarithm of $\exp(-\delta x^2/2a_x^2)=0.10$ to obtain $\delta x^2/(2a_x^2)=\ln 10$. Hence $\delta x=a_x\sqrt{2\ln 10}\simeq 32.2\,\mathrm{nm}$.

**Solution 4.**
(a) $\bar{E}_{\mathrm{VS}} = \sqrt{\pi}\,\sigma_\Delta \simeq 1.7725 \times 30 \simeq 53.2\,\mu\mathrm{eV}$.

(b) $P(E_{\mathrm{VS}} < 10) = 1 - \exp\!\left(-\frac{10^2}{4\times 30^2}\right) = 1 - e^{-1/36} \simeq 0.0274$ ($2.74\%$).
$P(E_{\mathrm{VS}} < 20) = 1 - \exp\!\left(-\frac{20^2}{4\times 30^2}\right) = 1 - e^{-1/9} \simeq 0.1052$ ($10.5\%$).

**Solution 5.**
(a) Since $|\Delta_{\mathrm{int}}(u)| = \sqrt{(5-u)^2 + 4}$, its minimum $2\,\mu\mathrm{eV}$ occurs at $u_* = 5$. The minimum splitting is $E_{\mathrm{VS,min}} = 4.0\,\mu\mathrm{eV}$.

(b) The values are

- $u = 0$: $\Delta = (5 + 2i)\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 2\sqrt{29}\,\mu\mathrm{eV} \simeq 10.77\,\mu\mathrm{eV}$, $\phi_v = \arctan(2/5) \simeq 21.8^\circ$.
- $u = 5$: $\Delta = 2i\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 4.00\,\mu\mathrm{eV}$, $\phi_v = 90.0^\circ$.
- $u = 10$: $\Delta = (-5 + 2i)\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 10.77\,\mu\mathrm{eV}$, $\phi_v = 180^\circ - 21.8^\circ = 158.2^\circ$.

The total change is $\Delta\phi_v = 158.2^\circ - 21.8^\circ = 136.4^\circ$.

(c) The azimuth ($-\phi_v$) of $\mathbf h_v$ traces $-21.8^\circ \to -90.0^\circ \to -158.2^\circ$. The ground-state vector $|g\rangle$ points opposite it ($-\phi_v + 180^\circ$), tracing $+158.2^\circ \to +90.0^\circ \to +21.8^\circ$ and turning clockwise by $136.4^\circ$.

~~~{=latex}
\begin{samepage}
~~~

**Solution 6.**
(a) From $\Delta_R = -3$ and $\Delta_I = +4$ we obtain $\mathbf h_v = (-3, -4, 0)\,\mu\mathrm{eV}$, with magnitude $|\mathbf h_v| = \sqrt{9 + 16} = 5\,\mu\mathrm{eV}$ and splitting $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$.

(b) The coupling $\Delta_{\mathrm{int}} = -3 + 4i$ lies in quadrant II, giving $\phi_v = 180^\circ - \arctan(4/3) \simeq 126.9^\circ$. The vector $\mathbf h_v = (-3, -4, 0)$ lies in quadrant III with azimuth $-\phi_v \simeq -126.9^\circ$ (equivalently $+233.1^\circ$).

(c) Use $e^{-i\phi_v} = \frac{\Delta_{\mathrm{int}}^*}{|\Delta_{\mathrm{int}}|} = \frac{-3 - 4i}{5}$:
$$
|g\rangle = \frac{1}{\sqrt{2}}\!\left(|+z\rangle + \frac{3+4i}{5}|-z\rangle\right),
\qquad
|e\rangle = \frac{1}{\sqrt{2}}\!\left(|+z\rangle - \frac{3+4i}{5}|-z\rangle\right).
$$

~~~{=latex}
\end{samepage}
~~~

~~~{=latex}
\endgroup
~~~

### References

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). Sec. III.B, Eq. (6), and Fig. 2. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Local valley splitting and spin coherence during shuttling. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. National Physical Laboratory, *NPL Report CMAM 11*, Sec. 3.3. [Silicon lattice constant and atoms per unit cell](https://eprintspublications.npl.co.uk/815/1/cmam11.pdf).
4. M. P. Losert et al., *Physical Review B* **108**, 125405 (2023). Alloy disorder and the Rice distribution of valley splitting. [DOI](https://doi.org/10.1103/PhysRevB.108.125405)
5. M. Volmer et al., *npj Quantum Information* **10**, 61 (2024). Spatial correlations of measured valley splitting. [DOI](https://doi.org/10.1038/s41534-024-00852-7)
