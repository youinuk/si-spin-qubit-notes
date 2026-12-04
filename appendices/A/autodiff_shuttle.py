"""Differentiate the midpoint propagator of the Chapter 14 four-level model with JAX.

Reproduces all numerical tables and verification checks in Appendix A:
  1. 3-variable toy graph forward / JVP / VJP check (Example A.2).
  2. Chapter 14 four-level midpoint propagation (N = 40..640) and SciPy cross-check.
  3. Two-duration 2x2 Jacobian, JVP, and weighted VJP verification (Section A.4).
  4. Central-difference sweep across h = 1e-11 .. 1e-1 ueV (Section A.5).
  5. Common random numbers (CRN) check for stochastic position noise.
"""
import jax

jax.config.update("jax_enable_x64", True)

import jax.numpy as jnp
from jax.scipy.linalg import expm as jax_expm
import numpy as np
from scipy.linalg import expm as scipy_expm

HBAR = 0.6582119569  # ueV ns
DURATION = 1.2       # ns
KAPPA = 0.10         # ueV


def toy_objective(x):
    """3-variable computation graph from Example A.2: y1=x1*x2, y2=x1+x3, E=y1^2+y2."""
    y1 = x[0] * x[1]
    y2 = x[0] + x[2]
    return y1**2 + y2


def verify_toy_graph():
    x0 = jnp.array([2.0, 3.0, 4.0])
    val, grad = jax.value_and_grad(toy_objective)(x0)
    np.testing.assert_allclose(float(val), 42.0, atol=1e-12)
    np.testing.assert_allclose(np.asarray(grad), [37.0, 24.0, 1.0], atol=1e-12)
    jvp_vals = [float(jax.jvp(toy_objective, (x0,), (jnp.eye(3)[i],))[1]) for i in range(3)]
    np.testing.assert_allclose(jvp_vals, [37.0, 24.0, 1.0], atol=1e-12)
    print(f"Toy graph check: E={float(val):.1f}, grad={np.asarray(grad)}, JVPs={jvp_vals}")


def valley_basis(x):
    delta = -x + 5j  # x is the numerical coordinate in nm
    phase = jnp.conj(delta) / jnp.abs(delta)
    basis = jnp.array([[1, 1], [phase, -phase]]) / jnp.sqrt(2.0)
    return jnp.kron(jnp.eye(2), basis)


def probabilities(parameters, n_steps=160, offset=0.0, *, duration=DURATION):
    """Return (P_e, P_down,e) for the input |up,g>; both parameters are in ueV."""
    ez, coupling = parameters
    dx = 10.0 / n_steps
    dt = duration / n_steps
    midpoints = -5.0 + offset + dx * (jnp.arange(n_steps) + 0.5)
    state_in = valley_basis(-5.0 + offset)[:, 1]

    def advance(state, x):
        splitting = 2.0 * jnp.hypot(x, 5.0)
        total = ez + splitting
        difference = ez - splitting
        product = jnp.array([
            [total / 2 + KAPPA, 0, 0, 0],
            [0, difference / 2 - KAPPA, coupling, 0],
            [0, coupling, -difference / 2 - KAPPA, 0],
            [0, 0, 0, -total / 2 + KAPPA],
        ], dtype=jnp.complex128)
        basis = valley_basis(x)
        fixed = basis @ product @ basis.conj().T
        return jax_expm(-1j * dt * fixed / HBAR) @ state, None

    state_out, _ = jax.lax.scan(advance, state_in, midpoints)
    product_out = valley_basis(5.0 + offset).conj().T @ state_out
    populations = jnp.real(product_out * product_out.conj())
    return jnp.stack([populations[0] + populations[2], populations[2]])


def scipy_midpoint_probabilities(ez, coupling, n_steps=160, *, duration=DURATION):
    """Independent NumPy/SciPy midpoint propagator for cross-checking JAX forward values."""
    def vb(x):
        d = -x + 5j
        q = np.conj(d) / abs(d)
        return np.kron(np.eye(2), np.array([[1.0, 1.0], [q, -q]], dtype=complex) / np.sqrt(2.0))

    dx = 10.0 / n_steps
    dt = duration / n_steps
    state = vb(-5.0)[:, 1].copy()
    for j in range(n_steps):
        x = -5.0 + dx * (j + 0.5)
        evs = 2.0 * np.hypot(x, 5.0)
        prod = np.array([
            [(ez + evs) / 2 + KAPPA, 0, 0, 0],
            [0, (ez - evs) / 2 - KAPPA, coupling, 0],
            [0, coupling, -(ez - evs) / 2 - KAPPA, 0],
            [0, 0, 0, -(ez + evs) / 2 + KAPPA],
        ], dtype=complex)
        u = vb(x)
        state = scipy_expm(-1j * dt * (u @ prod @ u.conj().T) / HBAR) @ state
    out = vb(5.0).conj().T @ state
    pops = np.real(out * np.conj(out))
    return np.array([pops[0] + pops[2], pops[2]])


def flip_probability(parameters, n_steps=160):
    return probabilities(parameters, n_steps)[1]


def two_duration_probabilities(parameters):
    """Return flip-flop probabilities for 1.2 ns and 2.4 ns on the same path."""
    durations = jnp.array([DURATION, 2 * DURATION])
    return jax.vmap(lambda t: probabilities(parameters, duration=t)[1])(durations)


def central_difference(fun, p, direction, h):
    return (fun(p + h * direction) - fun(p - h * direction)) / (2 * h)


def main():
    verify_toy_graph()

    p = jnp.array([12.0, 0.30])
    direction = jnp.array([0.0, 1.0])

    # Cross-check JAX forward values against Chapter 14 SciPy midpoint propagation at N=160
    jax_160 = np.asarray(probabilities(p, 160))
    scipy_160 = scipy_midpoint_probabilities(12.0, 0.30, 160)
    np.testing.assert_allclose(jax_160, scipy_160, atol=1e-13, rtol=0)
    print(f"SciPy vs JAX N=160 max diff: {np.max(np.abs(jax_160 - scipy_160)):.2e}")

    for n in (40, 80, 160, 320, 640):
        fun = jax.jit(lambda theta: flip_probability(theta, n))
        value, gradient = jax.jit(jax.value_and_grad(fun))(p)
        print(f"N={n:3d} P={float(value):.12f} grad={np.asarray(gradient)}")

    fun = jax.jit(flip_probability)
    gradient = jax.grad(fun)(p)
    hs = np.array([10.0**i for i in range(-11, 0)])
    differences = np.array([float(central_difference(fun, p, direction, h)) for h in hs])
    for h, diff in zip(hs, differences):
        print(f"h={h:.0e} FD={diff:.12f} |FD-AD|={abs(diff - float(gradient[1])):.3e}")
    np.testing.assert_allclose(central_difference(fun, p, direction, 1e-4), gradient[1],
                               rtol=5e-7, atol=1e-9)

    two_durations = two_duration_probabilities(p)
    scipy_two = [scipy_midpoint_probabilities(12.0, 0.30, duration=t)[1]
                 for t in (DURATION, 2 * DURATION)]
    np.testing.assert_allclose(two_durations, scipy_two, atol=1e-13, rtol=0)
    jac = jax.jacrev(two_duration_probabilities)(p)
    np.testing.assert_allclose(jac[:, 1], central_difference(two_duration_probabilities, p, direction, 1e-4),
                               rtol=1e-6, atol=1e-9)
    _, push = jax.jvp(two_duration_probabilities, (p,), (direction,))
    _, pullback = jax.vjp(two_duration_probabilities, p)
    weight = jnp.array([0.25, 0.75])
    np.testing.assert_allclose(push, jac @ direction, atol=1e-10)
    np.testing.assert_allclose(pullback(weight)[0], weight @ jac, atol=1e-10)
    print("Two-duration probabilities:", np.asarray(two_durations))
    print("Jacobian rows (T=1.2 ns, T=2.4 ns):")
    print(np.array2string(np.asarray(jac), precision=10))
    print("Weighted gradient:", np.asarray(pullback(weight)[0]))

    # Common random numbers (CRN) check for stochastic position noise
    rng = np.random.default_rng(0)
    z_fixed = jnp.array(rng.normal(0.0, 1.0, size=32))
    sigma_x = 0.50

    def noisy_mean(theta):
        return jnp.mean(jax.vmap(lambda z: probabilities(theta, 160, sigma_x * z)[1])(z_fixed))

    g_crn = jax.grad(noisy_mean)(p)
    fd_crn = central_difference(noisy_mean, p, direction, 1e-4)
    np.testing.assert_allclose(float(fd_crn), float(g_crn[1]), rtol=1e-6)
    print(f"CRN noisy gradient check (32 shots): AD={float(g_crn[1]):.8f}, FD={float(fd_crn):.8f}")
    return hs, differences, float(gradient[1])


if __name__ == "__main__":
    main()
