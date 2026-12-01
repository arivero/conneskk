"""Magnetic phase metric and fermion vertices with the electric surface phase pinned.

Run OPENBLAS_NUM_THREADS=1 python3 paper/magnetic_period_response.py --degree 8.
The two inputs are the finite weak inverses of Result 92 at 1/L = 500 GeV.
"""

import argparse
from math import sqrt

import numpy as np
from scipy.linalg import solve

from dual_tensor_currents import WeakFit, fit_at_mass
from finite_flux_currents import neutral_pencil, radial_basis


def magnetic_response(point, degree, period):
    grid, _, basis, derivative, _ = radial_basis(-np.log(point["epsilon"]), degree)
    gamma_m = point["magnetic_gamma"]
    mass, _, currents, _ = neutral_pencil(
        grid, basis, derivative, point["stiffness"], point["a/L"], period,
        point["gamma"], magnetic_flux=gamma_m,
    )
    f2, p = grid.f2, grid.p
    flux_density = (1 - p) * f2 / 4
    curvature = (p * grid.ut**2 + (1 - p)**2 * f2) / 2
    primitive = -7 * f2 + 4 * (p * (2 - p) + (1 - p)**2 * f2 / 2)
    # Inner product with the unit harmonic profile f^2, using dt/(D_b f^2).
    # Smooth polar primitives vanish at both poles, so int P_m' = 0.
    rotation = (grid.average * (primitive - 4 * curvature)) @ derivative
    vortex = -112 * (grid.average * flux_density) @ basis
    tensor_row = np.r_[rotation[1:], vortex, np.zeros(3 * degree)]
    cv, f_m = point["cv"], point["f_m"]
    mixing = (f_m / sqrt(cv)) * gamma_m * tensor_row
    if not np.isclose(cv * mixing[degree - 1], -14 * f_m**2, rtol=2e-8):
        raise ArithmeticError("Unit vortex connection must see magnetic charge fourteen.")
    compensator = solve(mass, -mixing, assume_a="pos")
    radius = sqrt(f_m**2 + cv * mixing @ compensator)
    induced = currents.T @ compensator
    # In the theta_e = 0 gauge, fixing u holds each ordinary mass phase fixed.
    axial = [(induced[right] - induced[left]) / radius
             for left, right in ((1, 2), (4, 6), (5, 7))]
    return radius, axial


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=8)
    args = parser.parse_args()
    fit = WeakFit(degree=args.degree)
    for point in fit_at_mass(fit, 500.0):
        radius, axial = magnetic_response(point, fit.degree, fit.period)
        ratio = point["f_e"] / (7 * point["f_m"])
        print(f"f_e/(7 f_m)={ratio:.7f}   F_mag={radius:.6f} GeV")
        print("g/m [electron, up, down] in 1/GeV:", *(f"{y:.9g}" for y in axial))


if __name__ == "__main__":
    main()
