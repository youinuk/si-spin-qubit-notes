---
title: "Spin–Valley Avoided Crossings Along a Shuttle Path"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Chapter 12"
---

# Chapter 12. Spin–Valley Avoided Crossings Along a Shuttle Path

Move a dot with Zeeman splitting $E_Z = 30\,\mu\mathrm{eV}$ through a small-gap pocket $E_{\mathrm{VS}}: 70 \to 5 \to 70\,\mu\mathrm{eV}$ in an alloy-disorder landscape. At both ends $E_{\mathrm{VS}} > E_Z$, while in the middle $E_{\mathrm{VS}} < E_Z$. Along a continuous path the two splittings must match at least once on the way in and once on the way out.

Suppose the first resonance flips both spin and valley. Will the second one undo it? Chapter 10 suggested that speed can protect the spin in a single passage. Does a small speed increase also help for *two* passages? We need the resonance locations, the splitting of amplitudes at each crossing, and the phase they accumulate in between.

## 12.1 Finding resonances on a splitting map {#sec-resonance-locations}

Use positive Zeeman and valley splittings $E_Z(X)$ and $E_{\mathrm{VS}}(X)$. Name the middle product states $|A\rangle = |\uparrow, g\rangle$ (higher spin, ground valley) and $|B\rangle = |\downarrow, e\rangle$ (lower spin, excited valley). The uncoupled energies and detuning $\delta$ are

$$
E_A(X) = +\frac{E_Z(X) - E_{\mathrm{VS}}(X)}{2} = +\frac{\delta(X)}{2},
\qquad
E_B(X) = -\frac{\delta(X)}{2},
\qquad
\delta(X) = E_Z(X) - E_{\mathrm{VS}}(X).
$$

- **Start ($E_{\mathrm{VS}} = 70\,\mu\mathrm{eV}$, $E_Z = 30\,\mu\mathrm{eV}$).** With $\delta = -40\,\mu\mathrm{eV}$, the energies are $E_A = -20\,\mu\mathrm{eV}$ and $E_B = +20\,\mu\mathrm{eV}$. The lower state is $|A\rangle = |\uparrow, g\rangle$.
- **Pocket center ($E_{\mathrm{VS}} = 5\,\mu\mathrm{eV}$, $E_Z = 30\,\mu\mathrm{eV}$).** Now $\delta = +25\,\mu\mathrm{eV}$, with $E_A = +12.5\,\mu\mathrm{eV}$ and $E_B = -12.5\,\mu\mathrm{eV}$. The order has reversed.
- **Outer states.** The energies of $|\uparrow, e\rangle$ and $|\downarrow, g\rangle$ are $\pm(E_Z + E_{\mathrm{VS}})/2$. At resonance they are separated from the middle pair by $\pm30\,\mu\mathrm{eV}$. At the center the nearest separation falls to $5\,\mu\mathrm{eV}$, so also check the couplings to the outer states.

**Sign changes and tangential resonances.** If $\delta < 0$ at both ends and $\delta > 0$ inside, continuity of $\delta(X)$ gives at least one zero on each side. In a device, the micromagnet can make $E_Z(X)$ depend on position. Plot $\delta(X) = E_Z(X) - E_{\mathrm{VS}}(X)$ and find its zeros. If $E_Z$ just touches the pocket minimum ($\delta(X) = 0$), the sign does not change. A sign-change search can miss that tangential resonance.

**Example 12.1. The two resonance positions.** The dot center $X$ moves from $-L$ to $+L$ ($L = 50\,\mathrm{nm}$). Take the model

$$
E_{\mathrm{VS}}(X) = \left[5 + 65\left(\frac{X}{L}\right)^2\right]\,\mu\mathrm{eV},
\qquad
E_Z(X) = 30\,\mu\mathrm{eV}.
$$

The resonance condition $\delta(X) = 0$, or $5 + 65(X/L)^2 = 30$, gives $(X/L)^2 = 25/65 = 5/13$. The positions are

$$
X_\pm = \pm L\sqrt{\frac{25}{65}} = \pm 50\sqrt{\frac{5}{13}} \simeq \pm 31.01\,\mathrm{nm}.
$$

The left ($X < 0$) and right ($X > 0$) slopes are monotonic, so there are two **flank crossings**, $X_- \simeq -31.0\,\mathrm{nm}$ and $X_+ \simeq +31.0\,\mathrm{nm}$.

![**Figure 12.1.** Model pocket of Example 12.1 ($L = 50\,\mathrm{nm}$, $E_Z = 30\,\mu\mathrm{eV}$, $|M| = 0.20\,\mu\mathrm{eV}$). (a) Resonance occurs at $X_\pm \simeq \pm 31.0\,\mathrm{nm}$ on either side of the shaded region where $E_{\mathrm{VS}}(X)$ drops below $E_Z$. (b) Gray lines are outer product states. Without coupling the middle pair $A, B$ crosses twice. (c) Near $X_+ \simeq 31.0\,\mathrm{nm}$, transverse coupling $M$ opens gap $2|M| = 0.40\,\mu\mathrm{eV}$.](figures/resonance-map.png){#fig-resonance-map}


## 12.2 Reducing four levels to two in a moving basis {#sec-resonant-block}

As in Section 11.4, if coupling to $|\uparrow, e\rangle, |\downarrow, g\rangle$ is weak, keep the pair $\{|A\rangle, |B\rangle\} = \{|\uparrow, g\rangle, |\downarrow, e\rangle\}$ and use the effective $2\times 2$ Hamiltonian $H_{\mathrm{res}}(X)$.

$$
H_{\mathrm{res}}(X) =
\begin{pmatrix}
+\delta_{\mathrm{eff}}(X)/2 & M(X)\\
M^*(X) & -\delta_{\mathrm{eff}}(X)/2
\end{pmatrix},
\qquad
G(X) = \sqrt{\delta_{\mathrm{eff}}(X)^2 + 4|M(X)|^2}.
$$

- **Effective detuning $\delta_{\mathrm{eff}}(X)$.** Include diagonal shifts $w_{22}, w_{33}$ and virtual corrections from outer states in $\delta_{\mathrm{eff}} = (E_Z - E_{\mathrm{VS}}) + (w_{22} - w_{33}) + \cdots$. In the examples the shifts are zero, so $\delta_{\mathrm{eff}} = \delta$.
- **Resonant coupling $M(X) = \langle A|H_{\mathrm{sv}}^{\mathrm{proj}}|B\rangle$.** If $M\ne0$, at $\delta_{\mathrm{eff}} = 0$ both eigenstates have equal $A, B$ weights of $1/2$ and the gap is $2|M|$. If $M = 0$, this block has a true crossing and causes no flip-flop.

### When does the $2\times 2$ reduction work for a moving dot?

A stationary spectrum and a shuttle require different checks. To propagate with $H_{\mathrm{res}}(X(t))$, follow Chapter 9. If the valley eigenstates $\{|e(X)\rangle, |g(X)\rangle\}$ and the spin axis change with $X$, the full unitary $U(X)$ gives the moving-frame generator $U^\dagger H U - i\hbar U^\dagger \dot U$.

- A rapid change in valley phase $\phi_v(X)$ can drive the pure valley excitation $|g\rangle \leftrightarrow |e\rangle$ of Chapter 9. A rapid tilt of the spin axis can also involve the outer states $|\uparrow, e\rangle, |\downarrow, g\rangle$. Then the $2\times 2$ block alone is inadequate. Chapter 14 propagates all four states in a fixed basis.
- Choosing phases locally to make $M(X) = |M(X)|e^{i\theta_M(X)}$ real adds the derivative $\dot\theta_M$ to the basis-change term.
- For the examples, hold the spin and valley bases fixed and $M$ real and constant ($0.20\,\mu\mathrm{eV}$). Then integrate $H_{\mathrm{res}}(X(t))$ to isolate the crossing.

## 12.3 One passage: how much spin and valley flip? {#sec-single-passage}

Near a resonance at $X_c$, linearize to $\delta(t) \simeq \alpha(t - t_c)$. The chain rule gives the time sweep rate, with $v = dX/dt$ and $1\,\mathrm{m/s} = 1\,\mathrm{nm/ns}$.

$$
\alpha = \left.\frac{d\delta}{dt}\right|_{X_c} = v\,\left.\frac{\partial\delta}{\partial X}\right|_{X_c}.
$$

When endpoints are far detuned and $M$ is nearly constant, the Landau–Zener formula from Section 10.2 gives two outcomes for input $|A\rangle = |\uparrow, g\rangle$.

$$
\boxed{
p = \exp\!\left[-\frac{2\pi|M|^2}{\hbar|\alpha|}\right],
\qquad
P_{\mathrm{flip}} = 1 - p .
}
$$

- **Diabatic survival $p$.** Cross and retain product state $|A\rangle = |\uparrow, g\rangle$, preserving the spin.
- **Adiabatic flip-flop $P_{\mathrm{flip}} = 1 - p$.** Follow the lower energy branch and emerge in $|B\rangle = |\downarrow, e\rangle$. Both spin and valley change.

**Example 12.2. Sweep rates and single-passage probabilities.**
Differentiate $\delta(X) = 25 - 65(X/L)^2\,\mu\mathrm{eV}$ ($L = 50\,\mathrm{nm}$) of Example 12.1:

$$
\frac{\partial\delta}{\partial X} = -\frac{130\,X}{L^2}\,\mu\mathrm{eV}
= -0.052\,X\;(\mu\mathrm{eV/nm},\; X\text{ in nm}).
$$

- The slopes are $+1.612\,\mu\mathrm{eV/nm}$ at the left ($X_- \simeq -31.01\,\mathrm{nm}$) and $-1.612\,\mu\mathrm{eV/nm}$ at the right ($X_+ \simeq +31.01\,\mathrm{nm}$). Their signs are opposite and their magnitudes equal.
- With $|M| = 0.20\,\mu\mathrm{eV}$ and $\hbar = 0.6582\,\mu\mathrm{eV\cdot ns}$, compute $p$ and $P_{\mathrm{flip}}$ versus speed $v$. The 50:50 beam-splitter condition $p = 1/2$ occurs at $v_{1/2} = \frac{2\pi|M|^2}{\hbar|\partial_X\delta|\ln 2} \simeq 0.342\,\mathrm{m/s}$.

| Speed $v$ | Sweep rate $|\alpha|$ | Survival $p$ | Flip-flop $P_{\mathrm{flip}} = 1-p$ | Regime |
|----------:|------------:|----------:|--------------:|------------------|
| $0.10\,\mathrm{m/s}$ | $0.161\,\mu\mathrm{eV/ns}$ | $0.094$ ($9.4\%$) | $0.906$ ($90.6\%$) | Adiabatic following |
| $0.342\,\mathrm{m/s}$ | $0.551\,\mu\mathrm{eV/ns}$ | $0.500$ ($50.0\%$) | $0.500$ ($50.0\%$) | Equal splitting |
| $1.00\,\mathrm{m/s}$ | $1.612\,\mu\mathrm{eV/ns}$ | $0.789$ ($78.9\%$) | $0.211$ ($21.1\%$) | Small flip-flop probability |
| $5.00\,\mathrm{m/s}$ | $8.062\,\mu\mathrm{eV/ns}$ | $0.954$ ($95.4\%$) | $0.046$ ($4.6\%$) | Diabatic passage |


## 12.4 Two passages form a spin–valley interferometer {#sec-double-passage}

Cross the whole pocket ($X = -50\,\mathrm{nm} \to +50\,\mathrm{nm}$), passing $X_-$ and then $X_+$. Start with the two limits.

- **Very slow ($p \to 0$, adiabatic).** Flip from $A$ to $B$ at the first crossing and back from $B$ to $A$ at the second. The final state is $A$ ($A \to B \to A$).
- **Very fast ($p \to 1$, diabatic).** Pass through both and remain in $A$ throughout ($A \to A \to A$).

Both limits return $A$, but by different routes. At intermediate speeds ($0 < p < 1$), the first crossing splits the amplitudes and the second recombines them, like a Mach–Zehnder interferometer in Figure 12.2(a).

There are two ways to end in the unwanted state $|B\rangle = |\downarrow, e\rangle$.

| Paths ending in $B$ | First crossing ($X_-$) | Second crossing ($X_+$) | Weight |
|---|---|---|---|
| Path 1: $A \to A \to B$ | Survive ($p_1$) | Flip ($1-p_2$) | $p_1(1 - p_2)$ |
| Path 2: $A \to B \to B$ | Flip ($1-p_1$) | Survive ($p_2$) | $(1 - p_1)p_2$ |

Call the amplitudes $a_1, a_2$. The incoherent sum would be $|a_1|^2 + |a_2|^2$. The coherent probability is $|a_1 + a_2|^2$. Define $\Phi = \arg a_1 - \arg a_2$ as their relative phase, including the Stokes phases at the crossings. Then [1]

$$
\boxed{
P_B = p_1(1 - p_2) + (1 - p_1)p_2
+ 2\sqrt{p_1 p_2 (1 - p_1)(1 - p_2)}\,\cos\Phi .
}
$$

**Symmetric crossings.** Set $p_1=p_2=p$. Some references shift the phase origin by $\pi$ and use $\sin^2$ instead.
$$
P_B = 4p(1 - p)\cos^2\!\left(\frac{\Phi}{2}\right).
$$

**Phase averaging.** If shot-to-shot noise makes $\Phi$ uniform, $\langle\cos\Phi\rangle = 0$. The interference term averages out, leaving $P_B^{\mathrm{avg}} = p_1(1-p_2) + (1-p_1)p_2$ (or $2p(1-p)$ for symmetric crossings).

**Dynamical phase.** Between $X_-$ and $X_+$, the gap is $G(X)$. Moving right with speed $v(X) > 0$ accumulates a relative dynamical phase given by the time integral of the gap divided by the reduced Planck constant.
$$
\Phi_{\mathrm{dyn}} = \frac{1}{\hbar}\int_{t_-}^{t_+} G(X(t))\,dt
= \frac{1}{\hbar}\int_{X_-}^{X_+} \frac{G(X)}{v(X)}\,dX .
$$

![**Figure 12.2.** (a) Two crossings $X_-, X_+$ form the interferometer. Paths $A\to A\to B$ and $A\to B\to B$ accumulate phase $\Phi$ and recombine. (b) Final flip probability $P_B$ versus $\Phi$. The symmetric 50:50 case ($p_1=p_2=0.5$, solid teal) spans $0$ to $1$. An asymmetric case ($p_1=0.8, p_2=0.5$, dash-dotted brown) spans $0.10$ to $0.90$.](figures/two-paths.png){#fig-two-paths}

### How sensitive is it to speed?

Back to our opening question. How large is the phase $\Phi_{\mathrm{dyn}}$ between the crossings of Example 12.1?

**Example 12.3. Computing $\Phi_{\mathrm{dyn}}$ across the pocket.**
Since $|M| = 0.20\,\mu\mathrm{eV}$ is small compared with the central gap $25\,\mu\mathrm{eV}$, approximate by $G(X) \approx \delta(X) = 25 - 65(X/L)^2\,\mu\mathrm{eV}$ and integrate using $65(X_+/L)^2 = 25$.

$$
\int_{-X_+}^{X_+} \delta(X)\,dX
= 2\left[25 X - \frac{65}{3 L^2}X^3\right]_0^{X_+}
= 2 X_+\left(25 - \frac{25}{3}\right)
= \frac{100}{3}\,X_+
\simeq 1033.6\,\mu\mathrm{eV\cdot nm}.
$$

Exact numerical integration of $\int G(X)\,dX$ gives $1034.3\,\mu\mathrm{eV\cdot nm}$, a difference of less than $0.07\%$. At constant speed we get

- **$v = 1.00\,\mathrm{m/s}$:** $\Phi_{\mathrm{dyn}} \simeq \frac{1034.3}{0.6582 \times 1.00} \simeq 1571\,\mathrm{rad} \approx 250$ cycles.
- **$v = 0.342\,\mathrm{m/s}$:** $\Phi_{\mathrm{dyn}} \simeq 4595\,\mathrm{rad} \approx 731$ cycles.

At $v = 1.00\,\mathrm{m/s}$ the phase winds about 250 times, so a speed change of just $0.4\%$ ($0.004\,\mathrm{m/s}$) changes $\Phi_{\mathrm{dyn}}$ by about one cycle ($2\pi$). Figure 12.3(b) integrates the two-level equation over the finite interval.

- **One coherent trajectory.** Increasing the speed from $0.993\,\mathrm{m/s}$ to $0.995\,\mathrm{m/s}$, a change of $0.2\%$, raises $P_B$ from about $0.024$ to $0.648$. The outcome can get worse.
- **Envelope and noise averages.** Over a wide range, the phase average $2p(1-p)$ and constructive envelope $4p(1-p)$ drop as speed rises well above $v_{1/2} \simeq 0.34\,\mathrm{m/s}$ ($v \gg 1\,\mathrm{m/s}$). If noise spreads the phase broadly but leaves the individual crossing probabilities nearly unchanged, the average approaches $2p(1-p)$.

![**Figure 12.3.** Final flip probability $P_B$ across the full pocket $-50 \to +50\,\mathrm{nm}$. (a) The envelope peaks at $v_{1/2} \approx 0.34\,\mathrm{m/s}$ and tends to zero for slow ($A\to B\to A$) and fast ($A\to A\to A$) passages. (b) Finite-time integration within $0.8\%$ of $v = 1.00\,\mathrm{m/s}$. Near $1.00\,\mathrm{m/s}$ the dynamical phase spans about $250$ cycles, so a speed change of $0.004\,\mathrm{m/s}$ moves $P_B$ through about one fringe. The teal curve approaches the local-LZ upper bound $4p(1-p)\simeq0.67$.](figures/velocity-sweep-double.png){#fig-velocity-sweep-double}


## 12.5 A pause between crossings changes the outcome {#sec-hold-time}

Keep the crossing speed fixed at $v = 0.342\,\mathrm{m/s}$ ($p = 1/2$) and vary only the hold time $\tau_h$ at $X = 0$.

After the first crossing, the amplitudes occupy branches close to $A$ and $B$ in roughly equal proportions. At $X = 0$ the gap is constant at $G(0) = \sqrt{25^2 + 4(0.20)^2} \simeq 25.003\,\mu\mathrm{eV}$. A hold $\tau_h$ adds phase $\Delta\Phi_{\mathrm{hold}} = G(0)\,\tau_h / \hbar$. The period for one full turn ($2\pi$) is

$$
T_\Phi = \frac{2\pi\hbar}{G(0)} \simeq \frac{2\pi \times 0.6582}{25.003} \simeq 0.1654\,\mathrm{ns}.
$$

An extra $0.0827\,\mathrm{ns}$ ($82.7\,\mathrm{ps}$) shifts the phase by $\pi$ and exchanges constructive ($P_B \approx 1$, nearly complete flip) and destructive ($P_B \approx 0$, nearly complete recovery) interference. Figure 12.4(b) follows $|c_B(X)|^2$ at hold times $\tau_{\max} \approx 0.015\,\mathrm{ns}$ and $\tau_{\min} \approx 0.097\,\mathrm{ns}$. The curves match through the first crossing and before the hold. After the second crossing they finish at $P_B\simeq1$ and $P_B\simeq0$.

![**Figure 12.4.** Finite-time calculation with speed $v = 0.342\,\mathrm{m/s}$ and a wait $\tau_h$ at $X=0$. (a) $P_B(\tau_h)$ oscillates with period $T_\Phi \simeq 0.1654\,\mathrm{ns}$. The values are $P_B \simeq 0.9255$ at zero (black dot), $1.00$ at $\tau_{\max} \simeq 0.015\,\mathrm{ns}$, and $0.00$ at $\tau_{\min} \simeq 0.097\,\mathrm{ns}$. (b) Population $|c_B(X)|^2$ versus $X$ for constructive ($\tau_{\max}$, brown) and destructive ($\tau_{\min}$, dashed teal) interference. The populations remain similar until the second crossing.](figures/hold-fringes.png){#fig-hold-fringes}

## 12.6 What does a resonance look like in an experiment? {#sec-resonance-experiment}

Keep three signals separate: the stationary hot spot (Chapter 11), the coherent shuttle flip-flop (this chapter), and the loss of detected spin coherence (Chapter 13).

| Effect | Mechanism | What changes | Example |
|--------------------|-----------------------|----------------------------|-----------------|
| **Stationary relaxation hot spot** | Mixing by $M$ $+$ dissipation to phonons or electrical noise | Energy relaxation ($|\uparrow,g\rangle \to |\downarrow,g\rangle$, shorter $T_1$) | Yang et al., *Nat. Commun.* (2013) [3] |
| **Flip-flop in transit** | Coherent evolution through an avoided crossing | Unitary conversion ($|\uparrow,g\rangle \leftrightarrow |\downarrow,e\rangle$, interference for two passages) | Sections 12.3–12.5 [1] |
| **Loss of spin coherence** | Flip-flop, valley excitation $+$ valley-dependent $g$ factor, relaxation or noise | Lower contrast in a spin readout such as singlet return | Volmer et al., *Nat. Commun.* (2026) [2] |

### Reading Volmer et al. (*Nature Communications*, 2026, Fig. 3)

The team compared a spatial $E_{\mathrm{VS}}$ map with singlet–triplet readout following conveyor shuttling. [2]

- **Resonance.** At field $B = 0.1\,\mathrm{T}$ the Zeeman splitting is $E_Z = g\mu_B B \simeq 2 \times 57.88 \times 0.1 \simeq 11.6\,\mu\mathrm{eV}$. In Fig. 3(g), the singlet–triplet signal weakens at the first resonance (near $230\,\mathrm{nm}$ in the map).
- **Slope and simulation.** To simulate Fig. 3(f) at $B=0.3\,\mathrm{T}$, they used the slope $|\partial_X E_{\mathrm{VS}}|\approx3\,\mu\mathrm{eV/nm}$ from the map and an assumed off-diagonal coupling $\Delta_{\mathrm{sv}}\lesssim300\,\mathrm{neV}$. Their $\Delta_{\mathrm{sv}}$ corresponds to our $|M|$ (Section 13.6).
- **Read Figure 12.5.** Using a detuning slope of $3\,\mu\mathrm{eV/nm}$, the curves show $P_{\mathrm{flip}}$ versus speed for three choices of $|M|$. At $|M| = 300\,\mathrm{neV}$ and $v = 1\,\mathrm{m/s}$, $P_{\mathrm{flip}} \simeq 24.9\%$. Keeping it below $1\%$ requires $v \gtrsim 28.5\,\mathrm{m/s}$. With $|M| = 100\,\mathrm{neV}$, one third of the original coupling, the same target keeps $|M|^2/v$ constant. The required speed is one ninth as large ($v \gtrsim 3.2\,\mathrm{m/s}$). These speed estimates are calculations for assumed couplings.

![**Figure 12.5.** Single-passage flip probability $P_{\mathrm{flip}}(v)$ versus shuttle speed $v$ for three couplings $|M|$, using the estimate $|\partial_X\delta| \approx 3\,\mu\mathrm{eV/nm}$. For $|M| = 300\,\mathrm{neV}$ (brown), an error below $1\%$ requires $v \approx 28.5\,\mathrm{m/s}$. At one third of that coupling, $100\,\mathrm{neV}$ (navy dash-dotted), the $|M|^2$ dependence gives about $3.2\,\mathrm{m/s}$ for an error below $1\%$.](figures/volmer-resonance-estimate.png){#fig-volmer-resonance-estimate}

> The $E_{\mathrm{VS}}$ map locates possible resonances and their slopes. The readout includes preparation, motion, and measurement. Linking them needs coupling $M(X)$, phase $\Phi$, valley-dependent Zeeman splitting, relaxation, and charge noise.

Chapter 13 asks how one final state can give different excitation, flip, coherence, and process-fidelity numbers. Chapter 14 combines the projections and resonance physics into a four-level forward simulation with five validation steps.


## Concept Checks

1. In Example 12.1 ($E_{\mathrm{VS}}: 70 \to 5 \to 70\,\mu\mathrm{eV}$, $E_Z = 30\,\mu\mathrm{eV}$), where is the minimum splitting and where are the spin–valley resonances? Do they coincide?
2. Both slow ($p \to 0$) and fast ($p \to 1$) shuttles finish in $A = |\uparrow, g\rangle$. What is different in the middle?
3. Increasing $v$ by $0.2\%$ raised $P_B$ from about $0.024$ to $0.648$. Does that contradict the decrease of single-passage $P_{\mathrm{flip}}$ with speed?
4. Compare the stationary relaxation hot spot with the coherent conveyor flip-flop.

**Answer 1.** The minimum lies at $X = 0$ ($E_{\mathrm{VS}} = 5\,\mu\mathrm{eV}$). Resonances satisfy $E_{\mathrm{VS}} = E_Z = 30\,\mu\mathrm{eV}$ at the two flanks $X_\pm \simeq \pm 31.0\,\mathrm{nm}$. They are distinct positions.

**Answer 2.** A slow passage ($p \to 0$) flips from $A$ to $B$, crosses the pocket in $B$, and flips back from $B$ to $A$ ($A \to B \to A$). A fast passage ($p \to 1$) stays in $A$ ($A \to A \to A$). Occupying $B$ in the middle exposes the slow passage to valley relaxation or a valley-dependent $\Delta g$ phase.

**Answer 3.** No. In the fast regime the single-passage flip probability $P_{\mathrm{flip}} = 1-p$ and the double-passage envelope $4p(1-p)$ decline with speed. Around $v = 1\,\mathrm{m/s}$, the dynamical phase $\Phi_{\mathrm{dyn}} \propto 1/v$ winds through about $250$ cycles. A small change in speed can shift the relative phase by about $\pi$ and swing $\cos\Phi$ from $-1$ (destructive interference) to $+1$ (constructive interference).

**Answer 4.** The hot spot releases energy into the environment and relaxes to $|\downarrow, g\rangle$ (a decrease in $T_1$ lifetime). The shuttle flip-flop is unitary evolution under $H_{\mathrm{res}}(t)$ between $|\uparrow, g\rangle$ and $|\downarrow, e\rangle$ and can produce interference on double passage.

## Problems

**Problem 1. Zeeman gradient and unequal resonance positions.** Over the valley pocket $E_{\mathrm{VS}}(X) = [5 + 65(X/L)^2]\,\mu\mathrm{eV}$ ($L = 50\,\mathrm{nm}$), let the Zeeman splitting rise linearly as $E_Z(X) = [30 + 10(X/L)]\,\mu\mathrm{eV}$.
(a) Find $X_-$ and $X_+$. Which is closer to $X=0$ and why?
(b) Find the local slope $\partial_X \delta|_{X_\pm}$ at each.

**Problem 2. Asymmetric double passage.** Let the survival probabilities be $p_1 = 0.80$ and $p_2 = 0.50$.
(a) Find the weights of $A\to A\to B$ and $A\to B\to B$.
(b) For fixed $\Phi$, find the upper and lower limits of $P_B$ and visibility $\mathcal V = (P_{B,\max} - P_{B,\min}) / (P_{B,\max} + P_{B,\min})$.
(c) If $\Phi$ is uniform over shots, find the mean $\bar P_B$.

**Problem 3. Change the hold time.** In the setting of Figure 12.4 ($v = 0.342\,\mathrm{m/s}$, $p_1 = p_2 = 1/2$, $G(0) \simeq 25.003\,\mu\mathrm{eV}$), begin at constructive interference ($\Phi = 0$, $P_B = 1$) and increase the wait by $\Delta\tau_h = 0.040\,\mathrm{ns}$.
(a) Find the change in $\Phi$ in radians and degrees.
(b) Use $4p(1-p)\cos^2(\Phi/2)$ to find the new $P_B$.

**Problem 4. A single-pass speed requirement.** Use the Volmer slope $|\partial_X\delta| = 3.0\,\mu\mathrm{eV/nm}$ and assume $|M| = 300\,\mathrm{neV}$ ($0.30\,\mu\mathrm{eV}$).
(a) Find $P_{\mathrm{flip}}$ at $v = 1.0, 5.0, 20.0\,\mathrm{m/s}$.
(b) Find the minimum $v_{\min}$ for error at most $1\%$ ($0.01$).

**Problem 5. Phase and speed sensitivity.** Use the integral $\int_{-X_+}^{X_+} G(X)\,dX \simeq 1034.3\,\mu\mathrm{eV\cdot nm}$ from Example 12.3.
(a) At $v = 2.00\,\mathrm{m/s}$, find $\Phi_{\mathrm{dyn}}$ in radians and cycles.
(b) Near $v = 2.00\,\mathrm{m/s}$, change $\Phi_{\mathrm{dyn}}$ by half a cycle ($\pi$). How much must $v$ change, in $\mathrm{m/s}$ and $\%$? Use $\Delta\Phi_{\mathrm{dyn}} \approx \Phi_{\mathrm{dyn}} |\Delta v / v|$.

**Problem 6. How many resonances?** In pocket $E_{\mathrm{VS}}(X) = [5 + 65(X/L)^2]\,\mu\mathrm{eV}$, lower $E_Z$ to (a) $30\,\mu\mathrm{eV}$, (b) $5\,\mu\mathrm{eV}$, and (c) $3\,\mu\mathrm{eV}$. Find the number and positions of the resonances. Explain why the linear formula $p = \exp[-2\pi|M|^2/(\hbar|\alpha|)]$ fails at $E_Z = 5\,\mu\mathrm{eV}$ in (b).


### Solutions

**Solution 1.**

(a) Use dimensionless position $y = X/L$ to get $30 + 10y = 5 + 65y^2 \implies 65y^2 - 10y - 25 = 0$. Apply the quadratic formula:
$$
y = \frac{10 \pm \sqrt{10^2 + 4(65)(25)}}{130} = \frac{10 \pm \sqrt{6600}}{130} \simeq \frac{10 \pm 81.24}{130}.
$$
The roots are $y_- \simeq -0.5480$ and $y_+ \simeq +0.7018$. Multiply by $L = 50\,\mathrm{nm}$ to get $X_- \simeq -27.4\,\mathrm{nm}$ and $X_+ \simeq +35.1\,\mathrm{nm}$. Because $E_Z$ is lower on the left, the descending $E_{\mathrm{VS}}$ must go lower before meeting it. Therefore $X_-$ is closer to the center.

(b) Differentiate $\delta(X) = [25 + 10(X/L) - 65(X/L)^2]\,\mu\mathrm{eV}$ to obtain $\partial_X\delta = \frac{10}{L} - \frac{130 X}{L^2} = 0.20 - 0.052\,X$ ($\mu\mathrm{eV/nm}$). Evaluate at the roots:

- $X_- = -27.40\,\mathrm{nm}$: $\partial_X\delta = 0.20 - 0.052(-27.40) \simeq +1.625\,\mu\mathrm{eV/nm}$.
- $X_+ = +35.09\,\mathrm{nm}$: $\partial_X\delta = 0.20 - 0.052(+35.09) \simeq -1.625\,\mu\mathrm{eV/nm}$.

The quadratic $a(X/L)^2+b(X/L)+c$ in $X/L$ has slopes of magnitude $\sqrt{b^2-4ac}/L$ at both real roots.

**Solution 2.**

(a) Path 1 ($A\to A\to B$) has weight $p_1(1-p_2) = 0.80 \times 0.50 = 0.40$. Path 2 ($A\to B\to B$) has weight $(1-p_1)p_2 = 0.20 \times 0.50 = 0.10$.

(b) The amplitude magnitudes are $\sqrt{0.40}$ and $\sqrt{0.10}$.

- Maximum ($\cos\Phi = +1$): $P_{B,\max} = (\sqrt{0.40} + \sqrt{0.10})^2 = 0.40 + 0.10 + 2\sqrt{0.04} = 0.90$.
- Minimum ($\cos\Phi = -1$): $P_{B,\min} = (\sqrt{0.40} - \sqrt{0.10})^2 = 0.50 - 0.40 = 0.10$.
- Visibility: $\mathcal V = (0.90 - 0.10)/(0.90 + 0.10) = 0.80$ ($80\%$).

(c) Uniform phase gives $\langle\cos\Phi\rangle = 0$, so $\bar P_B = 0.40 + 0.10 = 0.50$ ($50\%$).

**Solution 3.**

(a) The extra phase is
$$
\Delta\Phi = \frac{G(0)\,\Delta\tau_h}{\hbar}
= \frac{25.003\,\mu\mathrm{eV} \times 0.040\,\mathrm{ns}}{0.6582\,\mu\mathrm{eV\cdot ns}}
\simeq 1.520\,\mathrm{rad} \simeq 87.1^\circ .
$$

(b) Since $p = 1/2$, $4p(1-p) = 1$. Starting at the constructive condition $\Phi=0$ gives $P_B = \cos^2(1.520/2) = \cos^2(0.760\,\mathrm{rad}) \simeq 0.525$ ($52.5\%$).

**Solution 4.**

(a) From $|\alpha| = 3.0\,u_v\,\mu\mathrm{eV/ns}$ ($u_v = v/(1\,\mathrm{m/s})$) and $2\pi|M|^2 / (\hbar \times 3.0) = 2\pi(0.30)^2 / (0.6582 \times 3.0) \simeq 0.2864$ we get $P_{\mathrm{flip}} = 1 - e^{-0.2864/u_v}$.

- $v = 1.0\,\mathrm{m/s}$: $P_{\mathrm{flip}} = 1 - e^{-0.2864} \simeq 0.249$ ($24.9\%$).
- $v = 5.0\,\mathrm{m/s}$: $P_{\mathrm{flip}} = 1 - e^{-0.0573} \simeq 0.0557$ ($5.57\%$).
- $v = 20.0\,\mathrm{m/s}$: $P_{\mathrm{flip}} = 1 - e^{-0.0143} \simeq 0.0142$ ($1.42\%$).

(b) $1 - e^{-0.2864/u_v} \le 0.01 \implies 0.2864/u_v \le -\ln(0.99) \simeq 0.01005 \implies v_{\min} \simeq 28.5\,\mathrm{m/s}$.

**Solution 5.**

(a) Substitute $v = 2.00\,\mathrm{m/s}$:
$$
\Phi_{\mathrm{dyn}} = \frac{1034.3}{0.6582 \times 2.00} \simeq 785.7\,\mathrm{rad} \simeq 125.0\text{ cycles}.
$$

(b) For $\Delta\Phi_{\mathrm{dyn}} = \pi$ use $|\Delta v / v| \approx \pi / 785.7 \simeq 0.0040$ ($0.40\%$), giving $|\Delta v| \approx 0.0080\,\mathrm{m/s}$. This half-cycle estimate exchanges the extrema if the crossing phases stay nearly constant.

~~~{=latex}
\Needspace{54mm}
~~~

**Solution 6.**

- (a) $E_Z = 30\,\mu\mathrm{eV}$: two resonances ($X_\pm \simeq \pm 31.0\,\mathrm{nm}$).
- (b) $E_Z = 5\,\mu\mathrm{eV}$: one tangential resonance at $X = 0$, with $\delta(X) = -65(X/L)^2 \le 0$.
- (c) $E_Z = 3\,\mu\mathrm{eV}$: no resonance, since $E_{\mathrm{VS}} > E_Z$ everywhere.

At the tangency $X = 0$ the slope is $\partial_X\delta|_{X=0} = 0$, giving $|\alpha| = 0$. The detuning touches zero quadratically as $\delta(t) \propto -t^2$. The linear crossing formula does not apply. Integrate the Schrödinger equation.

### References

1. S. N. Shevchenko, S. Ashhab, and F. Nori, *Physics Reports* **492**, 1–30 (2010). Landau–Zener–Stückelberg interferometry. [DOI](https://doi.org/10.1016/j.physrep.2010.03.002)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). Valley-splitting maps and spin coherence in a conveyor, Fig. 3. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. C. H. Yang et al., *Nature Communications* **4**, 2069 (2013). Valley-splitting control and spin-relaxation hot spots. [DOI](https://doi.org/10.1038/ncomms3069)
