"""Verify all constants, unit conversions, and basis-invariance checks in Appendix B."""
import numpy as np

# 1. Exact SI / CODATA 2022 constants
H_UEV_NS = (6.62607015e-34 / 1.602176634e-19) * 1e15
HBAR_UEV_NS = H_UEV_NS / (2.0 * np.pi)
MUB_UEV_T = 57.883818060

assert abs(H_UEV_NS - 4.135667697) < 1e-9
assert abs(HBAR_UEV_NS - 0.6582119570) < 1e-10
assert abs(1e3 / H_UEV_NS - 241.7989) < 1e-3
assert abs(1.0 / HBAR_UEV_NS - 1.51927) < 1e-4

# LZ check (B.3 Check 2)
p_d = np.exp(-2.0 * np.pi * (0.30**2) / (HBAR_UEV_NS * 3.0))
assert abs(p_d - 0.751) < 1e-3

# 2. 2-level basis invariance check (B.5 Check 1)
H = np.array([[0, 3 + 4j], [3 - 4j, 0]], dtype=complex)
psi = np.array([1.0, 1j], dtype=complex) / np.sqrt(2.0)
energies, U = np.linalg.eigh(H)  # columns: g, e in ascending order
S = np.array([[0, 1], [1, 0]], dtype=complex)
p = abs(np.vdot(U[:, -1], psi))**2
p_swapped = abs(np.vdot(S @ U[:, -1], S @ psi))**2
p_bug = abs(np.vdot(U[:, -1], S @ psi))**2
np.testing.assert_allclose([energies[1] - energies[0], p, p_swapped, p_bug],
                           [10.0, 0.10, 0.10, 0.90], atol=1e-12)

# 3. 4-level permutation & partial-trace invariance check (B.5 Check 2)
th_g, th_e = 1.0, 1.0 + np.pi / 2.0
c_spin_outer = np.array([
    np.sqrt(0.2) / np.sqrt(2.0),
    np.sqrt(0.8) / np.sqrt(2.0),
    np.sqrt(0.2) * np.exp(1j * th_e) / np.sqrt(2.0),
    np.sqrt(0.8) * np.exp(1j * th_g) / np.sqrt(2.0),
], dtype=complex)

A_so = c_spin_outer.reshape(2, 2)
rho_s = A_so @ A_so.conj().T

perm = [0, 2, 1, 3]  # spin-outer -> valley-outer
A_vo = c_spin_outer[perm].reshape(2, 2)
rho_s_vo = A_vo.T @ A_vo.conj()

U_v = U[:, [1, 0]]  # reorder (g, e) -> (e, g)
psi_fixed = np.kron(np.eye(2), U_v) @ c_spin_outer
A_fix = psi_fixed.reshape(2, 2)
rho_s_fix = A_fix @ A_fix.conj().T

np.testing.assert_allclose(rho_s, rho_s_vo, atol=1e-14)
np.testing.assert_allclose(rho_s, rho_s_fix, atol=1e-14)
c_xy = 2.0 * abs(rho_s[1, 0])
np.testing.assert_allclose(c_xy, np.sqrt(0.68), atol=1e-14)

print(f"All Appendix B checks passed! (P_e={p:.2f}, P_bug={p_bug:.2f}, C_xy={c_xy:.6f})")
