---
title: "When Does a Valley State Follow the Moving Dot?"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 9"
---

# Chapter 9. When Does a Valley State Follow the Moving Dot?

The paths in Figure 8.4 have exactly the same splitting $E_{\mathrm{VS}}(X)$ from $A$ to $B$. On one path the phase $\phi_v$ stays at $0^\circ$. On the other the coupling skirts the origin and $\phi_v$ turns through $152^\circ$. Start in the valley ground state $|g(A)\rangle$ on either path. Is the probability of finding $|e(B)\rangle$ at the destination the same?

On one path the ground-state population stays at one. On the other, it depends on how much time the shuttle takes. To see why, distinguish the instantaneous ground state $|g(X)\rangle$ from the state $|\psi(t)\rangle$ that obeys the Schrödinger equation. We keep just the two valley levels here and omit spin and higher orbitals.

## 9.1 Changing energies with a common eigenbasis {#sec-commutativity}

In the fixed bare-valley basis $\{|+z\rangle, |-z\rangle\}$, write the coupling in terms of magnitude $\rho(t) = |\Delta_{\mathrm{int}}(t)| = E_{\mathrm{VS}}(t)/2$ and phase $\phi_v(t)$. The time-dependent Hamiltonian is

$$
H_v(t) = \rho(t)\bigl[\cos\phi_v(t)\,\tau_x - \sin\phi_v(t)\,\tau_y\bigr].
$$

The instantaneous splitting is $2\rho(t) = E_{\mathrm{VS}}(t)$. Suppose the phase stays at $\phi_v(t) = \phi_0$ and only $\rho(t)$ changes, as on the teal path in Figure 8.4 ($\phi_0 = 0$). The matrix $\cos\phi_0\,\tau_x-\sin\phi_0\,\tau_y$ is the same at all times. Only the factor $\rho(t)$ changes. On the teal path the matrix is $\tau_x$. At any two times $t_1, t_2$ the Hamiltonians multiply in either order with the same result. They **commute**.

$$
\phi_v(t) = \phi_0 \quad\Longrightarrow\quad \bigl[H_v(t_1),\, H_v(t_2)\bigr] = 0 .
$$

**What does commutation tell us about the state and the energy?**
Distinguish two statements.

- **Energy expectation.** For closed Schrödinger evolution, $d\langle H\rangle/dt=\langle\partial_t H\rangle$. A time-independent $H$ guarantees conservation. Here, a ground-state input gives $\langle H_v\rangle=-\rho(t)$, which changes with the magnitude.
- **Common basis.** Pairwise commuting Hermitian matrices can be diagonalized together. The populations in that basis stay fixed while phases accumulate. Which state has the lower energy can still change.

Look at Figure 9.1(a). With $\phi_v = \phi_0$ fixed, the effective field $\mathbf h_v(t)$ changes length $\rho(t)$ without turning. Reducing the coupling from $5\,\mu\mathrm{eV}$ to $1\,\mu\mathrm{eV}$ takes the ground-state energy from $-5\,\mu\mathrm{eV}$ to $-1\,\mu\mathrm{eV}$. The ground-state vector remains $|g\rangle = \frac{1}{\sqrt 2}(|+z\rangle - e^{-i\phi_0}|-z\rangle)$. An electron prepared in $|g\rangle$ picks up a dynamical phase and never enters $|e\rangle$.

On a fixed-phase path with $E_{\mathrm{VS}}>0$ the ground-state population is exactly one. If the coupling crosses zero and changes sign, there is another possibility. In $H_v=a(t)\tau_x$, changing $a(t)$ from positive to negative preserves the common-basis populations but swaps the energy order. At $\Delta_{\mathrm{int}}=0$ the two levels are degenerate.

**Example 9.1. Checking the commutator.** **(a)** At $t_1$ take $\Delta_1 = 5\,\mu\mathrm{eV}$ and at $t_2$ take $\Delta_2 = 1\,\mu\mathrm{eV}$ (fixed phase $\phi_v = 0^\circ$).
$$
H_v(t_1) = 5\tau_x\,\mu\mathrm{eV},\quad H_v(t_2) = \tau_x\,\mu\mathrm{eV}
\implies [H_v(t_1), H_v(t_2)] =0.
$$

**(b)** At $t_1$ take $\Delta_1 = 5\,\mu\mathrm{eV}$ ($\phi_v=0^\circ$) and at $t_2$ take $\Delta_2 = 5i\,\mu\mathrm{eV}$ ($\phi_v=90^\circ$).
$$
H_v(t_1) = 5\tau_x\,\mu\mathrm{eV},\quad H_v(t_2) = -5\tau_y\,\mu\mathrm{eV}
\implies [H_v(t_1), H_v(t_2)] = -50i\,\tau_z\,(\mu\mathrm{eV})^2 \neq 0.
$$
The magnitudes are both $5\,\mu\mathrm{eV}$. Changing the phase gives a nonzero commutator. The eigenbasis axes have turned.

## 9.2 Precession and adiabatic following {#sec-precession-intuition}

For $H_v=\mathbf h_v\cdot\boldsymbol\tau$ the Bloch vector precesses about a fixed $\mathbf h_v$ with angular frequency $\omega_v=2|\mathbf h_v|/\hbar=E_{\mathrm{VS}}/\hbar$. The ground-state vector points along $-\mathbf h_v$. If it starts exactly there and the axis stays fixed, it does not turn. For spin, the same picture uses the Larmor angular frequency $E_Z/\hbar$.

- **Adiabatic limit.** Follow a smooth path slowly enough with a nonzero gap. A state prepared in the ground state stays close to the instantaneous ground state. A small misalignment can develop while the axis turns.
- **Sudden limit.** If the passage is so short that $\int \|H_v(t)\|\,dt/\hbar$ is small, the state barely changes in the fixed basis. The ground-state axis can still turn. If the initial ground state points west and the final ground state east, a state still pointing west is close to the final excited state.

A small gap can increase misalignment. How much excitation remains at the end depends on how far, how fast, and in what manner the axis changes. Section 9.1 showed that varying the gap at fixed phase can give zero excitation.

![**Figure 9.1.** Three cases on the valley Bloch sphere. (a) Fixed phase, changing field length. (b) Adiabatic following of the moving ground state. The arrows indicate the changing eigenstate direction. (c) A sudden rotation of $180^\circ$. The actual state keeps its initial direction and overlaps the new excited state.](figures/commuting-vs-rotating.png){#fig-commuting-vs-rotating}

## 9.3 How fast does a valley eigenvector turn? {#sec-nonadiabatic-coupling}

Picture the two orthogonal unit vectors $|g(t)\rangle$ and $|e(t)\rangle$ turning with time. Project the ground state $|g(t+dt)\rangle$ a short time $dt$ later onto the current excited state $\langle e(t)|$.

$$
\langle e(t) \mid g(t+dt)\rangle
= \langle e(t) \mid \bigl(|g(t)\rangle + dt\,|\dot g(t)\rangle + O(dt^2)\bigr)
= dt\,\langle e(t) \mid \dot g(t)\rangle + O(dt^2).
$$

At equal times $\langle e(t)\mid g(t)\rangle=0$. The quantity $\langle e\mid\dot g\rangle$ is the rate of change of the complex amplitude along the present excited state as the ground state moves infinitesimally. Its units are $\mathrm{s}^{-1}$. Its phase depends on the eigenvector convention, but its magnitude does not.

Even a unit complex vector can have a purely imaginary derivative component $\langle g|\dot g\rangle$ along itself, due to its overall phase. Orthogonality $\langle e|g\rangle = 0$ removes that component in the projection.

### Differentiate the eigenstates

From Section 7.5, the instantaneous eigenstates in the fixed basis are

$$
|g(t)\rangle = \frac{1}{\sqrt 2}\bigl(|+z\rangle - e^{-i\phi_v(t)}|-z\rangle\bigr),
\qquad
|e(t)\rangle = \frac{1}{\sqrt 2}\bigl(|+z\rangle + e^{-i\phi_v(t)}|-z\rangle\bigr).
$$

Here $\phi_v$ is the coupling phase. With the $|+z\rangle$ coefficient as reference, the $|-z\rangle$ coefficient has phase $\pi-\phi_v$ in the ground state and $-\phi_v$ in the excited state. Keep that convention while differentiating.

1. **Differentiate in time.** The fixed basis $|+z\rangle, |-z\rangle$ does not vary, so only the phase factor is differentiated.
$$
|\partial_t g(t)\rangle = \frac{1}{\sqrt 2}\bigl(0 + i\dot\phi_v(t)\,e^{-i\phi_v(t)}|-z\rangle\bigr).
$$
2. **Take the inner product with $\langle e(t)| = \frac{1}{\sqrt 2}(\langle +z| + e^{+i\phi_v(t)}\langle -z|)$.** Use $\langle +z|-z\rangle = 0$ and $\langle -z|-z\rangle = 1$. The phase factor $e^{+i\phi_v}e^{-i\phi_v} = 1$ cancels.
$$
\langle e(t) \mid \partial_t g(t)\rangle
= \frac{1}{2}\bigl(0 + e^{+i\phi_v(t)}\cdot i\dot\phi_v(t)\,e^{-i\phi_v(t)}\bigr)
= \frac{i\dot\phi_v(t)}{2}.
$$
3. **Take the magnitude.**
$$
\boxed{\bigl|\langle e(t) \mid \partial_t g(t)\rangle\bigr| = \frac{|\dot\phi_v(t)|}{2}.}
$$

Where $\Delta_{\mathrm{int}}\ne 0$ and the phase is continuous, the phase rate $\dot\phi_v(t)$ follows from the complex coupling $\Delta_{\mathrm{int}}(t) = \rho e^{i\phi_v}$ and its derivative $\Delta_{\mathrm{int}}^*\dot\Delta_{\mathrm{int}} = \rho\dot\rho + i\rho^2\dot\phi_v$. For a one-dimensional route $X(t)$ at speed $v(t) = \dot X(t)$, use the chain rule.

$$
\dot\phi_v(t) = \frac{\operatorname{Im}\bigl(\Delta_{\mathrm{int}}^*\,\dot\Delta_{\mathrm{int}}\bigr)}{|\Delta_{\mathrm{int}}|^2},
\qquad
\dot\Delta_{\mathrm{int}}(t) = v(t)\,\partial_X\Delta_{\mathrm{int}}(X).
$$

For the same landscape ($\partial_X\Delta_{\mathrm{int}}$ fixed), doubling $v$ doubles $\dot\Delta_{\mathrm{int}}$ and the phase rate $\dot\phi_v$ at a given position.

## 9.4 The Hamiltonian in a moving basis {#sec-rotating-frame}

We can write the state in a fixed basis or expand it in $|e(t)\rangle$ and $|g(t)\rangle$ at each time. In the second description, differentiate the basis as well. Both this transformation and the driven spin frame in Part I, Chapter 2 give $-i\hbar U^\dagger\dot U$. There $U$ rotates about a spin axis at the drive frequency. Here the columns of $U$ are the valley eigenvectors along $X(t)$.

- **Method 1. Fixed bare-valley basis $\{|+z\rangle, |-z\rangle\}$.** With fixed axes, solve the Schrödinger equation using the physical Hamiltonian $H_v(t)$.
$$
i\hbar\,\partial_t|\psi(t)\rangle = H_v(X(t))\,|\psi(t)\rangle .
$$
At arrival time $t_f$, project the final state onto the excited state there to obtain $P_e = |\langle e(t_f)\mid\psi(t_f)\rangle|^2$.

- **Method 2. Instantaneous eigenbasis $\{|e(t)\rangle,|g(t)\rangle\}$.** Evolve its coefficients. The moving basis contributes $-i\hbar U^\dagger\dot U$.

### Use the product rule

Put the eigenvectors into a unitary matrix $U(t) = \bigl(|e(t)\rangle,\; |g(t)\rangle\bigr)$. If the moving-basis coefficient vector is $\mathbf c(t) = (c_e(t),\, c_g(t))^{\mathsf T}$, then $|\psi(t)\rangle = U(t)\mathbf c(t)$.

1. Insert $|\psi\rangle = U\mathbf c$ on the left side of the fixed-basis Schrödinger equation and differentiate the product.
$$
i\hbar\,\partial_t(U\mathbf c) = i\hbar\dot U\mathbf c + i\hbar U\dot{\mathbf c} = H_v U\mathbf c .
$$
2. Move the term $i\hbar\dot U\mathbf c$ to the right.
$$
i\hbar U\dot{\mathbf c} = (H_v U - i\hbar\dot U)\mathbf c .
$$
3. Multiply both sides on the left by $U^\dagger$ and use $U^\dagger U = I$.
$$
i\hbar\,\dot{\mathbf c}(t) = \underbrace{\bigl(U^\dagger H_v U - i\hbar U^\dagger\dot U\bigr)}_{H_{\mathrm{inst}}(t)}\,\mathbf c(t).
$$

Let's look at the two terms in $H_{\mathrm{inst}}(t)$.

- The first term $U^\dagger H_v U$ gives the diagonal matrix $\operatorname{diag}(+\rho, -\rho)$.
- The off-diagonal $(e,g)$ element of the second term $-i\hbar U^\dagger\dot U$ is $-i\hbar$ times the overlap $\langle e|\dot g\rangle = i\dot\phi_v/2$ from Section 9.3.
$$
\bigl(-i\hbar U^\dagger\dot U\bigr)_{eg}
= -i\hbar\langle e(t)\mid\dot g(t)\rangle
= -i\hbar\left(\frac{i\dot\phi_v}{2}\right)
= +\frac{\hbar\dot\phi_v}{2}.
$$
The diagonal elements $-i\hbar\langle e|\dot e\rangle = -i\hbar\langle g|\dot g\rangle = -\hbar\dot\phi_v/2$ follow the same way. The complete matrix is

$$
H_{\mathrm{inst}}(t)
= \begin{pmatrix} +E_{\mathrm{VS}}/2 & 0 \\ 0 & -E_{\mathrm{VS}}/2 \end{pmatrix}
+ \frac{\hbar\dot\phi_v}{2}\begin{pmatrix} -1 & +1 \\ +1 & -1 \end{pmatrix}.
$$

The common diagonal shift $-\frac{\hbar\dot\phi_v}{2}I$ gives only an overall phase and leaves populations unchanged.

### What does the ratio $\eta_v$ measure?

Remove the common shift from $H_{\mathrm{inst}}(t)$ to see the two competing energy scales.

$$
H_{\mathrm{inst}}^{\mathrm{eff}}(t) =
\begin{pmatrix}
+E_{\mathrm{VS}}(t)/2 & +\hbar\dot\phi_v(t)/2 \\
+\hbar\dot\phi_v(t)/2 & -E_{\mathrm{VS}}(t)/2
\end{pmatrix}.
$$

The diagonal gap $E_{\mathrm{VS}}$ accumulates relative phase. The off-diagonal entry $V=\hbar\dot\phi_v/2$ connects the two instantaneous coefficients. Freeze the matrix at one time. For $|V|\ll E_{\mathrm{VS}}$, first-order perturbation theory gives a mixing amplitude of order $|V|/E_{\mathrm{VS}}$. This motivates the local ratio [1, 2]

$$
\boxed{
\eta_v(t)=\frac{|V(t)|}{E_{\mathrm{VS}}(t)}
=\frac{\hbar|\dot\phi_v(t)|}{2E_{\mathrm{VS}}(t)}
=\frac{|\dot\phi_v(t)|}{2\omega_v(t)}.
}
$$

Small $\eta_v$ means weak coupling from basis rotation at that moment. If $\eta_v$ is near one, examine that interval closely. A local criterion alone cannot guarantee adiabatic following over the full trajectory or predict the final excitation. Amplitudes generated at different times can interfere. We'll integrate an example in the next section. [2]

### Where does the basis-change term go?

The term $-i\hbar U^\dagger\dot U$ comes from applying the product rule to $i\hbar\partial_t|\psi\rangle = H_v|\psi\rangle$ when changing coordinates. It represents the motion of the basis.

- In the fixed basis, use $H_v$ with $\Delta_{\mathrm{int}}(X(t))$.
- In the instantaneous basis, add the basis-change term to diagonal $U^\dagger H_v U$. Dropping it would give $P_e=0$ on every route for a ground-state input.
- The deliberate error in Figure 9.4 transforms the moving-basis term back with $U(\cdot)U^\dagger$ and then adds it to $H_v$. That counts the effect twice. Projection onto a moving orbital basis is a separate question.

~~~{=latex}
\Needspace{86mm}
~~~

**Example 9.2. Finding $\eta_v$ at the center of a 10 nm route for $T = 10\,\mathrm{ns}, 1\,\mathrm{ns}, 0.1\,\mathrm{ns}$.**
In $10\text{--}20\,\mathrm{nm}$ of Example 8.4, let $\Delta_R$ vary linearly from $+5$ to $-5\,\mu\mathrm{eV}$, with $\Delta_I = 5\,\mu\mathrm{eV}$. If the time is $T$ then $\dot\Delta_{\mathrm{int}}=(-10\,\mu\mathrm{eV})/T$. Below we use $T_{\mathrm{ns}}=T/(1\,\mathrm{ns})$.

- At the center ($X = 15\,\mathrm{nm}$), $\Delta_{\mathrm{int}} = 5i\,\mu\mathrm{eV}$ and hence $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$.
- Section 9.3 gives the phase rate at the center:
$$
\dot\phi_v = \frac{\operatorname{Im}\bigl[(-5i)(-10/T_{\mathrm{ns}})\bigr]}{5^2} = \frac{2}{T_{\mathrm{ns}}}\,\mathrm{rad/ns}.
$$
- Insert $\hbar \simeq 0.6582\,\mu\mathrm{eV\cdot ns}$ to find $|V| = \hbar|\dot\phi_v|/2$ and $\eta_v = |V|/E_{\mathrm{VS}}$ at each traversal time.

| Time for 10 nm $T$ | Speed $v$ | Central phase rate $\lvert\dot\phi_v\rvert$ | Rotation coupling $\lvert V\rvert$ | Central ratio $\eta_v$ |
|---:|---:|---:|---:|---:|
| $10\,\mathrm{ns}$ | $1\,\mathrm{m/s}$ | $0.20\,\mathrm{rad/ns}$ | $0.0658\,\mu\mathrm{eV}$ | $0.0066$ |
| $1\,\mathrm{ns}$ | $10\,\mathrm{m/s}$ | $2.00\,\mathrm{rad/ns}$ | $0.658\,\mu\mathrm{eV}$ | $0.0658$ |
| $0.1\,\mathrm{ns}$ | $100\,\mathrm{m/s}$ | $20.0\,\mathrm{rad/ns}$ | $6.58\,\mu\mathrm{eV}$ | $0.658$ |

![**Figure 9.2.** The 10–20 nm route of Example 8.4 ($\Delta_{\mathrm{int}}: 5+5i \to 5i \to -5+5i\,\mu\mathrm{eV}$) for traversal times $T = 0.1, 0.5, 1.0\,\mathrm{ns}$. (a) The instantaneous gap $E_{\mathrm{VS}}(X)$ reaches $10\,\mu\mathrm{eV}$ at $X=15\,\mathrm{nm}$. (b) Coupling from basis rotation $|V(X)| = \hbar|\dot\phi_v|/2$ peaks there and grows linearly with speed. (c) So does $\eta_v(X) = |V|/E_{\mathrm{VS}}$ ($0.66$ at $T=0.1\,\mathrm{ns}$).](figures/rotating-frame-terms.png){#fig-rotating-frame-terms}

## 9.5 Integrating the Schrödinger equation {#sec-numerical-evolution}

The local ratio $\eta_v(t)$ helps locate regions of strong mixing. To obtain the actual final excitation $P_e$, integrate from start to finish. Amplitudes generated along the way acquire dynamical phases and can add or cancel. [2]

Figure 9.3 and the table below show the results for the straight $10\text{--}20\,\mathrm{nm}$ path from Example 9.2. We start in $|g(0)\rangle$ and use $\Delta_{\mathrm{int}}(s) = [(5-10s)+5i]\,\mu\mathrm{eV}$ with $s=t/T\in[0,1]$. For comparison we keep the same magnitude but hold the phase at $0^\circ$ ($\Delta_{\mathrm{fixed}}(s) = |\Delta_{\mathrm{int}}(s)|$).

![**Figure 9.3.** An isolated two-level model on the 10–20 nm route. (a) Final valley excitation $P_e$ versus traversal time $T$. The fixed-phase path is exactly $P_e = 0$. The varying-phase path turns by $90^\circ$, approaches the sudden limit $\sin^2 45^\circ = 0.5$ from Chapter 7, Problem 5 at high speed, and falls toward zero with interference ripples at low speed. (b) Instantaneous excited-state population $|c_e(X)|^2$. At $T = 0.25\,\mathrm{ns}$ the population rises en route and falls slightly before arrival.](figures/excitation.png){#fig-excitation}

| Traversal time $T$ | Central $\eta_v$ | Varying phase $P_e$ | Fixed phase $P_e$ |
|---:|---:|---:|---:|
| $0.05\,\mathrm{ns}$ | $1.316$ | $0.476$ ($47.6\%$) | $0$ |
| $0.1\,\mathrm{ns}$ | $0.658$ | $0.411$ ($41.1\%$) | $0$ |
| $0.2\,\mathrm{ns}$ | $0.329$ | $0.221$ ($22.1\%$) | $0$ |
| $0.5\,\mathrm{ns}$ | $0.132$ | $0.000624$ | $0$ |
| $1.0\,\mathrm{ns}$ | $0.0658$ | $0.00126$ | $0$ |
| $2.0\,\mathrm{ns}$ | $0.0329$ | $0.000530$ | $0$ |
| $10.0\,\mathrm{ns}$ | $0.00658$ | $0.0000108$ | $0$ |

Look at $T = 0.5\,\mathrm{ns}$ ($P_e = 6.24\times 10^{-4}$) and the slower $T = 1.0\,\mathrm{ns}$ ($P_e = 1.26\times 10^{-3}$). The faster passage leaves less excitation. For $T \approx 0.5\,\mathrm{ns}$, the nonadiabatic amplitudes accumulated along the route interfere destructively. Hence the final $P_e$ need not be monotonic in the local ratio $\eta_v$. [2]

### Numerical check of the two frames and the double-counting error

Figure 9.4 checks both frames and the deliberate implementation errors on the same 10–20 nm route.

![**Figure 9.4.** Four integrations. The correct fixed-basis and instantaneous-basis curves overlap. Omitting the moving-basis term in the instantaneous basis gives zero. Adding the transformed term to the fixed-basis Hamiltonian gives $P_e\simeq0.801$ at $T=0.1\,\mathrm{ns}$. The correct result is $0.411$.](figures/double-counting-trap.png){#fig-double-counting-trap}

## 9.6 What a map of valley splitting leaves out {#sec-lima-burkard}

### Case 1. Equal $E_{\mathrm{VS}}(t)$, different transitions (Lima & Burkard, *PRB*, 2025)

Lima and Burkard studied how the Hamiltonian path affects excitation over a finite shuttle. We apply the idea to three routes built from Figure 8.4. [3]

Figure 9.5 uses the same gap profile (minimum $E_{\mathrm{VS,min}} = 2\,\mu\mathrm{eV}$, endpoint values $8.25\,\mu\mathrm{eV}$).

- **Path 1. Fixed phase ($\Delta\phi = 0^\circ$).** A round trip on the real axis gives $P_e = 0$ at every speed.
- **Path 2. Straight pass near zero ($\Delta\phi \simeq 152^\circ$).** $\Delta = [(4-8s)+i]\,\mu\mathrm{eV}$. At $T = 0.5\,\mathrm{ns}$, the result is $P_e = 0.787$, at $T=1\,\mathrm{ns}$ it is $0.533$, and at $T=5\,\mathrm{ns}$ it is $0.048$.
- **Path 3. Twice the phase change.** Keep the radius of path 2 and set the phase to $\phi_3(s)=2[\phi_2(s)-\phi_2(0)]$. At $T=5\,\mathrm{ns}$, $P_e=0.069$ is larger than $0.048$ for path 2. At $T=0.5\,\mathrm{ns}$, path 3 gives $P_e=0.237$, below the $0.787$ for path 2. In the sudden limit only the endpoint directions enter the projection. Problem 5 works it out.

![**Figure 9.5.** Three model trajectories with the same gap. (a) Complex paths: fixed phase $0^\circ$, straight pass $152^\circ$, faster winding $304^\circ$. (b) The splittings $E_{\mathrm{VS}}(s)$ coincide. (c) The final excitation $P_e(T)$ as a function of time $T$ depends strongly on the path.](figures/lima-burkard-demo.png){#fig-lima-burkard-demo}

### Case 2. Interpreting a measured map (Volmer et al., *Nat. Commun.*, 2026)

Volmer et al. measured $E_{\mathrm{VS}}(X)$ and spin signals during shuttling in Si/SiGe. The splitting map gives the modulus. Figure 9.5 shows why several phase trajectories and final excitation probabilities can fit the same modulus. Reference 59 of their paper points to a separate study using a $g$-factor map to infer the complex coupling. [4]

### How speed enters

Increasing speed on a given route increases $|\dot\phi_v|$ and $\eta_v$ at each point. Interference can make the final excitation nonmonotonic, as in Figure 9.3. Chapter 10 studies an isolated avoided crossing and compares following the ground valley with retaining an uncoupled spin–valley product state.

## Concept Checks

1. With fixed phase, $E_{\mathrm{VS}}$ drops from $100\,\mu\mathrm{eV}$ to $5\,\mu\mathrm{eV}$. Why is there no excitation for a ground-state input?
2. What does $[H_v(t_1),H_v(t_2)]=0$ at all pairs of times guarantee? Discuss basis populations and energy separately.
3. Why must a fixed-basis simulation avoid adding the moving-basis term $-i\hbar U^\dagger\dot U$?
4. Why is the off-diagonal coupling divided by the diagonal gap in $H_{\mathrm{inst}}$ a useful local measure $\eta_v$?

**Answer 1.** With fixed $\phi_v(X)$ the matrices commute ($[H_v(t_1), H_v(t_2)]=0$). The eigenbasis does not turn. Changing the magnitude alone cannot excite the isolated valley system.

**Answer 2.** A common eigenbasis exists, and its populations are constant. The prepared ground state gives $\langle H_v\rangle=-\rho(t)$, which changes as the magnitude changes.

**Answer 3.** The physical generator is $H_v(X(t))$ in the fixed basis. The term $-i\hbar U^\dagger\dot U$ appears only in the moving frame. Combining them counts the frame change twice.

**Answer 4.** First-order perturbation theory for a snapshot gives a mixing amplitude of order $|V|/E_{\mathrm{VS}}$. A final probability also needs the phases and amplitudes accumulated along the whole route.

## Problems

**Problem 1. Calculating $\dot\phi_v, |V|, \eta_v$ on a linear route.** Over time $T = 4\,\mathrm{ns}$ the coupling changes linearly as $\Delta_{\mathrm{int}}(t) = [(8 - 4t/(1\,\mathrm{ns})) + 4i]\,\mu\mathrm{eV}$ ($0 \le t \le 4\,\mathrm{ns}$).

**(a)** Find $E_{\mathrm{VS}}$ and $\dot\phi_v = \operatorname{Im}(\Delta^*\dot\Delta)/|\Delta|^2$ at the start $t = 0$ and midpoint $t = 2\,\mathrm{ns}$.

**(b)** Find $|V| = \hbar|\dot\phi_v|/2$ and $\eta_v$ at both times ($\hbar \simeq 0.6582\,\mu\mathrm{eV\cdot ns}$).

**Problem 2. Speed for a specified local ratio.** At the minimum $X_\ast$ of a low-gap pocket, take $\Delta_{\mathrm{int}}(X_\ast) = 2i\,\mu\mathrm{eV}$ and slope $\partial_X\Delta_{\mathrm{int}}(X_\ast) = -0.8\,\mu\mathrm{eV/nm}$. How large can $v$ ($\mathrm{nm/ns} = \mathrm{m/s}$) be if $\eta_v \le 0.10$?

**Problem 3. Constructing $H_{\mathrm{inst}}$.** At one instant $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$ and $|\dot\phi_v| = 20\,\mathrm{rad/ns}$ ($\dot\phi_v > 0$).

**(a)** Find the $2\times 2$ matrix $H_{\mathrm{inst}}$ with and without its common shift.

**(b)** Find the gap of $H_{\mathrm{inst}}^{\mathrm{eff}}$ and compare with $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$.

**Problem 4. Anti-Hermiticity and the overlap $\langle e|\dot g\rangle$.** Differentiate $|g(t)\rangle, |e(t)\rangle$ of Section 7.5 and calculate all four overlaps below.
$$
\langle e|\dot e\rangle,\quad \langle g|\dot g\rangle,\quad \langle e|\dot g\rangle,\quad \langle g|\dot e\rangle .
$$
Show that $-i\hbar U^\dagger\dot U$ is Hermitian.

**Problem 5. Comparing the sudden limits.** Use paths 2 ($\Delta\phi = 152^\circ$) and 3 ($\Delta\phi = 304^\circ$) of Figure 9.5. For $T \to 0$, apply $P_e = \sin^2(\Delta\phi/2)$ from Chapter 7, Problem 5 to determine $P_e$. At the left of Figure 9.5(c) ($T \ll 1\,\mathrm{ns}$), why does the more strongly winding path settle at a lower $P_e$?

**Problem 6. Dynamical phase on a fixed-phase path.** Let $\Delta_{\mathrm{int}}(t) = [5 - 2t/(1\,\mathrm{ns})]\,\mu\mathrm{eV}$ ($0 \le t \le 2\,\mathrm{ns}$) stay on the positive real axis. Prepare $|g\rangle = \frac{1}{\sqrt 2}(|+z\rangle - |-z\rangle)$ at $t = 0$. Find the exact state $|\psi(2\,\mathrm{ns})\rangle$ at $t = 2\,\mathrm{ns}$ and its dynamical phase in radians, with the common energy removed.

### Solutions

**Solution 1.** The derivative is constant, $\dot\Delta = -4\,\mu\mathrm{eV/ns}$.

**(a)**

- $t = 0$: $\Delta = (8+4i)\,\mu\mathrm{eV}$, $|\Delta|^2 = 80\,(\mu\mathrm{eV})^2$, $E_{\mathrm{VS}} = 2|\Delta| \simeq 17.89\,\mu\mathrm{eV}$.
  $\Delta^*\dot\Delta = (-32+16i)\,(\mu\mathrm{eV})^2/\mathrm{ns}$, $\dot\phi_v = \frac{16}{80}\,\mathrm{rad/ns} = 0.20\,\mathrm{rad/ns}$.
- $t = 2\,\mathrm{ns}$: $\Delta = 4i\,\mu\mathrm{eV}$, $|\Delta|^2 = 16\,(\mu\mathrm{eV})^2$, $E_{\mathrm{VS}} = 2|\Delta| = 8.00\,\mu\mathrm{eV}$.
  $\Delta^*\dot\Delta = 16i\,(\mu\mathrm{eV})^2/\mathrm{ns}$, $\dot\phi_v = \frac{16}{16}\,\mathrm{rad/ns} = 1.00\,\mathrm{rad/ns}$.

**(b)** Use each phase rate in $|V|=\hbar|\dot\phi_v|/2$. Divide by the local gap to obtain $\eta_v$.

- $t = 0$: $|V| = 0.6582 \times 0.20 / 2 \simeq 0.0658\,\mu\mathrm{eV}$, $\eta_v = 0.0658 / 17.89 \simeq 0.0037$.
- $t = 2\,\mathrm{ns}$: $|V| = 0.6582 \times 1.00 / 2 \simeq 0.329\,\mu\mathrm{eV}$, $\eta_v = 0.329 / 8.00 \simeq 0.0411$.

The phase rate is five times larger at the center and the gap is smaller. The ratio $\eta_v$ rises by more than a factor of eleven.

**Solution 2.** The chain rule gives $\dot\Delta = v\,\partial_X\Delta = -0.8\,v\,\mu\mathrm{eV/ns}$ ($v$ in $\mathrm{nm/ns} = \mathrm{m/s}$). At $X_\ast$, $\Delta = 2i\,\mu\mathrm{eV}$, so $E_{\mathrm{VS}} = 4\,\mu\mathrm{eV}$ and
$$
\dot\phi_v = \frac{\operatorname{Im}\bigl[(-2i)(-0.8\,v)\bigr]}{2^2} = \frac{1.6\,v}{4} = 0.4\,v\;(\mathrm{rad/ns}).
$$
Solve the local requirement $\eta_v = \frac{\hbar|\dot\phi_v|}{2 E_{\mathrm{VS}}} = \frac{0.6582 \times 0.4\,v}{2 \times 4} \le 0.10$ to obtain
$$
v \le \frac{0.8}{0.6582 \times 0.4} \simeq 3.04\,\mathrm{nm/ns} = 3.04\,\mathrm{m/s}.
$$

~~~{=latex}
\Needspace{75mm}
~~~

**Solution 3.**

**(a)** $\rho = E_{\mathrm{VS}}/2 = 5\,\mu\mathrm{eV}$ and $\hbar\dot\phi_v/2 = 0.6582 \times 20 / 2 \simeq 6.58\,\mu\mathrm{eV}$.
$$
H_{\mathrm{inst}} = \begin{pmatrix} 5 - 6.58 & +6.58 \\ +6.58 & -5 - 6.58 \end{pmatrix}
= \begin{pmatrix} -1.58 & +6.58 \\ +6.58 & -11.58 \end{pmatrix}\,\mu\mathrm{eV}.
$$
Subtract the common shift $-6.58\,I$:
$$
H_{\mathrm{inst}}^{\mathrm{eff}} = \begin{pmatrix} +5.00 & +6.58 \\ +6.58 & -5.00 \end{pmatrix}\,\mu\mathrm{eV}.
$$

**(b)** The eigenvalues of $H_{\mathrm{inst}}^{\mathrm{eff}}$ are $\pm\sqrt{5.00^2 + 6.58^2} \simeq \pm 8.26\,\mu\mathrm{eV}$, so the gap is $16.5\,\mu\mathrm{eV}$. The off-diagonal scale $6.58\,\mu\mathrm{eV}$ exceeds the diagonal energy $5.00\,\mu\mathrm{eV}$, giving $\eta_v = 0.658$. The eigenvectors of this instantaneous generator are strongly mixed. The scale $16.5\,\mu\mathrm{eV}$ includes the moving-basis term. Spectroscopy at the same time would give $10\,\mu\mathrm{eV}$.

**Solution 4.** Using $|\dot e\rangle = \frac{-i\dot\phi_v e^{-i\phi_v}}{\sqrt 2}|-z\rangle$ and $|\dot g\rangle = \frac{+i\dot\phi_v e^{-i\phi_v}}{\sqrt 2}|-z\rangle$ gives
$$
\langle e|\dot e\rangle = -\frac{i\dot\phi_v}{2},\qquad
\langle g|\dot g\rangle = -\frac{i\dot\phi_v}{2},\qquad
\langle e|\dot g\rangle = +\frac{i\dot\phi_v}{2},\qquad
\langle g|\dot e\rangle = +\frac{i\dot\phi_v}{2}.
$$
In $\langle g|\dot e\rangle$, the coefficients of $\langle -z|$ in $\langle g|$ and $|-z\rangle$ in $|\dot e\rangle$ each carry a minus sign. The phase factors cancel, leaving $+i\dot\phi_v/2$. Multiplying by $-i\hbar$ gives
$$
-i\hbar U^\dagger\dot U = -i\hbar\begin{pmatrix} -i\dot\phi_v/2 & +i\dot\phi_v/2 \\ +i\dot\phi_v/2 & -i\dot\phi_v/2 \end{pmatrix}
= \frac{\hbar\dot\phi_v}{2}\begin{pmatrix} -1 & +1 \\ +1 & -1 \end{pmatrix}.
$$
The result is real symmetric and thus Hermitian.

**Solution 5.**

- Path 2 ($\Delta\phi = 152^\circ$): $P_e = \sin^2(76^\circ) \simeq 0.941$ ($94.1\%$).
- Path 3 ($\Delta\phi = 304^\circ$): $P_e = \sin^2(152^\circ) \simeq 0.220$ ($22.0\%$).

In the sudden limit $|\psi\rangle$ stays near its starting direction. Project onto the final eigenbasis using the rounded angles in the question. Path 2 ends almost opposite the starting axis ($152^\circ$), so the excited state gets most of the weight. Path 3 turns through $304^\circ$ and ends only $56^\circ$ away from the initial direction. Its overlap with the ground state is larger.

**Solution 6.** At fixed phase $0^\circ$ the matrices commute. The state remains in $|g\rangle$, acquiring the phase associated with ground energy $E_g(t)=-[5-2t/(1\,\mathrm{ns})]\,\mu\mathrm{eV}$.
$$
\theta_{\mathrm{dyn}} = -\frac{1}{\hbar}\int_0^2 E_g(t)\,dt
= +\frac{1}{\hbar}\int_0^2 (5 - 2t)\,dt
= \frac{\bigl[5t - t^2\bigr]_0^2}{0.6582}
= \frac{6}{0.6582} \simeq 9.12\,\mathrm{rad}.
$$
The integration variable is in ns. Thus $|\psi(2\,\mathrm{ns})\rangle = e^{+i\cdot 9.12}\,|g\rangle$ and the excitation probability is exactly $P_e = 0$.

### References

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). Secs. III–IV, shuttle paths and valley dynamics. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. D. M. Tong et al., *Physical Review Letters* **95**, 110407 (2005). Limitations of local adiabatic conditions. [DOI](https://doi.org/10.1103/PhysRevLett.95.110407)
3. J. R. F. Lima and G. Burkard, *Physical Review B* **111**, 235439 (2025). Finite-time partial Landau–Zener model for shuttling. [DOI](https://doi.org/10.1103/y4xf-zjjx)
4. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Conveyor $E_{\mathrm{VS}}$ maps and spin coherence. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
