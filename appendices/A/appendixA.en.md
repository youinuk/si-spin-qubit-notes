---
title: "JAX Automatic Differentiation and Design Sensitivity"
lang: en-US
footer: "Silicon Quantum Dot Spin Qubits / Appendix A"
---

# Appendix A. JAX Automatic Differentiation and Design Sensitivity

Chapter 14 propagated a four-level model with Zeeman splitting $E_Z = 12\,\mu\mathrm{eV}$ and coupling $M = 0.30\,\mu\mathrm{eV}$ to obtain the joint flip probability $P_{\downarrow,e} \simeq 0.18726$. Now ask a design question. How does the result change if we raise $M$ by $0.001\,\mu\mathrm{eV}$ or change the magnet thickness $h_z$ by $1\,\mathrm{nm}$?

A derivative such as $\partial L/\partial\theta$ is a **design sensitivity**. We'll distinguish forward evaluation from automatic differentiation (AD), work out forward- and reverse-mode products by hand, and differentiate Chapter 14's midpoint integrator with JAX. Central differences and time-grid refinement give independent checks.

## A.1 Forward simulation and differentiating a trapezoidal integral {#sec-pipeline}

First evaluate final errors $E_i(\theta)$ for your combinations of speed, field, and path, say $72$ settings. Each evaluation just integrates the Hamiltonian. To find sensitivities $\partial E_i/\partial\theta_j$, treat that entire calculation as a function of the design parameters $\theta$ and differentiate it.

For a geometry variable such as magnet thickness $h_z$, the computation leading to the quantum loss is a composition of functions (Figure A.1, top).

$$
h_z \;\xrightarrow{\;f\;}\; a_n(\theta) \;\xrightarrow{\;g\;}\; \mathbf B(X(t)) \;\xrightarrow{\;h\;}\; H_4(X(t)) \;\xrightarrow{\;\texttt{expm}\;}\; |\psi_f\rangle \;\longrightarrow\; L(\theta).
$$

- **Space to time.** The magnet field $\mathbf B(X)$ depends on position. The route $X(t) = vt$ turns the Hamiltonian into a time-dependent $H_4(X(t))$.
- **Differentiating Fourier quadrature.** On period $\ell$, use spatial samples $B(x_j;\theta)$ and trapezoidal weights $q_j$ to extract coefficient $a_n$ with `jnp.trapezoid`.
$$
a_n(\theta) \simeq \frac{2}{\ell}\sum_j q_j\,B(x_j;\theta)\cos\!\left(\frac{2\pi n x_j}{\ell}\right).
$$
  With nodes $x_j$ and weights $q_j$ fixed, $a_n$ is a linear combination of the samples $B(x_j;\theta)$. For the reverse pass, multiply the incoming derivative $\bar a_n = \partial L/\partial a_n$ by the weights $(2/\ell)q_j\cos(2\pi n x_j/\ell)$ and distribute to $\bar B_j = \partial L/\partial B(x_j)$. If the period $\ell$ or the grid depends on $\theta$, also differentiate any change in the sample locations $x_j$, the weights $q_j$, the prefactor $2/\ell$, and the cosine factors.
- **Connection to Chapter 14.** Section A.4 starts with $(E_Z, M)$ to compare with the four-level model. Converting $\partial P_{\downarrow,e}/\partial M$ to $\partial P_{\downarrow,e}/\partial h_z$ for a device needs a model for how the gradient and interface mixing vary with $h_z$.

![**Figure A.1.** Forward calculation (teal) and backward vector–Jacobian products (VJPs, dashed brown). An example maps $p$ geometry variables $\to$ $3$ Fourier coefficients $\to$ $1000$ field nodes $\to$ $N$ exponential steps $\to$ scalar loss $L$. The reverse pass gives all $p$ derivatives without forming large Jacobians.](figures/autodiff-pipeline.png){#fig-autodiff-pipeline}

**Example A.1. A trapezoidal VJP by hand.** Divide period $\ell$ on $[0, \ell]$ into $4$ intervals ($x_j/\ell = 0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$). Use weights $q = (\frac{\ell}{8}, \frac{\ell}{4}, \frac{\ell}{4}, \frac{\ell}{4}, \frac{\ell}{8})$ for cosine coefficient $a_1$ of order $1$. Since $\cos(2\pi x_j/\ell) = (+1, 0, -1, 0, +1)$, we get

$$
a_1 = \frac{2}{\ell}\left(\frac{\ell}{8}B_0 - \frac{\ell}{4}B_2 + \frac{\ell}{8}B_4\right)
= \frac{1}{4}B_0 - \frac{1}{2}B_2 + \frac{1}{4}B_4 .
$$

For incoming derivative $\bar a_1 = \partial L/\partial a_1 = 4.0$, the VJP distributes the field sensitivities as $\bar B_j = \bar a_1 (\partial a_1/\partial B_j) = (+1.0,\, 0,\, -2.0,\, 0,\, +1.0)$. This is the weighted sum rule JAX uses when differentiating `jnp.trapezoid`.

\clearpage

## A.2 JVPs and VJPs on a small computational graph {#sec-toy-graph}

Reverse mode saves intermediate values. Why can it still beat numerical differences? Try a graph with $3$ variables.

**Example A.2. One forward pass and two kinds of derivative.** Inputs $\mathbf x = (x_1, x_2, x_3)$ give intermediates $\mathbf y = (y_1, y_2)$ and scalar loss $E$. Differentiate at $\mathbf x = (2, 3, 4)$ (Figure A.2(a)).

$$
y_1 = x_1 x_2,
\qquad
y_2 = x_1 + x_3,
\qquad
E = y_1^2 + y_2 .
$$

1. **Forward pass.** Evaluate $y_1 = 2\times 3 = 6$, $y_2 = 2 + 4 = 6$, and $E = 6^2 + 6 = 42$. Reverse-mode calls such as `grad` and `vjp` save needed intermediates, here $(6, 6)$.
2. **Reverse pass.** Seed the scalar output with $\bar E = \partial E/\partial E = 1$. One reverse sweep gives all three partial derivatives.
   - **Step 1 ($E \to \mathbf y$):** $\bar y_1 = \partial E/\partial y_1 = 2y_1 = 12$, $\bar y_2 = \partial E/\partial y_2 = 1 \implies \nabla_{\mathbf y} E = (12,\, 1)$.
   - **Step 2 ($\mathbf y \to \mathbf x$):** Multiply the row $\nabla_{\mathbf y} E$ by the local Jacobian $J_{\mathbf y,\mathbf x}$ to form a vector–Jacobian product.
$$
\begin{aligned}
\nabla_{\mathbf x} E &= (\nabla_{\mathbf y} E)\,J_{\mathbf y,\mathbf x}
= \begin{pmatrix} 12 & 1 \end{pmatrix}
\begin{pmatrix}
\partial y_1/\partial x_1 & \partial y_1/\partial x_2 & \partial y_1/\partial x_3\\
\partial y_2/\partial x_1 & \partial y_2/\partial x_2 & \partial y_2/\partial x_3
\end{pmatrix} \\
&= \begin{pmatrix} 12 & 1 \end{pmatrix}
\begin{pmatrix} 3 & 2 & 0 \\ 1 & 0 & 1 \end{pmatrix}
= \begin{pmatrix} 37 & 24 & 1 \end{pmatrix}.
\end{aligned}
$$
   The input $x_1$ reaches the output through both $y_1$ and $y_2$. Reverse propagation adds the contributions, giving $\bar x_1 = 12\times 3 + 1\times 1 = 36 + 1 = 37$.
3. **Forward-mode JVP.** Direction $\mathbf v = (1, 0, 0)^\mathsf T$ gives $\dot{\mathbf y} = J_{\mathbf y,\mathbf x}\mathbf v = (3, 1)^\mathsf T$ and $\dot E = (12, 1)\cdot(3, 1) = 37$. This is one directional derivative $J\mathbf v$. Use $\mathbf v = (0,1,0)^\mathsf T, (0,0,1)^\mathsf T$ for the two additional derivatives $\partial E/\partial x_2 = 24$ and $\partial E/\partial x_3 = 1$.

> **Use products instead of a full Jacobian.** We wrote out the $2\times 3$ matrix $J_{\mathbf y,\mathbf x}$ to see what happens. A model with thousands of inputs can avoid forming a matrix such as $1000\times 10000$. The reverse pass applies VJP rules for operations such as multiplication, addition, cosine, trapezoidal integration, and exponentiation. Each turns an incoming row $\bar{\mathbf y}$ into an outgoing row $\bar{\mathbf x}$. [2]

![**Figure A.2.** (a) Forward values (black) and reverse adjoints (brown) for Example A.2. Both paths contribute to $x_1$, giving $36+1=37$. (b) Schematic cost versus parameter count $p$. The scalar reverse-mode curve represents a fixed multiple of forward work. The crossing is illustrative. For all $72$ outputs ($72\times p$), consider `jacfwd` with few inputs and `jacrev` with more inputs than outputs.](figures/toy-graph-vjp.png){#fig-toy-graph-vjp}

## A.3 Differentiating propagation and estimating cost {#sec-expm-and-cost}

### 1. The midpoint exponential and its Fréchet derivative

With parameters $\theta = (E_Z, M)$, divide $[0, T]$ into $N$ steps ($\Delta t = T/N$). Obtain $H_j(\theta)$ at each midpoint and propagate with a matrix exponential.

$$
U_j(\theta) = \exp\!\left[-\frac{i}{\hbar}H_j(\theta)\,\Delta t\right],
\qquad
|\psi_{j+1}\rangle = U_j(\theta)\,|\psi_j\rangle .
$$

Changing $\theta$ changes both the step $U_j$ and the previously propagated state $|\psi_j\rangle$. The product rule adds these contributions.

$$
\partial_\theta |\psi_{j+1}\rangle
= (\partial_\theta U_j)\,|\psi_j\rangle + U_j\,\partial_\theta |\psi_j\rangle .
$$

For a matrix exponential, order matters. Write $A = -i H_j \Delta t/\hbar$ and $D = \partial_\theta A$. If $A$ and $D$ commute ($[A,D]=0$), the derivative is $e^A D$. In general $[H_j, \partial_\theta H_j] \neq 0$. Use the **Fréchet derivative**, which Problem 5 tests with a $2\times 2$ example. [1]

$$
\partial_\theta e^A = \mathcal L(A, D) = \int_0^1 e^{(1-s)A}\,D\,e^{sA}\,ds .
$$

The example uses the differentiation rules of JAX's matrix exponential to evaluate this derivative. [1]

### 2. JVPs, VJPs, and a multi-output Jacobian ($m \times p$)

For $m$ settings (say $m = 72$ combinations of speed, field, and route), write the observable vector $\mathbf E(\theta) \in \mathbb R^m$. With $p$ parameters the Jacobian $J_{ij} = \partial E_i/\partial\theta_j$ has shape $m \times p$.

| Question | Product | JAX call |
|----------------------------------------|--------------------|----------------------------|
| How does each output change along $\mathbf v \in \mathbb R^p$? | $J\mathbf v$ | `jax.jvp` |
| What gradient follows from output weights $w \in \mathbb R^m$? | $w^\mathsf T J$ | `jax.vjp` |
| What are the $p$ derivatives of scalar $L(\theta)$? | $\nabla_\theta L$ | `jax.grad` |
| What are all input–output derivatives? | $J \in \mathbb R^{m\times p}$ | `jax.jacfwd` or `jax.jacrev` |

For weighted loss $L = \sum_i w_i E_i$, one reverse pass with weights $w$ gives $\nabla_\theta L = J^\mathsf T w$. An average can hide increases in one setting and decreases in another, so inspect the individual rows if you need separate sensitivities. The `jax.vmap` transform batches evaluations. Differentiation is a separate transform. [2]

### 3. Cost for a scalar loss and for a full Jacobian

**Example A.3. Cost with $p = 1000$ design variables.** Suppose a forward run takes one second.

- **Scalar loss $L(\theta) \in \mathbb R$ ($m = 1, p = 1000$).** Central differences perturb each variable on both sides ($\theta_k \pm h$), requiring $2p = 2000$ runs, about $2000$ seconds (or $1001$ seconds for forward differences). Reverse mode uses $1$ forward pass and $1$ backward pass to obtain all $1000$ derivatives. For a basic operation graph, reverse arithmetic work scales as a constant multiple of forward work.
- **All outputs $\mathbf E(\theta) \in \mathbb R^{72}$ ($m = 72$ conditions).** The full $72\times p$ matrix costs more. Forward mode scales with $p$ and reverse with $m = 72$. Try `jacfwd` first with $p = 10$ inputs below $72$, or `jacrev` with $p = 200$ inputs above $72$.
- **Memory and runtime.** Reverse mode stores intermediate states. Runtime also depends on the exponential derivative, step count $N$, batch size, and initial JIT compilation. Checkpointing with `jax.checkpoint` trades some recomputation for lower memory. [2]


**Physics check. Phase in a periodic field.** Use a fixed spin axis with valley decoupled, $B_z(X)=B_0+a\cos(kX)$ and $k=2\pi/\ell$. Travel at $X=vt$ over $d=vT$. Then $\phi=(g\mu_B/\hbar)\int_0^T B_z(vt)\,dt$, with sensitivity to Fourier amplitude $a$ given by
$$
\frac{\partial\phi}{\partial a}=\frac{g\mu_BT}{\hbar}\frac{\sin(kd)}{kd}.
$$
Over one period ($d=\ell$), the positive and negative contributions cancel. For a quarter period ($d=\ell/4$) the ratio is $2/\pi$. The sensitivity to field amplitude depends on path length. Use the analytical result to check quadrature and differentiation.

\clearpage

## A.4 JAX on the four-level model {#sec-ch14-check}

Use Chapter 14's route with input $|\uparrow, g\rangle$, $X: -5 \to +5\,\mathrm{nm}$, $T = 1.2\,\mathrm{ns}$, $\kappa = 0.10\,\mu\mathrm{eV}$, and parameter point $\theta = (E_Z, M) = (12.0, 0.30)\,\mu\mathrm{eV}$. In `autodiff_shuttle.py` enable 64-bit arithmetic, use `jax.scipy.linalg.expm` at each midpoint, and run $N$ steps through `jax.lax.scan`. The third arrival component $|\downarrow, e\rangle$ gives a real squared modulus.

**Example A.4. Convergence in $N$ and a Jacobian check.**

| Midpoints $N$ | $P_{\downarrow,e}$ | $\partial P_{\downarrow,e}/\partial E_Z$ ($(\mu\mathrm{eV})^{-1}$) | $\partial P_{\downarrow,e}/\partial M$ ($(\mu\mathrm{eV})^{-1}$) |
|---:|---:|---:|---:|
| $40$ | $0.187257763$ | $-0.12331951$ | $1.11350348$ |
| $80$ | $0.187260789$ | $-0.12331931$ | $1.11351480$ |
| $160$ | $0.187261430$ | $-0.12331927$ | $1.11351695$ |
| $320$ | $0.187261583$ | $-0.12331926$ | $1.11351744$ |
| $640$ | $0.187261621$ | $-0.12331926$ | $1.11351756$ |

- **Small and large changes.** For $N = 160$, raise $M$ by $0.001\,\mu\mathrm{eV}$. The first-order result $\Delta P_{\downarrow,e} \simeq 1.113517 \times 0.001 \simeq +0.001114$ ($+0.1114$ percentage points) agrees closely with $+0.001115$ from propagation. A larger $\Delta M = +0.05\,\mu\mathrm{eV}$ gives $0.24509$, instead of tangent prediction $0.24294$. The difference $+0.00215$ comes from curvature (Figure A.3(a)).
- **Two traversal times.** Use the same route of $10\,\mathrm{nm}$ and input for $T_{(1)}=1.2\,\mathrm{ns}$ and $T_{(2)}=2.4\,\mathrm{ns}$. Compute $P_i=P_{\downarrow,e}(T_{(i)})$ for each. At $N=160$, $(P_1,P_2)=(0.18726143,0.09289176)$. Rows label times and columns correspond to $(E_Z,M)$. Both columns have units $(\mu\mathrm{eV})^{-1}$.

$$
J = \frac{\partial(P_1,\,P_2)}{\partial(E_Z,\,M)}
\simeq \begin{pmatrix}
-0.12331927 & 1.11351695\\
-0.50853753 & 0.17075100
\end{pmatrix}.
$$

  Vary only $M$ along $\mathbf v=(0,1)^\mathsf T$. The JVP is the second column. Comparing equal energy changes, the faster route is more sensitive to $M$ and the slower one to $E_Z$. A VJP with $w=(0.25,0.75)$ returns the row $w^\mathsf T J$.

These five lines reproduce the reference probability, gradient, and Jacobian at the default $N = 160$.

~~~python
import jax
from autodiff_shuttle import jnp, flip_probability, two_duration_probabilities

theta = jnp.array([12.0, 0.30])
value, gradient = jax.value_and_grad(flip_probability)(theta)
J = jax.jacrev(two_duration_probabilities)(theta)
~~~

![**Figure A.3.** (a) At $N = 160$, $P_{\downarrow,e}(M)$ versus $M$ and the AD tangent at $M = 0.30\,\mu\mathrm{eV}$ with slope $1.114\,(\mu\mathrm{eV})^{-1}$. The tangent agrees for small changes. (b) At $N = 40\text{--}640$, both $P_{\downarrow,e}$ and $\partial_M P_{\downarrow,e}$ converge as $O(\Delta t^2)$ relative to $N = 2560$.](figures/sensitivity-landscape.png){#fig-sensitivity-landscape}

## A.5 Checking derivatives, numerical precision, and noise {#sec-validation}

AD differentiates the discrete calculation you gave it. Precision depends on the arithmetic and operations. Make two separate checks.

1. **Did we differentiate the discrete calculation correctly?** Hold $N = 160$ fixed and change $M$ as $M \pm h$ to form central difference $D_h P = [P(M+h) - P(M-h)]/(2h)$. Figure A.4(a) compares SciPy differences with a 64-bit Fréchet derivative on the same grid. At $h=10^{-4}\,\mu\mathrm{eV}$ the 64-bit error is about $2.6\times10^{-8}\,(\mu\mathrm{eV})^{-1}$. Single-precision complex exponentials and propagation run into roundoff earlier as $h$ shrinks. The matrix setup uses some 64-bit operations in both cases. Choose a data type and $h$ suitable for the tolerance.
2. **Does the result persist as the grid is refined?** Increase $N$ from $40$ to $640$ and check $O(\Delta t^2)$ convergence of probabilities and derivatives (Figure A.3(b)). At $N = 160$, the JAX forward probabilities and the independent SciPy midpoint calculation agree within $10^{-13}$.

![**Figure A.4.** (a) Error $|D_h P - \partial_M P|$ versus difference step $h$ at $N = 160$. Double precision follows $O(h^2)$ truncation (dashed) down to about $10^{-10}$. Single-precision complex propagation hits roundoff sooner. (b) The derivative $\sin\delta\phi$ of periodic loss $L_\phi = 1 - \cos\delta\phi$ is smooth at $\pm\pi$. In contrast, $\operatorname{wrap}(\delta\phi)$ for squared loss $\tfrac12\operatorname{wrap}(\delta\phi)^2$ jumps by $2\pi$ across the $\pm\pi$ branch cut.](figures/central-difference.png){#fig-central-difference}

\clearpage

### Common random numbers and periodic phase loss

**Example A.5. Matching noise samples and comparing $179^\circ$ with $-179^\circ$.**

- **Charge noise.** For position noise $\delta X_r = \sigma_X z_r$, independently drawing at the reference and $M \pm h$ amplifies sampling differences by $1/(2h)$. Reuse normal samples $z_r$ across evaluations. Differentiate that sample mean and check convergence with sample size. As in Chapters 13–14, average spin density matrices before taking the coherence magnitude.
- **A phase loss.** Let wrapped phase be $\alpha=\operatorname{wrap}(\delta\phi)\in[-\pi,\pi)$. The derivative of $L_{\mathrm{wrap}}=\alpha^2/2$ is $\alpha$ away from the cut and jumps from $+\pi$ to $-\pi$ when crossing $\delta\phi=\pi$. Periodic loss $1-\cos\delta\phi$ has derivative $\sin\delta\phi$, smooth at the seam. Target $179^\circ$ and result $-179^\circ$ are only $2^\circ$ apart on the circle, giving $1-\cos 2^\circ\simeq6.09\times10^{-4}$. If the complex signal $z$ approaches zero, its phase is unstable. Comparing the full amplitude, for example with $|z-z_{\mathrm{tar}}|^2$, can be more appropriate.

## Concept Checks {#sec-concept-check}

1. When do you use forward propagation for $E_i(\theta)$ across 72 settings? When do you need AD for $\partial E_i/\partial\theta_j$?
2. Explain what `vmap` and `jacfwd` or `jacrev` each do for $72 \times p$.
3. If AD and central differences agree within $10^{-10}$ at $N = 160$, is the continuum derivative necessarily accurate?
4. Why can reducing $h$ make central differences worse?

## Problems {#sec-exercises}

**Problem 1. Linear sensitivity and nonlinear error.** In the $N = 160$ row, fix $E_Z = 12\,\mu\mathrm{eV}$ and decrease $M$ from $0.30$ to $0.29\,\mu\mathrm{eV}$. (a) Predict $\Delta P_{\downarrow,e}$ and the new probability. (b) If the exact discrete value at $M = 0.29\,\mu\mathrm{eV}$ is $P_{\downarrow,e} = 0.176228$, find the linearization error.

**Problem 2. Can a VJP recover individual sensitivities?** Use the $2\times 2$ Jacobian of Section A.4 to evaluate $\partial L/\partial E_Z$ and $\partial L/\partial M$ for $L = 0.25 P_1 + 0.75 P_2$. Can this gradient recover both rows?

**Problem 3. A three-variable VJP.** Use $y_1 = x_1^2 + x_2$, $y_2 = x_2 x_3$, and $E = y_1 y_2$ at $\mathbf x = (1, 2, 3)$.
(a) Find $y_1, y_2, E$ with a forward pass.
(b) Write $\nabla_{\mathbf y} E$ and local Jacobian $J_{\mathbf y,\mathbf x}$. Multiply to find $\nabla_{\mathbf x} E = (\partial E/\partial x_1, \partial E/\partial x_2, \partial E/\partial x_3)$ and describe how the two paths add at $x_2$.

**Problem 4. Choose a differentiation mode.** Consider (a) $72$ settings and $p = 10$ variables ($72\times 10$), (b) $72$ and $p = 200$ ($72\times 200$), and (c) a scalar loss and $p = 1000$ variables ($1\times 1000$). Explain the choice of forward or reverse mode.

**Problem 5. Fréchet derivative of a noncommuting $2\times 2$ exponential versus $e^A D$.** Let $A = -i\frac{\pi}{2}\sigma_z = \operatorname{diag}(-i\pi/2,\, +i\pi/2)$ and $D = -i\sigma_x = \begin{pmatrix}0 & -i\\ -i & 0\end{pmatrix}$.
(a) Find the $(0,1)$ entry of $e^A D$.
(b) Integrate the $(0,1)$ entry of $\mathcal L(A, D) = \int_0^1 e^{(1-s)A} D e^{sA}\,ds$ exactly. Explain how magnitude and phase differ.

**Problem 6. A grid-dependent derivative.** AD and central differences agree at $N = 160$, but both shift at $N = 320$. What happened, and what would you check?

\Needspace{30mm}

### Answers to Concept Checks

**Answer 1.** For $E_i(\theta)$ at all $72$ settings, run propagation. To find $\partial E_i/\partial\theta_j$, differentiate the computation with respect to $\theta$.

**Answer 2.** `vmap` batches the evaluations. Forward mode uses JVPs along input directions, and reverse mode uses VJPs along output directions. The transforms can be composed.

**Answer 3.** Agreement checks the discrete calculation at $N = 160$. It says little about discretization error at step $\Delta t = T/N$. Increase $N$ and check convergence separately.

**Answer 4.** Subtraction magnifies roundoff after division by small $2h$. With lower precision this can happen at larger $h$. Vary $h$ to look for a stable range.

\Needspace{42mm}

### Solutions

**Solution 1.**

(a) Use $\partial P_{\downarrow,e}/\partial M = 1.11351695\,(\mu\mathrm{eV})^{-1}$ from the $N = 160$ row to get $\Delta P_{\downarrow,e} \simeq 1.11351695 \times (-0.01) = -0.011135$. The predicted probability is $0.187261 - 0.011135 = 0.176126$, a reduction of about $1.11$ percentage points.

(b) Comparing with $0.176228$ gives error $0.176228 - 0.176126 = +0.000102$ ($0.01$ percentage points). The linear approximation works well at $\Delta M = -0.01\,\mu\mathrm{eV}$.

**Solution 2.**

Weight the two rows of $J$ by $w = (0.25, 0.75)$ and add them.
$$
\begin{aligned}
\frac{\partial L}{\partial E_Z} &= 0.25(-0.12331927) + 0.75(-0.50853753) \simeq -0.41223296\,(\mu\mathrm{eV})^{-1},\\
\frac{\partial L}{\partial M} &= 0.25(1.11351695) + 0.75(0.17075100) \simeq +0.40644249\,(\mu\mathrm{eV})^{-1}.
\end{aligned}
$$
The weighting combines two outputs into one. The summed gradient cannot identify the two traversal-time sensitivities. Obtain each derivative or the full Jacobian.

**Solution 3.**

(a) Forward calculation: $y_1 = 1^2 + 2 = 3$, $y_2 = 2\times 3 = 6$, $E = 3\times 6 = 18$.

(b) We have $\nabla_{\mathbf y} E = (\partial E/\partial y_1,\, \partial E/\partial y_2) = (y_2, y_1) = (6, 3)$. The local Jacobian is

$$
J_{\mathbf y,\mathbf x} = \begin{pmatrix} 2x_1 & 1 & 0 \\ 0 & x_3 & x_2 \end{pmatrix} = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 2 \end{pmatrix}.
$$

One VJP gives
$$
\nabla_{\mathbf x} E = \begin{pmatrix} 6 & 3 \end{pmatrix}\begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 2 \end{pmatrix}
= \begin{pmatrix} 12 & 6(1)+3(3) & 6 \end{pmatrix}
= \begin{pmatrix} 12 & 15 & 6 \end{pmatrix}.
$$
Both $y_1$ ($6\times 1 = 6$) and $y_2$ ($3\times 3 = 9$) carry the effect of $x_2$ to $E$. Adding yields $15$.

\Needspace{38mm}

**Solution 4.**

Forward mode needs $p$ JVPs and reverse mode $m$ VJPs.

- (a) $72\times 10$ ($p = 10 \ll m = 72$): start with `jacfwd`.
- (b) $72\times 200$ ($m = 72 < p = 200$): start with `jacrev`.
- (c) $1\times 1000$ ($m = 1 \ll p = 1000$): `jax.grad` uses $1$ reverse pass. Confirm actual time and memory after compilation.

**Solution 5.**

(a) With $e^A = \operatorname{diag}(e^{-i\pi/2},\, e^{+i\pi/2}) = \operatorname{diag}(-i,\, +i)$ we get $(e^A D)_{01} = (-i)(-i) = -1$.

(b) The $(0,1)$ entry of $e^{(1-s)A} D e^{sA}$ is $e^{-i\frac{\pi}{2}(1-s)}(-i)e^{+i\frac{\pi}{2}s} = (-i)(-i)e^{i\pi s} = -e^{i\pi s}$. Integrate from $0$ to $1$:
$$
\mathcal L(A, D)_{01} = -\int_0^1 e^{i\pi s}\,ds
= -\left[\frac{e^{i\pi s}}{i\pi}\right]_0^1
= -\frac{-1 - 1}{i\pi}
= \frac{2}{i\pi} = -\frac{2i}{\pi} \simeq -0.6366i .
$$
Since $[A, D] = -i\frac{\pi}{2}[\sigma_z, -i\sigma_x] = -i\pi\sigma_y \neq 0$, $A$ and $D$ do not commute. The product $e^A D$ ($=-1$) differs in magnitude ($1$ versus $2/\pi$) and phase (real versus imaginary).

**Solution 6.**

Both $N = 160$ and $N = 320$ were differentiated correctly as discrete computations, but $N = 160$ still has appreciable error at step $\Delta t$. Hold $\theta$ fixed and increase $N$ to $640, 1280$. Check $O(\Delta t^2)$ convergence in probability and derivative, and compare the forward result with a separate integrator such as DOP853.

## Reproduction and References {#sec-references}

The accompanying `autodiff_shuttle.py` uses 64-bit CPU JAX and SciPy to reproduce the tables, hand calculation, Jacobian products, cross-checks, finite differences, and common-random-number example. Use `draw_figures.py` for Figures A.1–A.4. Time repeated work after the first JIT call has compiled.

1. JAX documentation. [Matrix exponential: jax.scipy.linalg.expm](https://docs.jax.dev/en/latest/_autosummary/jax.scipy.linalg.expm.html) and [64-bit settings](https://docs.jax.dev/en/latest/default_dtypes.html).
2. JAX documentation. [JVPs and VJPs](https://docs.jax.dev/en/latest/jacobian-vector-products.html) and [automatic differentiation](https://docs.jax.dev/en/latest/automatic-differentiation.html).
