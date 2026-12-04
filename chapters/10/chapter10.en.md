---
title: "Avoided Crossings and Landau–Zener Dynamics"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 10"
---

# Chapter 10. Avoided Crossings and Landau–Zener Dynamics

A slow shuttle can help an electron stay in the valley ground state near a small gap. At a spin–valley resonance, a fast shuttle can instead preserve the original spin. To see why, ask which label should survive the passage: the fixed-basis state, or its rank in the instantaneous energy spectrum?

## 10.1 Crossings and avoided crossings {#sec-crossing-vs-anticrossing}

Suppose the energies of $A,B$ meet. If their off-diagonal coupling is zero throughout, the matrix stays diagonal. Starting in $A$ leaves you in $A$ with a phase.

- The **diabatic states** $A,B$ are the fixed-basis states in this model. Their energies are the straight lines with the coupling switched off.
- The **instantaneous energy branches** come from diagonalizing the coupled Hamiltonian. The two curves are separated by a minimum gap $2|\Delta_\perp|$.

![**Figure 10.1.** (a) A true crossing. The lower-left $A$ is the upper-right $A$. (b) An avoided crossing. Far from a standard single crossing, an input on the lower branch emerges on the upper branch with probability $P_{\mathrm{nonad}}$ and keeps $A$. With probability $1-P_{\mathrm{nonad}}$ it keeps the lower branch and becomes $B$.](figures/crossing.png){#fig-crossing}

A slow passage tends to follow the lower branch, which corresponds to $A$ on the far left and $B$ on the far right. A fast passage tends to preserve $A$. The state then starts below and finishes above the other level.

## 10.2 What does the Landau–Zener probability measure? {#sec-lz-formula}

Use $(A,B)$ as the ordered basis and define the detuning $\varepsilon(t)$ as the energy difference $E_A-E_B$. Sweep it through zero near $t_\ast$ via $\varepsilon(t) = \alpha(t - t_\ast)$. The sweep rate $|\alpha|$ is the rate of change of the energy difference, in $\mu\mathrm{eV/ns}$. The standard Hamiltonian is [1]

$$
\begin{aligned}
H_{\mathrm{LZ}}(t) &= \frac{\alpha(t-t_\ast)}{2}\,\tau_z
 + \operatorname{Re}\Delta_\perp\,\tau_x-\operatorname{Im}\Delta_\perp\,\tau_y\\
&= \begin{pmatrix}
+\alpha(t-t_\ast)/2 & \Delta_\perp\\
\Delta_\perp^* & -\alpha(t-t_\ast)/2
\end{pmatrix}.
\end{aligned}
$$

The instantaneous gap $E_+(t) - E_-(t) = 2\sqrt{(\varepsilon(t)/2)^2 + |\Delta_\perp|^2}$ has its minimum $2|\Delta_\perp|$ at $\varepsilon = 0$.

For the ideal single passage, hold $\Delta_\perp$ constant and sweep linearly from $t \to -\infty$ to $t \to +\infty$. A state that starts on the lower $\cap$ branch can emerge on the upper $\cup$ branch. The probability of this nonadiabatic passage is [1]

$$
\boxed{P_{\mathrm{nonad}} = \exp\!\left[-\frac{2\pi|\Delta_\perp|^2}{\hbar|\alpha|}\right].}
$$

| Question at the destination for a lower-branch input | Probability |
|---|---|
| Did it leave the lower $\cap$ branch for the upper $\cup$ branch ($=$ original diabatic state)? | $P_{\mathrm{nonad}}$ |
| Did it stay on the lower $\cap$ branch ($=$ different diabatic state)? | $1 - P_{\mathrm{nonad}}$ |

For $\alpha>0$ in Figure 10.1, the lower input is $A$. For $\Delta_\perp=0$ the formula gives $P_{\mathrm{nonad}}=1$. The probability of retaining $A$, now on the upper branch, is $100\%$. The transition $A\to B$ has probability $0\%$. Which one counts as an error depends on the target state.

**Change the speed.** For fixed coupling and spatial detuning slope, $|\alpha|$ scales with speed. In the ideal passage, increasing the speed raises $P_{\mathrm{nonad}}$ and lowers $1-P_{\mathrm{nonad}}$.

## 10.3 Linearizing a complex trajectory {#sec-complex-linearization}

How do we apply LZ to the complex coupling $\Delta_{\mathrm{int}}(t)$ of Chapters 8–9? Let $t_\ast$ be the time when $\Delta_{\mathrm{int}}(t)$ comes closest to the origin.

- **A subscript star $\ast$ and a superscript star $*$ mean different things.** The subscript $\ast$ labels the minimum-gap time $t_\ast$, as in $\Delta_\ast = \Delta_{\mathrm{int}}(t_\ast)$ and $\dot\Delta_\ast = \dot\Delta_{\mathrm{int}}(t_\ast)$. We use the superscript $\Delta^*$ for complex conjugation.

Expand $\Delta_{\mathrm{int}}(t)$ about $t_\ast$ to first order. This replaces a short section of the curve by its tangent.

$$
\Delta_{\mathrm{int}}(t) \simeq \Delta_\ast + \dot\Delta_\ast\,(t - t_\ast).
$$

At a smooth interior minimum with positive gap and nonzero tangent, $\frac{d}{dt}|\Delta_{\mathrm{int}}|^2\big|_{t_\ast} = 2\operatorname{Re}(\Delta_\ast^* \dot\Delta_\ast) = 0$. Thus the radius to $\Delta_\ast$ and the tangent $\dot\Delta_\ast$ meet at $90^\circ$, as in Figure 10.2(a). Rotate the fixed Bloch axes so the tangent becomes $z'$ and the radius becomes $x'$. The linearized $H_v(t)$ takes standard LZ form with the parameters below. A vanishing tangent calls for a different approximation. [2]

$$
\boxed{|\Delta_\perp| = |\Delta_\ast| = \frac{E_{\mathrm{VS,min}}}{2},
\qquad
|\alpha| = 2|\dot\Delta_\ast| = 2 |v_\ast| \left|\partial_X \Delta_{\mathrm{int}}(X_\ast)\right|.}
$$

![**Figure 10.2.** Extracting LZ parameters from the tangent. (a) The radius to $\Delta_\ast$ has length $|\Delta_\perp| = |\Delta_\ast|$ and is perpendicular to $\dot\Delta_\ast$. (b) The 10–20 nm path of Chapter 9 ($T = 2\,\mathrm{ns}$). Both complex axes have energy units ($\mu\mathrm{eV}$). At $\dot\Delta_\ast = -5\,\mu\mathrm{eV/ns}$ the sweep rate is twice the tangent scale, $|\alpha| = 10\,\mu\mathrm{eV/ns}$.](figures/tangent.png){#fig-tangent}

### Where the factor of two comes from

Convert real-space speed into the rate of change of the complex coupling. Then subtract the two diabatic energies.

1. **The complex plane uses energy ($\mu\mathrm{eV}$).** Multiply $v$, in $\mathrm{nm/ns}$, by slope $\partial_X\Delta_{\mathrm{int}}$, in $\mu\mathrm{eV/nm}$, to obtain $\dot\Delta_\ast = v\cdot\partial_X\Delta_{\mathrm{int}}$ in $\mu\mathrm{eV/ns}$. Both $\dot\Delta_\ast$ and $\alpha$ have units $\mu\mathrm{eV/ns}$.
2. **Subtract the slopes.** Traverse the $10\text{--}20\,\mathrm{nm}$ route of Chapter 9 in $T = 2\,\mathrm{ns}$. The speed is $v = 10/2 = 5\,\mathrm{nm/ns}$ and the slope is $-1\,\mu\mathrm{eV/nm}$, so $\dot\Delta_\ast = -5\,\mu\mathrm{eV/ns}$. Let $u=(t-t_\ast)/(1\,\mathrm{ns})$. Then $\Delta_{\mathrm{int}}=(-5u+5i)\,\mu\mathrm{eV}$ and the Hamiltonian is
$$
H_v(t) = \operatorname{Re}\Delta\,\tau_x - \operatorname{Im}\Delta\,\tau_y = (-5u\,\tau_x - 5\,\tau_y)\,\mu\mathrm{eV}.
$$
Relabel the two orthogonal directions as $\sigma'_z = \tau_x$ and $\sigma'_x = -\tau_y$ to recover the standard matrix.
$$
H_v(t) = (-5u\,\sigma'_z + 5\,\sigma'_x)\,\mu\mathrm{eV}
= \begin{pmatrix} -5u & 5 \\ 5 & +5u \end{pmatrix}\,\mu\mathrm{eV}.
$$
The first diagonal slope is $-5\,\mu\mathrm{eV/ns}$ and the second is $+5\,\mu\mathrm{eV/ns}$. The sweep rate $\alpha=\dot\varepsilon$ is the first slope minus the second, which gives $\alpha=-10\,\mu\mathrm{eV/ns}$. Reversing the basis order changes its sign and preserves $|\alpha|$.

## 10.4 Two crossings with opposite speed requirements {#sec-two-danger-zones}

Valley excitation and spin–valley resonance have different target states. Let's use the four product energies to find the resonant pair.

**Example 10.1. Where $|\uparrow,g\rangle$ and $|\downarrow,e\rangle$ cross in the four-level model.**
Take a constant Zeeman splitting $E_Z = 50\,\mu\mathrm{eV}$ (spin energies $\uparrow = +25$ and $\downarrow = -25\,\mu\mathrm{eV}$). The dot moves left to right and the valley splitting drops as $E_{\mathrm{VS}} = 80 \to 50 \to 20\,\mu\mathrm{eV}$. With no spin–valley coupling, add spin $+$ valley energy to get

| Product state | $E_{\mathrm{VS}} = 80\,\mu\mathrm{eV}$ (left) | $E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$ (resonance) | $E_{\mathrm{VS}} = 20\,\mu\mathrm{eV}$ (right) |
|---|---:|---:|---:|
| $\lvert \uparrow, e\rangle$ | $+25 + 40 = +65\,\mu\mathrm{eV}$ | $+25 + 25 = +50\,\mu\mathrm{eV}$ | $+25 + 10 = +35\,\mu\mathrm{eV}$ |
| **$\lvert \uparrow, g\rangle$** | **$+25 - 40 = -15\,\mu\mathrm{eV}$** | **$+25 - 25 = 0\,\mu\mathrm{eV}$** | **$+25 - 10 = +15\,\mu\mathrm{eV}$** |
| **$\lvert \downarrow, e\rangle$** | **$-25 + 40 = +15\,\mu\mathrm{eV}$** | **$-25 + 25 = 0\,\mu\mathrm{eV}$** | **$-25 + 10 = -15\,\mu\mathrm{eV}$** |
| $\lvert \downarrow, g\rangle$ | $-25 - 40 = -65\,\mu\mathrm{eV}$ | $-25 - 25 = -50\,\mu\mathrm{eV}$ | $-25 - 10 = -35\,\mu\mathrm{eV}$ |

The top $|\uparrow,e\rangle$ and bottom $|\downarrow,g\rangle$ stay far apart. Only the middle states $|\uparrow,g\rangle$ and $|\downarrow,e\rangle$ cross, at zero energy when $E_Z = E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$. On the right the energy of $|\uparrow,g\rangle$ rises to $+15\,\mu\mathrm{eV}$. The valley excitation cost $E_{\mathrm{VS}}$ has become small relative to the spin excitation cost $E_Z$.

A nonzero matrix element $M = \langle\uparrow,g|H_{\mathrm{sv}}|\downarrow,e\rangle$ opens an avoided crossing with gap $2|M|$ when the coupling is approximately constant over the crossing. See Figure 10.3(b). Chapters 11–12 explain where $M$ comes from and when it vanishes.

### Which branch should we keep?

For pure valley dynamics, the aim is to stay in the instantaneous ground state. At a spin–valley resonance, the aim here is to keep the original spin and ground-valley product state. Treat the two crossings separately and assume the endpoints are well detuned.

| Comparison | Small $E_{\mathrm{VS}}$: valley excitation | Spin–valley resonance ($E_Z \approx E_{\mathrm{VS}}$) |
|---|---|---|
| Diabatic lines | Fixed bare-valley superpositions | Product states A $= \lvert \uparrow,g\rangle$ and B $= \lvert \downarrow,e\rangle$ |
| Adiabatic $\cup / \cap$ branches | Lower $= \lvert g\rangle$ and upper $= \lvert e\rangle$ | Left $\lvert \uparrow,g\rangle$ evolves to right $\lvert \downarrow,e\rangle$ |
| Desired outcome | Stay on lower branch ($\lvert g\rangle$) $\implies$ adiabatic passage ($1-P_{\mathrm{nonad}}$) | Keep original spin $\lvert \uparrow,g\rangle$ $\implies$ diabatic passage ($P_{\mathrm{nonad}}$) |
| Unwanted outcome | Jump to upper branch ($\lvert e\rangle$) $\implies$ $P_{\mathrm{nonad}}$ | Follow the branch and flip spin ($\lvert \downarrow,e\rangle$) $\implies$ $1-P_{\mathrm{nonad}}$ |
| Minimum gap and sweep rate | $E_{\mathrm{VS,min}} = 2\lvert \Delta_\ast\rvert$, $\lvert \alpha_v\rvert = 2\lvert \dot\Delta_\ast\rvert$ | $2\lvert M\rvert$, $\lvert \alpha_{\mathrm{sv}}\rvert = \left\lvert \frac{d(E_Z - E_{\mathrm{VS}})}{dt}\right\rvert$ |
| Increase speed $v$ | $P_{\mathrm{nonad}}$ rises $\implies$ more valley excitation | $1-P_{\mathrm{nonad}}$ falls $\implies$ fewer spin flips |

\setkeys{Gin}{height=77mm}

![**Figure 10.3.** Two isolated crossings. (a) In the pure-valley model, staying on the lower branch has probability $1-P_{\mathrm{nonad}}$. (b) At the spin–valley resonance, retaining the initial product state has probability $P_{\mathrm{nonad}}$. The gap is enlarged for clarity. (c) Example 10.2 sums the two local errors as a cost, with a minimum near $3.66\,\mathrm{m/s}$.](figures/two-danger-zones.png){#fig-two-danger-zones}

\setkeys{Gin}{height=58mm}


**Example 10.2. Choosing a shuttle speed.**
Write the numerical speed as $u_v=v/(1\,\mathrm{m/s})$. The route crosses a small-gap pocket (i) $|\Delta_\perp| = 2.0\,\mu\mathrm{eV}$ ($E_{\mathrm{VS,min}} = 4.0\,\mu\mathrm{eV}$, $|\partial_X\Delta| = 1.0\,\mu\mathrm{eV/nm} \implies |\alpha_v| = 2u_v\,\mu\mathrm{eV/ns}$) and a spin–valley resonance (ii) $|M| = 0.15\,\mu\mathrm{eV}$ ($2|M| = 0.30\,\mu\mathrm{eV}$, $|\partial_X(E_Z-E_{\mathrm{VS}})| = 2.0\,\mu\mathrm{eV/nm} \implies |\alpha_{\mathrm{sv}}| = 2u_v\,\mu\mathrm{eV/ns}$). Treat them as isolated passages.

- **Slow ($v = 0.5\,\mathrm{m/s}$, $|\alpha| = 1.0\,\mu\mathrm{eV/ns}$):**
  - Valley excitation: $P_{\mathrm{val}} = \exp\!\left(-\frac{2\pi(2.0)^2}{0.6582 \times 1.0}\right) \simeq 2.6\times 10^{-17}$, effectively zero.
  - Spin–valley flip: $P_{\mathrm{sv}} = 1 - \exp\!\left(-\frac{2\pi(0.15)^2}{0.6582 \times 1.0}\right) \simeq 0.193$, or 19.3%.
- **Intermediate ($v = 4.0\,\mathrm{m/s}$, $|\alpha| = 8.0\,\mu\mathrm{eV/ns}$):**
  - Valley excitation: $P_{\mathrm{val}} \simeq 0.0085$ ($0.85\%$).
  - Spin–valley flip: $P_{\mathrm{sv}} \simeq 0.0265$ ($2.65\%$). The sum falls to about $3.5\%$. At the minimum $v \approx 3.66\,\mathrm{m/s}$ it is about $3.4\%$.
- **Fast ($v = 20\,\mathrm{m/s}$, $|\alpha| = 40\,\mu\mathrm{eV/ns}$):**
  - The spin–valley flip drops to $0.54\%$ while valley excitation rises to $38.5\%$.

Use the sum of the two local errors as the cost. With speed $u_v$ it is $C(u_v)=e^{-A/u_v}+1-e^{-B/u_v}$, with $A\simeq19.09$ and $B\simeq0.1074$. Increasing speed raises the valley error and lowers the spin–valley error. Differentiate the sum.

$$
\frac{dC}{du_v}=\frac{Ae^{-A/u_v}-Be^{-B/u_v}}{u_v^2}.
$$

The two derivative terms have equal magnitudes when $Ae^{-A/u_v}=Be^{-B/u_v}$. Solving gives $u_v=(A-B)/\ln(A/B)\simeq3.66$. The sign is $dC/du_v<0$ below that speed and $dC/du_v>0$ above it, so this is a minimum. The errors are about $0.55\%$ and $2.89\%$, with unrounded sum about $3.43\%$.

To obtain the actual failure probability for the entire route, propagate the state and phases from one crossing to the next. Section 10.5 discusses varying the speed with position. [2]

## 10.5 Four limits of the standard LZ formula {#sec-lz-limits}

The formula gives a useful scale. A full shuttle can differ for four reasons.

### 1. Finite start and finish

Apply the standard formula to the $T = 2\,\mathrm{ns}$ route of Section 10.3 ($|\Delta_\perp| = 5\,\mu\mathrm{eV}$, $|\alpha| = 10\,\mu\mathrm{eV/ns}$).

$$
P_{\mathrm{nonad}}^{\mathrm{LZ}}
= \exp\!\left[-\frac{2\pi \times 5^2}{0.6582 \times 10}\right]
\simeq e^{-23.865} \simeq 4.32 \times 10^{-11}.
$$

Integrating the fixed-basis equation over the actual interval $10\text{--}20\,\mathrm{nm}$ ($\Delta_{\mathrm{int}}: +5+5i \to -5+5i\,\mu\mathrm{eV}$) gives $P_e \simeq 5.30 \times 10^{-4}$ in Section 9.5, about $1.23\times10^7$ times the standard result.

At either end, $|\varepsilon|$ equals $10\,\mu\mathrm{eV}$, the minimum gap. Even at the ends the eigenvectors rotate. Starting and stopping a constant-speed segment yields endpoint excitation amplitudes. Their relative phase can give oscillations and cancellation even for slow passages. [4]

Figure 10.4 keeps coupling and rate fixed and varies the endpoints. The wide interval has $|\varepsilon|/(2|\Delta_\perp|)=10$ at its ends, the narrow interval has 2. At $|\alpha|=10\,\mu\mathrm{eV/ns}$ the standard result is $0.02196$, the wide result $0.02200$, and the narrow result $0.03037$. Moving the endpoints farther away brings this case closer to the standard answer.

![**Figure 10.4.** Infinite-time LZ and two finite-time integrations. Both start in the instantaneous ground state and project onto the final instantaneous excited state. The coupling is $|\Delta_\perp|=2\,\mu\mathrm{eV}$. The narrow interval ends at $\operatorname{Re}\Delta=\pm4\,\mu\mathrm{eV}$ and the wide one at $\pm20\,\mu\mathrm{eV}$.](figures/lz-vs-finite.png){#fig-lz-vs-finite}

### 2. More than one crossing: Landau–Zener–Stückelberg interference

A long route can pass several small-$E_{\mathrm{VS}}$ pockets. The first crossing creates two amplitudes. They accumulate different phases before the second crossing and can interfere in the same output. Their relative phase includes dynamical phase between crossings and Stokes phase from the crossings. [1]

Figure 10.5 integrates a model $\Delta_{\mathrm{int}}(s)=[15(4(s-0.5)^2-0.36)+1.5i]\,\mu\mathrm{eV}$ with $s=t/T$. If both single-passage probabilities equal $P_1$ and we average the relative phase, the probability of switching branches once is $2P_1(1-P_1)$. Coherent integration instead gives $0.985$ at $T=2.0\,\mathrm{ns}$ and $0.026$ at $T=2.5\,\mathrm{ns}$.

![**Figure 10.5.** Two-pocket interference. (a) Minima $3.0\,\mu\mathrm{eV}$ at $s=0.2$ and $s=0.8$. (b) Final excitation versus time $T$. Teal dashed: incoherent estimate $2P_1(1-P_1)$. The brown curve shows the coherent result, with peaks and troughs spanning nearly the full probability range from $0$ to $1$.](figures/double-crossing-lzs.png){#fig-double-crossing-lzs}

### 3 and 4. Nonlinear trajectories and additional levels

A single tangent can be inadequate if the relevant section bends sharply or the speed varies. If valley excitation and spin–valley resonance overlap, include all four spin–valley levels. Add orbital states if higher orbitals become appreciably populated.

### Connections to theory and experiment

- **Case 1. Local speed control (Oda, Losert & Kestner, *PRL*, 2026).** The authors connect dynamics at small $E_{\mathrm{VS}}$ to local LZ models and propose adjusting the speed near the critical points to suppress valley excitation and subsequent spin dephasing. [2]
- **Case 2. Spin coherence in a conveyor (Volmer et al., *Nat. Commun.*, 2026).** The experiment measured local valley splitting and the post-shuttle spin signal. Sweeping the field let the authors compare spin–valley resonances with small valley gaps. Figure 3 pairs the splitting and field-dependent resonances with singlet return probabilities. [3]

We supplied the resonance matrix element $M$ as an input. Where does $M$ come from? Can $E_Z = E_{\mathrm{VS}}$ hold with $M = 0$, leaving no spin flip? Chapter 11 derives the coupling and selects the resonant pair from the four levels, then treats the relaxation hot spot of a stationary dot. Chapter 12 puts the dot in motion and works through single-passage flips and double-passage interference.

## Concept Checks

1. At $\Delta_\perp = 0$ the lines cross. An input $A$ gives $P_{\mathrm{nonad}} = 1$. Is the transition $A$ to $B$ certain or absent? Explain.
2. In the linear expansion $\Delta_{\mathrm{int}}(t) \simeq \Delta_\ast + \dot\Delta_\ast (t - t_\ast)$, what do $|\Delta_\perp|$ and $|\alpha|$ describe geometrically? Why is there a factor of two in $|\alpha|$?
3. Which states mix at small $E_{\mathrm{VS}}$ and at spin–valley resonance ($E_Z \approx E_{\mathrm{VS}}$)? Why does increasing $v$ change the two errors in opposite directions?
4. Give four reasons one LZ passage may fail to describe a real Si/SiGe shuttle.

**Answer 1.** The transition $A \to B$ has probability $0\%$. With no coupling between $A$ and $B$ the system follows $A$. State $A$ begins on the lower branch and ends on the upper branch, giving $P_{\mathrm{nonad}} = 1$.

**Answer 2.** $|\Delta_\perp|=|\Delta_\ast|$ is the closest distance from zero to the tangent line. Taking the difference of the diabatic slopes $+|\dot\Delta_\ast|$ and $-|\dot\Delta_\ast|$ gives $|\alpha|=2|\dot\Delta_\ast|$. Its units are $\mu\mathrm{eV/ns}$.

**Answer 3.** At small $E_{\mathrm{VS}}$ the valley eigenstates $|g\rangle \leftrightarrow |e\rangle$ can mix. At the resonance, the product states $|\uparrow,g\rangle \leftrightarrow |\downarrow,e\rangle$ mix. In the first case, keep the lower branch $|g\rangle$, so $P_{\mathrm{nonad}}$ is the error and grows with speed. In the second, keep $|\uparrow,g\rangle$, so $1 - P_{\mathrm{nonad}}$ is the error and falls with speed.

**Answer 4.** Finite endpoints, interference between multiple passages, strong curvature of the complex path, and additional orbital or spin–valley levels.

## Problems

**Problem 1. Four product energies.** The Zeeman splitting is $E_Z = 60\,\mu\mathrm{eV}$, and the valley splitting changes as $E_{\mathrm{VS}} = 90 \to 60 \to 30\,\mu\mathrm{eV}$. Find the energies of $|\uparrow,e\rangle, |\uparrow,g\rangle, |\downarrow,e\rangle, |\downarrow,g\rangle$ at all three positions without spin–valley coupling. Which two cross?

**Problem 2. A speed ceiling from valley excitation.** The minimum gap is $4.0\,\mu\mathrm{eV}$, so $|\Delta_\perp|=2.0\,\mu\mathrm{eV}$, and the spatial slope is $1.0\,\mu\mathrm{eV/nm}$.

**(a)** Find $|\alpha|$ and $P_{\mathrm{nonad}}$ for speeds $v = 2.0\,\mathrm{m/s}$ and $10.0\,\mathrm{m/s}$.

**(b)** Find the largest $v$ in $\mathrm{m/s}$ for a standard LZ excitation of at most $1\%$ ($0.01$).

**Problem 3. A speed floor from spin–valley flips.** At $E_Z = E_{\mathrm{VS}}$, the coupling between $\lvert{\uparrow,g}\rangle$ and $\lvert{\downarrow,e}\rangle$ has magnitude $|M| = 0.20\,\mu\mathrm{eV}$ and the spatial detuning slope is $|\partial_X(E_Z - E_{\mathrm{VS}})| = 2.5\,\mu\mathrm{eV/nm}$.

**(a)** Find the flip error $P_{\mathrm{flip}} = 1 - P_{\mathrm{nonad}}$ for $v = 1.0\,\mathrm{m/s}$ and $10.0\,\mathrm{m/s}$.

**(b)** Find the smallest $v$ in $\mathrm{m/s}$ for an error no greater than $1\%$ ($0.01$). Compare with Problem 2(b). Can one constant speed satisfy both?

**Problem 4. A rotated straight path.** Near $t_\ast = 1\,\mathrm{ns}$ the trajectory is approximated by $\Delta_{\mathrm{int}}(t)=[(3+4i)+(-4+3i)(t-t_\ast)/(1\,\mathrm{ns})]\,\mu\mathrm{eV}$.

**(a)** Verify that $t_\ast = 1\,\mathrm{ns}$ is the closest time to zero using $\operatorname{Re}(\Delta_\ast^*\dot\Delta_\ast) = 0$.

**(b)** Find $|\Delta_\perp|$, the gap $E_{\mathrm{VS,min}}$, sweep rate $|\alpha|$, and probability $P_{\mathrm{nonad}}$.

**Problem 5. Double the speed.** Take the $T = 2\,\mathrm{ns}$ example of Section 10.3 ($|\Delta_\perp| = 5\,\mu\mathrm{eV}$, $|\alpha| = 10\,\mu\mathrm{eV/ns}$, $P_{\mathrm{nonad}} \simeq 4.32\times 10^{-11}$) and double the real-space speed. Find $|\Delta_\perp|$, $|\alpha|$, and $P_{\mathrm{nonad}}'$. Show how the new probability follows from the old one.

**Problem 6. Incoherent and coherent double passages.** In Figure 10.5, take single-passage probability $P_1 = 0.50$.

**(a)** Ignoring the phase between pockets, find $P_{\mathrm{incoh}} = P_1(1 - P_1) + (1 - P_1)P_1$.

**(b)** The two amplitudes have magnitude $\sqrt{P_1(1-P_1)}$ and relative phase $\Phi$, giving $P_{\mathrm{LZS}} = 4 P_1(1-P_1)\cos^2(\Phi/2)$. For $P_1 = 0.50$, find the minimum and maximum as $\Phi$ varies.

~~~{=latex}
\Needspace{55mm}
~~~

### Solutions

**Solution 1.** For each state, add the spin energy $\pm E_Z/2$ to the valley energy $\pm E_{\mathrm{VS}}/2$. All values in the table are in $\mu\mathrm{eV}$.

| $E_{\mathrm{VS}}$ | $\lvert\uparrow,e\rangle$ | $\lvert\uparrow,g\rangle$ | $\lvert\downarrow,e\rangle$ | $\lvert\downarrow,g\rangle$ |
|---:|---:|---:|---:|---:|
| $90$ | $+75$ | $-15$ | $+15$ | $-75$ |
| $60$ | $+60$ | $0$ | $0$ | $-60$ |
| $30$ | $+45$ | $+15$ | $-15$ | $-45$ |

The middle states $|\uparrow,g\rangle$ and $|\downarrow,e\rangle$ cross at $E_{\mathrm{VS}} = E_Z = 60\,\mu\mathrm{eV}$.

**Solution 2.** $|\alpha|=2v|\partial_X\Delta|$. By $1\,\mathrm{m/s}=1\,\mathrm{nm/ns}$, writing $u_v=v/(1\,\mathrm{m/s})$ gives $|\alpha|=2u_v\,\mu\mathrm{eV/ns}$.

**(a)**

- $v = 2.0\,\mathrm{m/s}$ ($|\alpha| = 4.0\,\mu\mathrm{eV/ns}$): $P_{\mathrm{nonad}} = \exp\!\left(-\frac{2\pi \times 4}{0.6582 \times 4.0}\right) = e^{-9.546} \simeq 7.15 \times 10^{-5}$.
- $v = 10.0\,\mathrm{m/s}$ ($|\alpha| = 20.0\,\mu\mathrm{eV/ns}$): $P_{\mathrm{nonad}} = \exp\!\left(-\frac{2\pi \times 4}{0.6582 \times 20.0}\right) = e^{-1.909} \simeq 0.148$ ($14.8\%$).

**(b)** Take the natural logarithm of $P_{\mathrm{nonad}}=\exp[-4\pi/(0.6582u_v)]\le 0.01$ to get $\frac{4\pi}{0.6582u_v}\ge\ln 100$. Hence $u_v\le 4.15$ and speed $v\le 4.15\,\mathrm{m/s}$.

**Solution 3.** $|\alpha_{\mathrm{sv}}|=v|\partial_X(E_Z-E_{\mathrm{VS}})|$. Writing the speed as $u_v=v/(1\,\mathrm{m/s})$ gives $|\alpha_{\mathrm{sv}}|=2.5u_v\,\mu\mathrm{eV/ns}$.
**(a)**

- $v = 1.0\,\mathrm{m/s}$ ($|\alpha_{\mathrm{sv}}| = 2.5\,\mu\mathrm{eV/ns}$): $P_{\mathrm{flip}}=1-e^{-0.1527}\simeq0.142$ ($14.2\%$).
- $v = 10.0\,\mathrm{m/s}$ ($|\alpha_{\mathrm{sv}}| = 25.0\,\mu\mathrm{eV/ns}$): $P_{\mathrm{flip}} = 1 - e^{-0.01527} \simeq 0.0152$ ($1.52\%$).

**(b)** $1 - e^{-x} \le 0.01 \implies x \le -\ln(0.99) \simeq 0.01005$. Therefore
$$
v \ge \frac{2\pi(0.20)^2}{0.6582 \times 2.5 \times 0.01005} \simeq 15.2\,\mathrm{m/s}.
$$
Problem 2(b) requires $v \le 4.15\,\mathrm{m/s}$ and Problem 3(b) requires $v \ge 15.2\,\mathrm{m/s}$. No constant speed takes both errors below $1\%$ in this example. A speed profile can treat the two positions differently.

**Solution 4.**

**(a)** $\Delta_\ast = (3+4i)\,\mu\mathrm{eV}$ and $\dot\Delta_\ast = (-4+3i)\,\mu\mathrm{eV/ns}$. Their complex product gives
$$
\Delta_\ast^* \dot\Delta_\ast = (3-4i)(-4+3i)\,\frac{(\mu\mathrm{eV})^2}{\mathrm{ns}} = 25i\,\frac{(\mu\mathrm{eV})^2}{\mathrm{ns}},\qquad \operatorname{Re}(\Delta_\ast^* \dot\Delta_\ast)=0.
$$
Thus $t_\ast = 1\,\mathrm{ns}$ is the time of closest approach.

**(b)** $|\Delta_\perp| = |\Delta_\ast| = \sqrt{3^2 + 4^2} = 5\,\mu\mathrm{eV}$ ($E_{\mathrm{VS,min}} = 10\,\mu\mathrm{eV}$). Since $|\dot\Delta_\ast| = \sqrt{(-4)^2 + 3^2} = 5\,\mu\mathrm{eV/ns}$, $|\alpha| = 2|\dot\Delta_\ast| = 10\,\mu\mathrm{eV/ns}$. The result $P_{\mathrm{nonad}} = \exp\!\left(-\frac{2\pi \times 25}{0.6582 \times 10}\right) \simeq 4.32 \times 10^{-11}$ matches the infinite-time result in Section 10.5 for the route introduced in Section 10.3. A common rotation of the complex trajectory preserves the transition probability.

~~~{=latex}
\Needspace{43mm}
~~~

**Solution 5.** The closest distance $|\Delta_\perp| = 5\,\mu\mathrm{eV}$ is unchanged. Doubling the speed doubles $|\alpha|$ from $10$ to $20\,\mu\mathrm{eV/ns}$. The exponent is halved.
$$
P_{\mathrm{nonad}}' = \exp\!\left(-\frac{1}{2}\cdot\frac{2\pi|\Delta_\perp|^2}{\hbar|\alpha|}\right) = \sqrt{P_{\mathrm{nonad}}} = \sqrt{4.32\times 10^{-11}} \simeq 6.57 \times 10^{-6}.
$$
The standard probability increases by a factor of about 150,000. The finite route still calls for the integration of Chapter 9.

**Solution 6.**

**(a)** $P_{\mathrm{incoh}} = 2(0.50)(0.50) = 0.50$ ($50\%$).

**(b)** From $4 P_1(1 - P_1) = 4(0.50)(0.50) = 1.00$, $P_{\mathrm{LZS}} = \cos^2(\Phi/2)$. As $\Phi$ varies the result ranges from $0$ ($\Phi = \pi$, complete cancellation) to $1$ ($\Phi = 0$, fully constructive interference).

### References

1. S. N. Shevchenko, S. Ashhab, and F. Nori, *Physics Reports* **492**, 1–30 (2010). Landau–Zener–Stückelberg interferometry. [DOI](https://doi.org/10.1016/j.physrep.2010.03.002)
2. Y. Oda, M. P. Losert, and J. P. Kestner, *Physical Review Letters* **136**, 020802 (2026). Local LZ dynamics and speed-profile control. [DOI](https://doi.org/10.1103/s624-dvvs)
3. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Discriminating low valley gaps and spin–valley resonances. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
4. N. V. Vitanov and B. M. Garraway, *Physical Review A* **53**, 4288–4304 (1996). Finite-time Landau–Zener transitions. [DOI](https://doi.org/10.1103/PhysRevA.53.4288)
