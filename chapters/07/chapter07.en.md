---
title: "Two Valleys and Interface Coupling"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 7"
---

# Chapter 7. Two Valleys and Interface Coupling

Trap an electron in a silicon quantum dot and measure the spacing between its two lowest valley levels. Now change the gate voltages to move the dot sideways by a few tens of nanometers and measure again. The spacing can change substantially. We still have one electron in the same silicon quantum well, so what changed? Before we answer, let's see how two distinct valley states can belong to an electron confined in one place.

You'll find the conventions for notation, basis order, and unit conversions in [Appendix B](../../appendices/B/appendixB.en.md).

## 7.1 From six bulk valleys to two in a quantum well {#sec-valley-selection}

In the double dot from Part I, Chapter 1, the two states describe **real-space position**. The electron is in either the left or the right dot. Valley states are different. The electron is confined in the same place, but its state draws on different regions of crystal momentum $\hbar\mathbf k$. The symbol $k_0$ below denotes a wave-vector magnitude.

The **wave vector** $\mathbf k$ labels an electron state in a crystal. Think of the plane wave $e^{ik_z z}$. For a given displacement along $z$, a larger $|k_z|$ gives a larger phase change, and the sign of $k_z$ determines the direction of that change. Plot the conduction-band energy of bulk silicon against the three components of $\mathbf k$ and you'll find six equivalent minima in the Brillouin zone, along $\pm k_x, \pm k_y, \pm k_z$. A **valley** is the set of states near one of these minima. The six dots on the left of Figure 7.1 mark the minima.

Now grow a thin layer of Si between layers of SiGe to form a (001) quantum well. The growth direction [001] defines our $z$ axis. Confinement in the thin silicon layer raises the electron's energy. In an infinite square well of width $L_z$, the ground-state confinement energy is inversely proportional to the effective mass $m_z^*$ along the growth direction.

$$
E_{\mathrm{conf}} \simeq \frac{\hbar^2 \pi^2}{2 m_z^* L_z^2}.
$$

![**Figure 7.1.** Left: conduction-band minima of bulk silicon in wave-vector space. Right: in a (001) Si/SiGe well, vertical confinement and strain first isolate the low-energy $\pm z$ pair. Intervalley coupling at the interface then splits the two eigenstates $|g\rangle, |e\rangle$ by $E_{\mathrm{VS}}$, on a scale of $\mu\mathrm{eV}$. The energy spacings are schematic.](figures/valley-selection.png){#fig-valley-selection}

A constant-energy surface near a silicon conduction-band minimum is an elongated ellipsoid. Along the valley axis the longitudinal effective mass $m_l^* \approx 0.92\,m_0$ is about five times the transverse effective mass $m_t^* \approx 0.19\,m_0$.

For confinement along $z$, the heavy vertical mass of the **$\pm z$ pair** keeps its confinement energy low. The four $\pm x, \pm y$ valleys have a lighter vertical mass and shift up by more. There is a second effect. Silicon has a smaller lattice constant than the SiGe substrate, so the grown Si layer is stretched in the plane. This **tensile strain** also lowers the $\pm z$ pair relative to the other four valleys.

Read the right side of Figure 7.1 from left to right. There are two distinct steps.

1. **Go from six valleys to two.** Vertical confinement and tensile strain leave the $\pm z$ pair lowest in energy. This tells us which valleys to keep in the low-energy model.
2. **Couple the remaining pair.** The abrupt interface potential mixes the $+z$ and $-z$ states. The resulting eigenstates are the ground state $|g\rangle$ and the excited state $|e\rangle$. Their energy difference is the **valley splitting** $E_{\mathrm{VS}}$. [1, 2]

**Example 7.1. Estimating the separation between valley groups.** Take a Si quantum well of thickness $L_z = 8\,\mathrm{nm}$ and treat it as an infinite square well. Compare the confinement energies for the $\pm z$ valleys ($m_z^* = m_l^* = 0.92\,m_0$) and the $\pm x, \pm y$ valleys ($m_z^* = m_t^* = 0.19\,m_0$).

- Insert $\hbar \simeq 1.0546\times 10^{-34}\,\mathrm{J\cdot s}$, $m_0 \simeq 9.1094\times 10^{-31}\,\mathrm{kg}$, and $1\,\mathrm{eV} \simeq 1.6022\times 10^{-19}\,\mathrm{J}$ to obtain
$$
E_{\mathrm{conf}}(\pm z) = \frac{\hbar^2 \pi^2}{2(0.92\,m_0)(8\times 10^{-9}\,\mathrm{m})^2} \simeq 6.39\,\mathrm{meV},
$$
$$
E_{\mathrm{conf}}(\pm x, \pm y) = \frac{\hbar^2 \pi^2}{2(0.19\,m_0)(8\times 10^{-9}\,\mathrm{m})^2} \simeq 30.92\,\mathrm{meV}.
$$
- Vertical confinement alone separates the two groups by about $24.5\,\mathrm{meV}$ in this example. Finite barriers and tensile strain also affect the spacing in a real quantum well.
- The splitting within the low pair is much smaller. The device in Section 7.7, for instance, had measured splittings in the range $1.5\text{--}200\,\mu\mathrm{eV}$. Using $100\,\mu\mathrm{eV}=0.100\,\mathrm{meV}$ as a comparison, the confinement-induced separation is about 245 times larger. A two-valley model is appropriate when the energies of interest are small enough that higher valleys and orbital states are inaccessible. [3]

## 7.2 State vectors and real-space wave functions {#sec-valley-wavefunctions}

Let $X$ denote the center of the dot and $\mathbf r = (x, y, z)$ the electron's position. The real-space wave function $\psi_\pm(\mathbf r; X)$ is the component of the ket $|\pm z; X\rangle$ at position $\mathbf r$.

$$
\psi_\pm(\mathbf r;X)=\langle\mathbf r\mid\pm z;X\rangle .
$$

Inside the ket, $\pm z$ labels the valley. The $X$ after the semicolon tells us where the dot is on the device. Fix $X$ and call the $+z$ state $|\psi_+\rangle$. Then we recover the familiar $\psi_+(\mathbf r) = \langle \mathbf r \mid \psi_+ \rangle$. Vary $\mathbf r$ to probe different points in one potential well. Vary $X$ to move the well itself.

In the effective-mass approach of Losert et al. (2024), each bare-valley wave function at $X$ is approximated by a product that contains both the envelope scale and the atomic scale. [1]

$$
\psi_\pm(\mathbf r;X)\simeq
F_X(\mathbf r)\,e^{\pm ik_0z}\,u_\pm(\mathbf r).
$$

| Wave-function factor | Characteristic length | What it describes |
|---|---|---|
| Envelope function $F_X(\mathbf r)$ | A few to a few tens of nm | The smooth confinement profile set by the gates and the quantum well. Its center $X$ moves with the dot. |
| Valley plane wave $e^{\pm ik_0z}$ | $2\pi/k_0 \approx 0.64\,\mathrm{nm}$ | Rapid oscillations from the valley-center wave vectors $\pm k_0 \hat z$ ($k_0 \approx 0.85 \times 2\pi/a_0$). The two phases wind in opposite directions as $z$ increases. |
| Periodic Bloch function $u_\pm(\mathbf r)$ | Lattice constant $a_0 \approx 0.543\,\mathrm{nm}$ | A microscopic factor that repeats from unit cell to unit cell, $u_\pm(\mathbf r + \mathbf R) = u_\pm(\mathbf r)$. Here $\mathbf R$ is a lattice translation vector. |

![**Figure 7.2.** Three length-scale factors in the effective-mass wave function $\psi_\pm(z; X) \simeq F_X(z) e^{\pm ik_0 z} u_\pm(z)$. (a) The smooth envelope $F_X(z)$ in a well of width $8\,\mathrm{nm}$. (b) The real part $\cos(k_0 z)$ of the plane-wave factor and an illustrative lattice-periodic function $u(z)$. (c) The real part of the product. Many atomic-scale oscillations fit under one smooth envelope.](figures/wavefunction-scales.png){#fig-wavefunction-scales}

In Figure 7.2, the envelope $F_X$ changes slowly across several unit cells. The plane wave $e^{\pm ik_0 z}$ and the periodic Bloch factor $u_\pm$ vary on the scale of the atomic spacing. A **unit cell** is the basic spatial unit used to describe the repeating crystal structure. The value of $u_\pm(\mathbf r)$ can vary inside a cell, but it is the same at corresponding points in neighboring cells.

### What does a fixed bare-valley basis mean?

Think of a spin in a magnetic field $\mathbf B(X)$ whose direction changes as we move the dot. We can keep the same $z$-axis spin basis $\{|\uparrow_z\rangle, |\downarrow_z\rangle\}$ at every position, write down a $2\times 2$ Hamiltonian, and diagonalize it when we need its eigenstates.

Let's do the same thing for the valleys.

- **Bare-valley basis $\{|+z\rangle, |-z\rangle\}$.** Each state is centered at one of the bulk conduction-band minima, $+k_0\hat z$ or $-k_0\hat z$, before intervalley mixing by the abrupt interface or alloy disorder. Confinement gives each state some spread in wave vector around its minimum.
- **What stays fixed.** As the dot moves along $X$, the interface environment changes and so does the Hamiltonian. At each $X$ we could diagonalize it and use the instantaneous eigenbasis $\{|e(X)\rangle, |g(X)\rangle\}$. Instead, we keep the internal valley labels and phase conventions $|+z\rangle, |-z\rangle$ throughout the motion.

Both valley states share an envelope $F_X(\mathbf r)$ that moves with the dot center $X$. With the internal basis $\{|+z\rangle, |-z\rangle\}$ held fixed and the common energy subtracted, the changing interface environment enters the $2\times 2$ Hamiltonian through one complex off-diagonal matrix element, $\Delta_{\mathrm{int}}(X)$.

## 7.3 The two-level Hamiltonian in a fixed basis {#sec-valley-hamiltonian}

Order the fixed bare-valley basis as $(|+z\rangle, |-z\rangle)$. To fill in the $2\times 2$ matrix, we need two pieces of information. The diagonal entries are the energy expectations in the pure $+z$ and $-z$ states. The off-diagonal entries tell us how the interface potential mixes the states.

**Why are the diagonal entries equal?** In the model that neglects spin and orbital magnetic effects, time reversal complex-conjugates the position-space wave function. It takes $e^{+ik_0z}$ to $e^{-ik_0z}$. Choose a real common envelope and Bloch phases such that $u_- = u_+^*$. Then $\psi_- = \psi_+^*$. Time reversal relates two states. Actual time evolution in a given valley is a separate question.

With a real electrostatic potential for the quantum well and interface, the time-reversed partners have equal energy expectations. The expectation in the conjugate state is the complex conjugate of the original expectation, and both are real. Call the common value $E_0(X)=\langle +z|H|+z\rangle=\langle -z|H|-z\rangle$.

The full valley Hamiltonian $H_v^{\mathrm{total}}(X)$ is therefore a common-energy term $E_0(X) I$ plus a coupling matrix $H_v^{\mathrm{bare}}(X)$.

$$
H_v^{\mathrm{total}}(X)
= \begin{pmatrix} E_0(X) & \Delta_{\mathrm{int}}(X) \\ \Delta_{\mathrm{int}}^*(X) & E_0(X) \end{pmatrix}
= E_0(X)\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}
+ \begin{pmatrix} 0 & \Delta_{\mathrm{int}}(X) \\ \Delta_{\mathrm{int}}^*(X) & 0 \end{pmatrix}.
$$

Subtract $E_0(X) I$. We call the remaining fixed-basis valley Hamiltonian $H_v^{\mathrm{bare}}(X)$, or simply $H_v(X)$.

$$
H_v^{\mathrm{bare}}(X) =
\begin{pmatrix}
0 & \Delta_{\mathrm{int}}(X)\\
\Delta_{\mathrm{int}}^*(X) & 0
\end{pmatrix}.
$$

**If bare valleys are unmixed, why does $H_v^{\mathrm{bare}}$ contain the coupling $\Delta_{\mathrm{int}}$?**
The superscript tells us which basis we are using. The matrix $H_v^{\mathrm{bare}}$ describes the physical Hamiltonian, including the interface, in the unmixed basis $\{|+z\rangle, |-z\rangle\}$. The mixing shows up directly in the off-diagonal element $\Delta_{\mathrm{int}}(X)$. In the upper-right entry $\Delta_{\mathrm{int}}(X)$, the subscript `int` stands for *intervalley*. Hermiticity ($H^\dagger = H$) fixes the lower-left entry to be its complex conjugate $\Delta_{\mathrm{int}}^*(X)$.

**Why can we subtract $E_0(X) I$?** A term proportional to the identity $I$ shifts both energies by the same amount and leaves $E_{\mathrm{VS}}$ unchanged. Along a prescribed trajectory, $E_0(X(t))I$ also multiplies the isolated two-level state by a single overall phase $\exp(-\frac{i}{\hbar}\int E_0\,dt)$. Both populations and the relative phase are unchanged.

Now expand the $2\times 2$ matrix using the valley Pauli matrices $\tau_x = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $\tau_y = \begin{pmatrix}0&-i\\i&0\end{pmatrix}$. If $\Delta_{\mathrm{int}} = a + ib$, we want $a + ib$ in the upper right and $a - ib$ in the lower left. The upper-right entry of $\tau_y$ is $-i$, so adding $-b\tau_y$ gives the required $+ib$ there.

$$
H_v^{\mathrm{bare}}(X)
= \operatorname{Re}\Delta_{\mathrm{int}}(X)\,\tau_x
- \operatorname{Im}\Delta_{\mathrm{int}}(X)\,\tau_y .
$$

> **Sign convention.** Some papers define the complex coupling $\Delta$ as the lower-left element ($\langle -z|H|+z\rangle$) or choose a different sign for $\tau_y$, and write $H_v = \operatorname{Re}\Delta\,\tau_x + \operatorname{Im}\Delta\,\tau_y$ or $\Delta_x \tau_x + \Delta_y \tau_y$. The SpinBus Hamiltonian of Künne et al. (2024) uses the latter form. Check both the basis and the coefficient definitions when comparing eigenenergies or transition probabilities. [6]

**Example 7.2. Checking $H_v^{\mathrm{total}}$ and its Pauli expansion with numbers.** At one position $X$, take the common energy to be $E_0 = 1200\,\mu\mathrm{eV}$ and the intervalley coupling to be $\Delta_{\mathrm{int}} = (30 + 40i)\,\mu\mathrm{eV}$.

1. Write the full Hamiltonian:
$$
H_v^{\mathrm{total}} = \begin{pmatrix} 1200 & 30+40i \\ 30-40i & 1200 \end{pmatrix}\,\mu\mathrm{eV}
= \left(1200\,I + \begin{pmatrix} 0 & 30+40i \\ 30-40i & 0 \end{pmatrix}\right)\,\mu\mathrm{eV}.
$$
2. For $H_v^{\mathrm{bare}}$, subtract the common energy. The Pauli coefficients follow from $\operatorname{Re}\Delta_{\mathrm{int}} = 30\,\mu\mathrm{eV}$ and $\operatorname{Im}\Delta_{\mathrm{int}} = 40\,\mu\mathrm{eV}$:
$$
\begin{aligned}
H_v^{\mathrm{bare}} &= (30\,\tau_x - 40\,\tau_y)\,\mu\mathrm{eV}\\
&= \left(\begin{pmatrix} 0 & 30 \\ 30 & 0 \end{pmatrix} - \begin{pmatrix} 0 & -40i \\ 40i & 0 \end{pmatrix}\right)\,\mu\mathrm{eV}\\
&= \begin{pmatrix} 0 & 30+40i \\ 30-40i & 0 \end{pmatrix}\,\mu\mathrm{eV}.
\end{aligned}
$$
The signs agree, and you can check directly that $(H_v^{\mathrm{bare}})^\dagger = H_v^{\mathrm{bare}}$, as required for a Hermitian matrix.

## 7.4 How the interface potential mixes the valleys {#sec-intervalley-integral}

Where does the off-diagonal matrix element $\Delta_{\mathrm{int}}(X) = \langle +z; X \mid U \mid -z; X \rangle$ come from? Put the microscopic interface and confinement potential $U_{\mathrm{micro}}(\mathbf r)$ between the two bare-valley wave functions and integrate their overlap.

$$
\Delta_{\mathrm{int}}(X)
= \int d^3r\; \psi_+^*(\mathbf r; X)\, U_{\mathrm{micro}}(\mathbf r)\, \psi_-(\mathbf r; X).
$$

Insert the wave functions $\psi_\pm(\mathbf r; X) \simeq F_X(\mathbf r)\,e^{\pm ik_0 z}\,u_\pm(\mathbf r)$ from Section 7.2. The conjugation in $\psi_+^*$ takes $e^{+ik_0 z}$ to $e^{-ik_0 z}$. Multiply this by the $e^{-ik_0 z}$ in $\psi_-$ and you get a rapidly varying phase factor $e^{-2ik_0 z}$ that depends on height $z$.

$$
\Delta_{\mathrm{int}}(X)
\simeq \int d^3r\; e^{-2ik_0 z}\,\bigl[u_+^*(\mathbf r) u_-(\mathbf r)\bigr]\, U_{\mathrm{micro}}(\mathbf r)\, |F_X(\mathbf r)|^2.
$$

**What happened to the periodic Bloch factor $u_\pm(\mathbf r)$?**
The product $u_+^*u_-$ has the periodicity of the lattice. Different microscopic models handle this atomic-scale information in different ways. In the simplified effective-mass model of Losert et al. (2024), the product is not included explicitly. The integral instead uses an effective quantum-well potential $U_{\mathrm{qw}}(\mathbf r)$ that accounts for the local Si/Ge composition. [1]

$$
\Delta_{\mathrm{int}}(X) \simeq \int d^3r\; e^{-2ik_0 z}\, U_{\mathrm{qw}}(\mathbf r)\, |F_X(\mathbf r)|^2.
$$

The three factors in the integral each have a job.

- $|F_X(\mathbf r)|^2$ gives the nonnegative probability weight for finding the electron at each lateral position and atomic layer when the dot is centered at $X$.
- $U_{\mathrm{qw}}(\mathbf r)$ describes the abrupt barrier at the Si/SiGe interface and the local Ge distribution. If the potential varied only over many atomic spacings, the rapid oscillations of $e^{-2ik_0 z}$ would nearly cancel in the integral. An abrupt interface or atomic-scale composition variations supply Fourier components at the wave-vector difference $2k_0$, giving rise to the coupling $\Delta_{\mathrm{int}}$.
- $e^{-2ik_0 z}$ comes from the large wave-vector difference $2k_0$ between the $+z$ and $-z$ valleys. Change the interface height $z$ by a single atomic layer and this phase already turns through a large angle.

### How one atomic step suppresses valley coupling

Put a single atomic-layer step of height $h_{\mathrm{step}}$ under the dot, as in Figure 7.3(a). In the Si diamond lattice, one atomic layer along [001] has height $h_{\mathrm{step}} = a_0/4 \approx 0.136\,\mathrm{nm}$, using the notation of Appendix B.3. The valley wave number is $k_0 \approx 0.85 \times (2\pi/a_0)$, so the contribution from the right terrace ($z = z_L + h_{\mathrm{step}}$) differs in phase from that of the left terrace ($z = z_L$) by

$$
\Delta\phi_{\mathrm{step}} = -2k_0h_{\mathrm{step}} \simeq -2\left(0.85\,\frac{2\pi}{a_0}\right)\left(\frac{a_0}{4}\right) = -0.85\pi \simeq -153^\circ .
$$

![**Figure 7.3.** (a) Cross section of a Si/SiGe monatomic step of height $h_{\mathrm{step}} = a_0/4$. The dashed line marks the step. (b) Lateral probability density for a Gaussian envelope of width $s$. The shaded area to the right is about $w = 25\%$ for the solid teal curve ($X/s = -0.67$) and $w = 50\%$ for the dashed brown curve ($X/s = 0$). (c) Valley splitting $E_{\mathrm{VS}}$ as the dot crosses the step. The dashed gray curve gives the ideal $180^\circ$ limit of complete cancellation. For the Si step ($153^\circ$, solid teal), the splitting drops by about 77% at the center, to $2.33\,\mu\mathrm{eV}$.](figures/two-terraces.png){#fig-two-terraces}

The angle $153^\circ$ is close to $180^\circ$. As the dot straddles the step, the complex contributions from the two terraces point almost in opposite directions and add destructively. The probability weight $|F_X|^2$ remains nonnegative throughout. What cancels is the complex matrix element $\Delta_{\mathrm{int}}$ that mixes the valleys. [1, 2, 5]

**Example 7.3. Crossing a step with a phase difference of $180^\circ$ or $153^\circ$.** Far to the left, take the coupling to be $\Delta_L = +5\,\mu\mathrm{eV}$ ($E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$). Assume that one interface dominates and the two terraces give couplings of equal magnitude. Let $w$ be the fraction of the lateral probability density on the right. Then the total coupling is the weighted sum $\Delta_{\mathrm{int}} = (1-w)\Delta_L + w\Delta_R$.

**(A) Ideal $180^\circ$ limit ($\Delta_R = -5\,\mu\mathrm{eV}$).**

| Dot position ($X/s$) | Left weight $1-w$ | Right weight $w$ | Left term | Right term | Sum $\Delta_{\mathrm{int}}$ | $E_{\mathrm{VS}}$ |
|----:|---:|---:|---:|---:|---:|---:|
| Far left | $100\%$ | $0\%$ | $+5.00\,\mu\mathrm{eV}$ | $0$ | $+5.00\,\mu\mathrm{eV}$ | $10.0\,\mu\mathrm{eV}$ |
| $-0.67$ | $75\%$ | $25\%$ | $+3.75\,\mu\mathrm{eV}$ | $-1.25\,\mu\mathrm{eV}$ | $+2.50\,\mu\mathrm{eV}$ | $5.0\,\mu\mathrm{eV}$ |
| $0$ (step center) | $50\%$ | $50\%$ | $+2.50\,\mu\mathrm{eV}$ | $-2.50\,\mu\mathrm{eV}$ | $0$ | $0\,\mu\mathrm{eV}$ |

**(B) A silicon monatomic step ($\Delta_R = 5\,e^{-i\cdot 153^\circ} \simeq (-4.455 - 2.270i)\,\mu\mathrm{eV}$).**

- At the center of the step ($w = 0.50$), add the two complex contributions:

    $$
    \Delta_{\mathrm{int}} = [0.5(5.000) + 0.5(-4.455 - 2.270i)]\,\mu\mathrm{eV} \simeq (0.272 - 1.135i)\,\mu\mathrm{eV}.
    $$

- The coupling magnitude is $|\Delta_{\mathrm{int}}| = \sqrt{0.272^2 + (-1.135)^2} \simeq 1.167\,\mu\mathrm{eV}$, so the valley splitting falls to $E_{\mathrm{VS}} = 2|\Delta_{\mathrm{int}}| \simeq 2.33\,\mu\mathrm{eV}$. This is about a 77% decrease from the flat-terrace value $10\,\mu\mathrm{eV}$.
- The phase $\phi_v$ rotates continuously from $0^\circ$ on the left, through $-76.5^\circ$ at the center, to $-153^\circ$ on the right. A single atomic step can substantially change both the splitting $E_{\mathrm{VS}}$ and the phase $\phi_v$.

## 7.5 Diagonalization and the factor of two {#sec-valley-splitting}

To find the eigenenergies $E$ of the fixed-basis matrix $H_v^{\mathrm{bare}}(X)$, solve $\det(H_v^{\mathrm{bare}} - EI) = 0$. The off-diagonal entries are complex conjugates, so their product is $|\Delta_{\mathrm{int}}|^2$.

$$
\det\begin{pmatrix} -E & \Delta_{\mathrm{int}} \\ \Delta_{\mathrm{int}}^* & -E \end{pmatrix}
= E^2 - |\Delta_{\mathrm{int}}|^2 = 0
\quad\Longrightarrow\quad
E_\pm = \pm |\Delta_{\mathrm{int}}|.
$$

Put the common energy $E_0(X)$ back in to obtain the two eigenenergies and their separation.

$$
E_e = E_0 + |\Delta_{\mathrm{int}}|,\qquad
E_g = E_0 - |\Delta_{\mathrm{int}}|,\qquad
\boxed{E_{\mathrm{VS}} = E_e - E_g = 2|\Delta_{\mathrm{int}}|.}
$$

**Which two levels are separated by $E_{\mathrm{VS}}$?**
The splitting $E_{\mathrm{VS}}$ is sometimes described as the energy difference between the bare $+z$ and $-z$ valleys. Look back at Section 7.3. The bare states $|+z\rangle, |-z\rangle$ have the same diagonal energy $E_0$. Their diagonal energy difference is zero. Add the coupling $\Delta_{\mathrm{int}}$ and diagonalize. The two mixed eigenstates $|e\rangle, |g\rangle$ now lie symmetrically about $E_0$, one shifted up by $+|\Delta_{\mathrm{int}}|$ and the other down by $-|\Delta_{\mathrm{int}}|$. Their separation is $(+|\Delta_{\mathrm{int}}|) - (-|\Delta_{\mathrm{int}}|) = 2|\Delta_{\mathrm{int}}|$.

### The same calculation for a spin

For a magnetic field along $x$, the Hamiltonian in the fixed $z$ basis $\{|\uparrow_z\rangle, |\downarrow_z\rangle\}$ has an off-diagonal coupling $\hbar\omega/2$. Diagonalize in the $x$ eigenbasis $\{|+_x\rangle, |-_x\rangle\}$ and that same scale $\pm\hbar\omega/2$ appears in the eigenenergies. The valley calculation uses the same matrix algebra.

$$
H_v^{\mathrm{bare}}(X) =
\begin{pmatrix}
0 & \Delta_{\mathrm{int}}(X)\\
\Delta_{\mathrm{int}}^*(X) & 0
\end{pmatrix}
\quad\xrightarrow{\text{diagonalize}}\quad
H_v^{\mathrm{diag}}(X) =
\begin{pmatrix}
+|\Delta_{\mathrm{int}}(X)| & 0\\
0 & -|\Delta_{\mathrm{int}}(X)|
\end{pmatrix}.
$$

These are two representations of a single Hamiltonian. In the fixed basis you can see the complex coupling $\Delta_{\mathrm{int}}$ off the diagonal. In the instantaneous basis only its magnitude $|\Delta_{\mathrm{int}}|$ appears in the diagonal energies. The phase has moved into the eigenvectors used to change basis.

Where the coupling is nonzero, write $\Delta_{\mathrm{int}}(X) = |\Delta_{\mathrm{int}}(X)|e^{i\phi_v(X)}$. The normalized instantaneous ground state $|g\rangle$ and excited state $|e\rangle$ have the following components in the fixed bare-valley basis.

$$
\begin{aligned}
|g(X)\rangle &= \frac{1}{\sqrt{2}}\left(|+z\rangle - e^{-i\phi_v(X)}|-z\rangle\right),\\
|e(X)\rangle &= \frac{1}{\sqrt{2}}\left(|+z\rangle + e^{-i\phi_v(X)}|-z\rangle\right).
\end{aligned}
$$

![**Figure 7.4.** Two ways to write the same Hamiltonian and ground state $|g\rangle$ at position $X$ ($\Delta_{\mathrm{int}} = (3 + 4i)\,\mu\mathrm{eV}$). Left: the coupling is off-diagonal in the bare-valley basis, and $|g\rangle$ carries the phase and minus sign in $-e^{-i\cdot 53.1^\circ}$. Right: the instantaneous eigenbasis displays the eigenenergies $\pm 5\,\mu\mathrm{eV}$ directly and represents $|g\rangle$ by the simple column $(0,1)^T$.](figures/two-bases-comparison.png){#fig-two-bases-comparison}

Both eigenstates have components $+z$ and $-z$ of magnitude $1/\sqrt{2}$. In a measurement in the bare-valley basis the two outcomes are equally likely. The states differ in how the two amplitudes add. Relative to the $+z$ coefficient, the $-z$ coefficient has phase $-\phi_v$ in the excited state and $\pi-\phi_v$ in the ground state. The minus sign in the ground state shifts its relative phase by $\pi$.

**Example 7.4. Diagonalizing $\Delta_{\mathrm{int}} = (3 + 4i)\,\mu\mathrm{eV}$ and checking the result.** At one position let $\Delta_{\mathrm{int}} = (3 + 4i)\,\mu\mathrm{eV}$.

1. **Magnitude and phase.** Since $|\Delta_{\mathrm{int}}| = \sqrt{3^2 + 4^2} = 5\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 2 \times 5 = 10\,\mu\mathrm{eV}$. The phase is $\phi_v = \arctan(4/3) \simeq 53.1^\circ$, with $e^{i\phi_v} = \frac{3+4i}{5}$ and $e^{-i\phi_v} = \frac{3-4i}{5}$.
2. **Eigenvectors.** Insert $e^{-i\phi_v} = \frac{3-4i}{5}$ into the expressions above.
$$
|g\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -\frac{3-4i}{5} \end{pmatrix},\qquad
|e\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ +\frac{3-4i}{5} \end{pmatrix}.
$$
3. **Check by multiplication.** Compute $H_v^{\mathrm{bare}}|g\rangle$.
$$
\frac{H_v^{\mathrm{bare}}|g\rangle}{\mu\mathrm{eV}}
= \frac{1}{\sqrt{2}} \begin{pmatrix} 0 & 3+4i \\ 3-4i & 0 \end{pmatrix}
  \begin{pmatrix} 1 \\ -\frac{3-4i}{5} \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} -\frac{(3+4i)(3-4i)}{5} \\ 3-4i \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} -5 \\ 3-4i \end{pmatrix}
= -5\,|g\rangle .
$$
This gives the eigenvalue $-5\,\mu\mathrm{eV}$. The same check gives $H_v^{\mathrm{bare}}|e\rangle = (5\,\mu\mathrm{eV})\,|e\rangle$ for the other state.

## 7.6 Does equal splitting mean the same ground state? {#sec-valley-phase}

Take the couplings at positions A and B to be $\Delta_{\mathrm{int}}(A) = 5\,\mu\mathrm{eV}$ and $\Delta_{\mathrm{int}}(B) = 5i\,\mu\mathrm{eV}$, and at C take $\Delta_{\mathrm{int}}(C) = (3 + 4i)\,\mu\mathrm{eV}$. In Figure 7.5, all three lie on a circle of radius $5\,\mu\mathrm{eV}$ in the complex plane. The splitting is $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$ at every position.

![**Figure 7.5.** Complex valley coupling at A ($5\,\mu\mathrm{eV}$), B ($5i\,\mu\mathrm{eV}$), and C ($(3+4i)\,\mu\mathrm{eV}$). The arrows lie on a circle of radius $5\,\mu\mathrm{eV}$ and give the same splitting $10\,\mu\mathrm{eV}$. Different angles $\phi_v$ ($0^\circ, 90^\circ, 53.1^\circ$) give different eigenvector phases in one fixed basis.](figures/complex-phase.png){#fig-complex-phase}

Are the ground states the same? Write down the three kets and see.

- At A ($\phi_v = 0^\circ$): $|g(A)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle - |-z\rangle\bigr)$.
- At B ($\phi_v = 90^\circ$, $e^{-i\pi/2} = -i$): $|g(B)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle + i|-z\rangle\bigr)$.
- At C ($\phi_v = 53.1^\circ$): $|g(C)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle - \tfrac{3-4i}{5}|-z\rangle\bigr)$.

**Equal splitting $E_{\mathrm{VS}}$ still allows different ground-state directions in one fixed basis.** A measurement of $E_{\mathrm{VS}} = 2|\Delta_{\mathrm{int}}|$ gives the radius in Figure 7.5. It cannot tell you the angle $\phi_v$ of the arrow. [1, 3]

### Why the absolute phase $\phi_v$ depends on your convention

Does the statement that $\phi_v$ is exactly $53.1^\circ$ at one point have an absolute physical meaning? Two simple changes of convention settle the question.

1. **Rephase the basis.** Choose the basis states with additional phases $\theta$, as in $|+z\rangle' = e^{i\theta/2}|+z\rangle$ and $|-z\rangle' = e^{-i\theta/2}|-z\rangle$. The bra $\langle +z|'$ picks up the conjugate factor $e^{-i\theta/2}$. The matrix element becomes
$$
\Delta_{\mathrm{int}}' = \langle +z|' H |-z\rangle' = e^{-i\theta}\Delta_{\mathrm{int}},
\qquad
\phi_v' = \phi_v - \theta .
$$
2. **Shift the vertical origin and the plane-wave phase convention.** Put the new origin at $z_0$ so that $z' = z - z_0$. Refer the plane waves to $e^{\pm ik_0 z'}$ and the basis states acquire factors $e^{\mp ik_0 z_0}$. This gives $\phi_v' = \phi_v + 2k_0 z_0$. If we only relabel the coordinate and retain the old basis states, the matrix element stays the same.

A single phase convention applied to the whole basis shifts $\phi_v$ by a constant. That constant cancels from $\delta\phi=\phi_v(B)-\phi_v(A)$, taken modulo $2\pi$. Where the coupling is nonzero and the phase is followed continuously, $\dot\phi_v$ is unchanged as well. The next example assumes a sudden change, so the phase difference between the endpoints fixes the projection probability. For a shuttle of finite duration we also need the intervening splitting, phase evolution, and speed. Chapter 9 describes the extra term that appears when the basis phase changes along the path.

At the complex-plane origin $(0, 0)$, both parts of the coupling vanish and $E_{\mathrm{VS}} = 0$. The angle $\phi_v$ is undefined and the two valley states are degenerate. The dot can meet this condition anywhere on the device. Its physical coordinate need not be the starting position $X=0$. The conditions are $\operatorname{Re}\Delta_{\mathrm{int}} = 0$ and $\operatorname{Im}\Delta_{\mathrm{int}} = 0$.

**Example 7.5. The ground-state overlap at A and B.** Prepare $|g(A)\rangle$ at A ($\Delta = 5\,\mu\mathrm{eV}$, $\phi_v = 0^\circ$) and find its overlap with the ground state at B ($\Delta = 5i\,\mu\mathrm{eV}$, $\phi_v = 90^\circ$). We compare internal valley states after factoring out the moving orbital envelope. The full position-space wave functions at A and B have a separate spatial overlap.

- Take the inner product:
$$
\langle g(B)\mid g(A)\rangle
= \frac{1}{2}\bigl(\langle +z| - i\langle -z|\bigr)\bigl(|+z\rangle - |-z\rangle\bigr)
= \frac{1 + i}{2}.
$$
- The probability of projecting the ground state at A onto the ground state at B is $|\langle g(B)|g(A)\rangle|^2 = \left|\frac{1+i}{2}\right|^2 = \frac{1}{2}$. The probability for the excited state $|e(B)\rangle$ at B is also $\frac{1}{2}$.
- Rephase the basis by $\theta = 30^\circ$ to get $\phi_v'(A) = -30^\circ$ and $\phi_v'(B) = +60^\circ$. The difference $\delta\phi' = 60^\circ - (-30^\circ) = 90^\circ$ stays fixed, and so does $|\langle g'(B)|g'(A)\rangle|^2 = \cos^2(90^\circ/2) = \frac{1}{2}$.

## 7.7 What do real devices show? {#sec-valley-experiments}

Here are three ways to connect the two-level picture with experiment.

**Case 1. Atomic steps and lateral confinement (Goswami et al., *Nature Physics*, 2007).**
In a Si/SiGe quantum point contact, the researchers varied lateral confinement and magnetic field and measured the valley splitting. A broad wave function can span several atomic steps. Contributions from regions at different heights can then cancel and reduce $E_{\mathrm{VS}}$. Tighter confinement changes the weighting of those regions and can increase $E_{\mathrm{VS}}$. This experiment reported splittings as large as $1.5\,\mathrm{meV}$. Figure 7.3 moves the center $X$. This experiment varies the width $s$. [2]

**Case 2. Conveyor spectroscopy with an entangled spin pair (Volmer et al., *npj Quantum Information*, 2024).**
The experiment prepared an entangled electron-spin pair, shuttled one electron to a target, held it there briefly, and returned it for readout. The team varied the Zeeman energy $E_Z$ by sweeping the applied field. The field at the spin–valley avoided crossing (Chapters 10 and 12) gave the local $E_{\mathrm{VS}}$. The resulting map covered $210\,\mathrm{nm}\times 18\,\mathrm{nm}$ and could be compared with statistics from magnetic spectroscopy. [4]

**Case 3. Large variations in $E_{\mathrm{VS}}$ across a $40\,\mathrm{nm}\times 400\,\mathrm{nm}$ region (Volmer et al., *Nature Communications*, 2026).**
The Si/SiGe conveyor device was mapped across $40\,\mathrm{nm}\times 400\,\mathrm{nm}$. Measured $E_{\mathrm{VS}}$ spanned about $1.5\text{--}200\,\mu\mathrm{eV}$, a factor of about 130. Figure 2 of the paper gives both the splittings extracted along individual paths and the two-dimensional map. As Section 7.6 explains, the $E_{\mathrm{VS}}$ map gives the magnitude $|\Delta_{\mathrm{int}}|=E_{\mathrm{VS}}/2$. Additional information is needed to infer the phase $\phi_v(X)$ at each point. [3]

> The two valleys $\pm z$ are defined in wave-vector space. When the dot moves in real space, its envelope $|F_X|^2$ weights a different part of the interface and alloy disorder. This changes the complex off-diagonal element $\Delta_{\mathrm{int}}(X)$ and can change $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$ from point to point.

Chapter 8 moves beyond a single step. Even with a flat mean interface, the random arrangement of Ge atoms produces spatially correlated changes in coupling magnitude and phase.

## Concept Checks

1. What selects the $\pm z$ pair out of the six bulk valleys? Which matrix element then produces the valley splitting $E_{\mathrm{VS}}$?
2. Why is the splitting $E_{\mathrm{VS}}$ equal to $2|\Delta_{\mathrm{int}}|$, given that the $|+z\rangle$ and $|-z\rangle$ bare-valley states have equal diagonal energies?
3. Explain why the coupling changes when the envelope passes over a monatomic step. Explain what happens in real space and what changes in wave-vector space.
4. Why can't even a very precise map of $E_{\mathrm{VS}}(X)$ uniquely determine $\phi_v(X)$?

**Answer 1.** Vertical confinement in a (001) Si/SiGe well, with longitudinal effective mass $m_l^* > m_t^*$ for the $\pm z$ pair, and in-plane tensile strain lower this pair relative to $\pm x, \pm y$. Within the surviving $\pm z$ pair, the abrupt interface and alloy composition give an off-diagonal element $\Delta_{\mathrm{int}}$. It mixes the two states to produce $|g\rangle$ and $|e\rangle$.

**Answer 2.** Time-reversal symmetry gives the two bare states $|+z\rangle, |-z\rangle$ the same diagonal energy $E_0$. Diagonalize with the coupling $\Delta_{\mathrm{int}}$ in place. The mixed eigenstates have energies $E_0 + |\Delta_{\mathrm{int}}|$ and $E_0 - |\Delta_{\mathrm{int}}|$, so their difference $E_{\mathrm{VS}}$ is $2|\Delta_{\mathrm{int}}|$.

**Answer 3.** In real space the dot center $X$ moves, changing how its envelope $|F_X|^2$ weights the terraces. The valleys lie at $\pm k_0 \hat z$ in wave-vector space, so the coupling integral contains the height-dependent phase $e^{-2ik_0 z}$. A height step $h$ produces a phase difference $-2k_0 h$. Changing the weights can change both the magnitude and phase of the sum $\Delta_{\mathrm{int}}(X)$.

**Answer 4.** The splitting $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$ gives only the modulus, the distance from the origin. Taking the modulus discards $e^{i\phi_v(X)}$. For the same $E_{\mathrm{VS}}$, any point on the circle of radius $E_{\mathrm{VS}}/2$ is consistent with the measurement.

## Problems

**Problem 1. Confinement and well thickness.** Use the infinite-well approximation of Example 7.1 ($m_l^* = 0.92\,m_0$, $m_t^* = 0.19\,m_0$). Find the valley-group separation $E_{\mathrm{conf}}(\pm x, \pm y) - E_{\mathrm{conf}}(\pm z)$ for thicknesses $L_z = 6\,\mathrm{nm}$ and $10\,\mathrm{nm}$. What happens to this valley-group separation as the well gets thinner?

**Problem 2. Diagonalization and conjugation.** At one position the intervalley coupling is $\Delta_{\mathrm{int}} = (6 - 8i)\,\mu\mathrm{eV}$.

(a) Write $H_v^{\mathrm{bare}}$ as a matrix and as a Pauli expansion. Find $E_{\mathrm{VS}}$ and the phase $\phi_v$.

(b) Write the ground state $|g\rangle$ in the fixed bare-valley basis and check $H_v^{\mathrm{bare}}|g\rangle = -|\Delta_{\mathrm{int}}||g\rangle$ by direct multiplication.

(c) Change only the sign of the imaginary part, giving $+8i\,\mu\mathrm{eV}$. What happens to the eigenenergies and eigenvectors?

**Problem 3. Crossing a real silicon monatomic step.** In Example 7.3(B), use $\Delta_L = 5\,\mu\mathrm{eV}$ and $\Delta_R = 5\,e^{-i\cdot 153^\circ}\,\mu\mathrm{eV}$. Find the coupling $\Delta_{\mathrm{int}}$, splitting $E_{\mathrm{VS}}$, and phase $\phi_v$ at $w = 0.25$ and $w = 0.75$.

~~~{=latex}
\begin{samepage}
~~~

**Problem 4. Shifting the vertical origin.** In silicon, $k_0 = 0.85 \times (2\pi/a_0)$ ($a_0 = 0.5431\,\mathrm{nm}$). Move the vertical origin by $z_0=0.05\,\mathrm{nm}$ to get $z'=z-z_0$, and reset the plane-wave phase convention to $e^{\pm ik_0 z'}$. By how many degrees does $\phi_v$ change at one position? What happens to $\phi_v(B) - \phi_v(A)$ between positions A ($\phi_v = 15^\circ$) and B ($\phi_v = 110^\circ$)?

~~~{=latex}
\end{samepage}
~~~

**Problem 5. Excitation in the sudden limit.** Prepare $|g(A)\rangle$ at A with phase $\phi_v(A)$. Change the coupling to its value at B with phase $\phi_v(B)$ before the internal valley state has time to evolve. Consider only the internal state, with no orbital excitation or transport loss.

(a) Show that the probability of finding the excited state $|e(B)\rangle$ at B is $P_e = \sin^2(\delta\phi/2)$ ($\delta\phi = \phi_v(B) - \phi_v(A)$).

(b) Find $P_e$ for $\delta\phi = 60^\circ, 90^\circ, 180^\circ$. Interpret the case $\delta\phi = 180^\circ$.

**Problem 6. A two-level model with unequal diagonal energies.** Suppose a perturbation makes the bare-valley diagonal energies unequal. After subtracting the common energy, take the Hamiltonian to be $H_v = d\,\tau_z + \operatorname{Re}\Delta\,\tau_x - \operatorname{Im}\Delta\,\tau_y$.

(a) Find both eigenenergies and their separation for $d = 3\,\mu\mathrm{eV}$ and $\Delta = (2 + 2\sqrt{3}i)\,\mu\mathrm{eV}$.

(b) Under what condition does the simple relation $E_{\mathrm{VS}} = 2|\Delta|$ of Section 7.5 hold?

### Solutions

**Solution 1.** Since $E_{\mathrm{conf}} \propto 1/L_z^2$, either substitute the new thickness directly or multiply the result $\Delta E_{\mathrm{conf}} = 24.54\,\mathrm{meV}$ at $L_z = 8\,\mathrm{nm}$ from Example 7.1 by $(8\,\mathrm{nm}/L_z)^2$.

- $L_z = 6\,\mathrm{nm}$: $E_z = 11.35\,\mathrm{meV}$ and $E_{xy} = 54.98\,\mathrm{meV}$, giving a separation of $\approx 43.6\,\mathrm{meV}$.
- $L_z = 10\,\mathrm{nm}$: $E_z = 4.09\,\mathrm{meV}$ and $E_{xy} = 19.79\,\mathrm{meV}$, giving a separation of $\approx 15.7\,\mathrm{meV}$.

Thinner wells (smaller $L_z$) give stronger confinement. The separation of the $\pm z$ pair and the four $\pm x, \pm y$ valleys grows as $1/L_z^2$.

**Solution 2.**
(a) $H_v^{\mathrm{bare}} = \begin{pmatrix} 0 & 6-8i \\ 6+8i & 0 \end{pmatrix}\,\mu\mathrm{eV} = (6\,\tau_x + 8\,\tau_y)\,\mu\mathrm{eV}$, since $-\operatorname{Im}\Delta = -(-8) = +8$. The magnitude is $|\Delta_{\mathrm{int}}| = \sqrt{6^2 + (-8)^2} = 10\,\mu\mathrm{eV}$, so $E_{\mathrm{VS}} = 20\,\mu\mathrm{eV}$. The phase is $\phi_v = \arctan(-8/6) \simeq -53.1^\circ$.

(b) From $e^{-i\phi_v} = \frac{6+8i}{10} = \frac{3+4i}{5}$ we get $|g\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -\frac{3+4i}{5}\end{pmatrix}$. Multiply the matrix by this vector:
$$
\frac{H_v^{\mathrm{bare}}|g\rangle}{\mu\mathrm{eV}}
= \frac{1}{\sqrt{2}}\begin{pmatrix} -(6-8i)\frac{3+4i}{5} \\ 6+8i \end{pmatrix}
= \frac{1}{\sqrt{2}}\begin{pmatrix} -10 \\ 6+8i \end{pmatrix}
= -10\,|g\rangle .
$$
(c) On changing to $\Delta_{\mathrm{int}} = (6 + 8i)\,\mu\mathrm{eV}$ the magnitude remains $10\,\mu\mathrm{eV}$. Both the eigenenergies $\pm 10\,\mu\mathrm{eV}$ and $E_{\mathrm{VS}} = 20\,\mu\mathrm{eV}$ are unchanged. The phase changes from $-53.1^\circ$ to $+53.1^\circ$, so the coefficient of $|-z\rangle$ goes from $-\frac{3+4i}{5\sqrt{2}}$ to $-\frac{3-4i}{5\sqrt{2}}$.

~~~{=latex}
\begin{samepage}
~~~

**Solution 3.** Substitute $\Delta_L = 5.000\,\mu\mathrm{eV}$ and $\Delta_R \simeq (-4.455 - 2.270i)\,\mu\mathrm{eV}$ into $\Delta_{\mathrm{int}} = (1-w)\Delta_L + w\Delta_R$.

- $w = 0.25$: $\Delta_{\mathrm{int}} = [0.75(5) + 0.25(-4.455 - 2.270i)]\,\mu\mathrm{eV} \simeq (2.636 - 0.567i)\,\mu\mathrm{eV}$. Magnitude $|\Delta_{\mathrm{int}}| \simeq 2.697\,\mu\mathrm{eV}$, splitting $E_{\mathrm{VS}} \simeq 5.39\,\mu\mathrm{eV}$, phase $\phi_v \simeq -12.1^\circ$.
- $w = 0.75$: $\Delta_{\mathrm{int}} = [0.25(5) + 0.75(-4.455 - 2.270i)]\,\mu\mathrm{eV} \simeq (-2.091 - 1.702i)\,\mu\mathrm{eV}$. Magnitude $|\Delta_{\mathrm{int}}| \simeq 2.697\,\mu\mathrm{eV}$, splitting $E_{\mathrm{VS}} \simeq 5.39\,\mu\mathrm{eV}$, phase $\phi_v \simeq -140.9^\circ$.

The two positions have the same splitting $5.39\,\mu\mathrm{eV}$, yet the coupling phases differ by about $129^\circ$.

~~~{=latex}
\end{samepage}
~~~

**Solution 4.** $2k_0 z_0 = 2 \times 0.85 \times \frac{2\pi}{0.5431} \times 0.05 \simeq 0.983\,\mathrm{rad} \simeq 56.3^\circ$. Add $+56.3^\circ$ to the phase everywhere to obtain $\phi_v'(A) = 71.3^\circ$ and $\phi_v'(B) = 166.3^\circ$. Their difference $\phi_v'(B) - \phi_v'(A) = 166.3^\circ - 71.3^\circ = 95^\circ$ is still $110^\circ - 15^\circ = 95^\circ$.

**Solution 5.**
(a) Take the inner product of the excited-state bra $\langle e(B)| = \frac{1}{\sqrt{2}}\bigl(\langle +z| + e^{+i\phi_v(B)}\langle -z|\bigr)$ at B with the ground-state ket $|g(A)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle - e^{-i\phi_v(A)}|-z\rangle\bigr)$ at A:
$$
\langle e(B)\mid g(A)\rangle = \frac{1 - e^{i(\phi_v(B)-\phi_v(A))}}{2} = \frac{1 - e^{i\delta\phi}}{2}.
$$
Now take the squared modulus:
$$
P_e = \frac{(1 - \cos\delta\phi)^2 + \sin^2\delta\phi}{4} = \frac{2 - 2\cos\delta\phi}{4} = \sin^2\!\left(\frac{\delta\phi}{2}\right).
$$
(b) $\delta\phi = 60^\circ \implies P_e = \sin^2(30^\circ) = 0.25$ ($25\%$), $\delta\phi = 90^\circ \implies P_e = \sin^2(45^\circ) = 0.50$ ($50\%$), and $\delta\phi = 180^\circ \implies P_e = \sin^2(90^\circ) = 1.00$ ($100\%$). A phase change of $180^\circ$ makes the ground state $\frac{1}{\sqrt{2}}(|+z\rangle - e^{-i\phi_v(A)}|-z\rangle)$ at A coincide with the excited state $\frac{1}{\sqrt{2}}(|+z\rangle + e^{-i(\phi_v(A)+\pi)}|-z\rangle)$ at B. In fact, $e^{-i(\phi_v(A)+\pi)}=-e^{-i\phi_v(A)}$. In the sudden limit the excited outcome is then certain.

**Solution 6.**
(a) $|\Delta| = \sqrt{2^2 + (2\sqrt{3})^2} = \sqrt{4 + 12} = 4\,\mu\mathrm{eV}$. The characteristic equation $(d-E)(-d-E) - |\Delta|^2 = 0$ gives $E^2 = d^2 + |\Delta|^2 = 3^2 + 4^2 = 25$. The energies are $\pm 5\,\mu\mathrm{eV}$ and the gap is $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$.

(b) The relation $E_{\mathrm{VS}} = 2|\Delta|$ is exact when the bare-valley diagonal energies are equal ($d = 0$).

### References

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). Sec. III.A, Eqs. (1)–(3), Appendix E. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. S. Goswami et al., *Nature Physics* **3**, 41–45 (2007). Interface steps and lateral confinement. [DOI](https://doi.org/10.1038/nphys475)
3. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Figure 2 and the valley-splitting map. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
4. M. Volmer et al., *npj Quantum Information* **10**, 61 (2024). Valley-splitting maps from spin measurements. [DOI](https://doi.org/10.1038/s41534-024-00852-7)
5. M. Friesen et al., *Physical Review B* **75**, 115318 (2007). Interface height and coupling phase. [DOI](https://doi.org/10.1103/PhysRevB.75.115318)
6. M. Künne et al., *Nature Communications* **15**, 4977 (2024). SpinBus valley Hamiltonian, Eq. (5). [DOI](https://doi.org/10.1038/s41467-024-49182-4)
