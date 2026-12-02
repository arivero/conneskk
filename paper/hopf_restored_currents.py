"""Compare the singlet and triplet matter responses of result 112 with the full pencils of 97."""

import argparse
from math import log, pi, sqrt

import numpy as np
from scipy.linalg import eigh, solve

from dual_tensor_currents import WeakFit
from finite_flux_currents import neutral_pencil, radial_basis
from hopf_transverse_currents import HopfModel, fit
from weak_current_spectrum import charged_pencil


def restored_forms(point, model):
    metric_norm = 3 * model.i3
    radius = model.colour_radius(point["cv"])
    kinetic = np.diag([metric_norm, point["auxiliary_inverse_norm"], metric_norm])
    flux_vector = [1., 0., -1.]
    lock_vector = [3., -2., 0.]
    mass = (8 * metric_norm / radius**2) * np.outer(flux_vector, flux_vector)
    mass += model.lock_scale**2 * np.outer(lock_vector, lock_vector)
    return mass, kinetic


def show_spectrum(mass, kinetic, gap_squared):
    eigenvalues, modes = eigh(mass, kinetic)
    # The unbroken diagonal generator is an exact zero of the two squares.
    eigenvalues[0] = 0.
    residues = (np.array([1., 2., 0.]) @ modes)**2
    print("Singlet mass (TeV), triplet mass (TeV), singlet residue")
    for mass_squared, residue in zip(eigenvalues, residues):
        print(f"  {sqrt(mass_squared)/1000:.7f} {sqrt(mass_squared+gap_squared)/1000:.7f} {residue:.9f}")


def quadratic_response(mass, kinetic, current, momentum_squared):
    return current @ solve(mass + momentum_squared * kinetic, current, assume_a="pos")


def compare(point, model, epsilon, degree, gap_squared, *, slope_test=False):
    grid, stream, scalar, derivative, _ = radial_basis(-log(epsilon), degree)
    area_factor = 2 * pi * (grid.weights @ grid.f2)
    scale = sqrt(point["weak_area"] / area_factor)
    ratio, electric, magnetic, hopf = model.inputs(grid, scale, point["cv"], point["auxiliary_inverse_norm"])
    root = point["stiffness"]
    charged_mass, charged_kinetic, charged_sources, _ = charged_pencil(
        grid, stream, stiffness=root, circle_ratio=ratio, period=model.period,
        flux=electric, magnetic_flux=magnetic, hopf=hopf,
    )
    neutral_mass, neutral_kinetic, neutral_sources, photon = neutral_pencil(
        grid, scalar, derivative, root, ratio, model.period, electric, magnetic_flux=magnetic, hopf=hopf,
    )
    quark_minus_lepton_up = neutral_sources[:, 4] - neutral_sources[:, 0]
    quark_minus_lepton_down = neutral_sources[:, 5] - neutral_sources[:, 1]
    singlet = (quark_minus_lepton_up + quark_minus_lepton_down) / 2
    neutral_triplet = (quark_minus_lepton_up - quark_minus_lepton_down) / 2
    charged_raising = charged_sources[:, 1] - charged_sources[:, 0]

    print(f"epsilon={epsilon:.8g}, basis degree={degree}")
    if slope_test:
        momenta = (.5, 2.)
        weak_mass_squared = eigh(charged_mass, charged_kinetic, subset_by_index=(0, 0), eigvals_only=True)[0]/scale**2
        restored_mass, restored_kinetic = restored_forms(point, model)
        print("  t / Delta       neutral coefficient    charged coefficient")
    else:
        momenta = (.25, 1., 4.)
        print("  t / Delta       neutral ratio - 1      charged ratio - 1")
    for fraction in momenta:
        momentum = scale**2 * fraction * gap_squared
        shifted_momentum = momentum + scale**2 * gap_squared
        reference = quadratic_response(neutral_mass, neutral_kinetic, singlet, shifted_momentum)
        # The neutral pencil has explicitly removed the electromagnetic zero mode.
        reference += (2/3)**2 / (photon * shifted_momentum)
        neutral = quadratic_response(neutral_mass, neutral_kinetic, neutral_triplet, momentum)
        charged = quadratic_response(charged_mass, charged_kinetic, charged_raising, momentum) / 2
        if slope_test:
            propagator = restored_mass + (1 + fraction)*gap_squared*restored_kinetic
            hopf_amplitude = solve(propagator, [1., 2., 0.], assume_a="pos")[0]
            denominator = point["cv"] * weak_mass_squared * hopf_amplitude**2
        else:
            denominator = reference
        print(f"  {fraction:6.2f}          {(3*neutral-reference)/denominator:+.9e}       {(3*charged-reference)/denominator:+.9e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=8)
    args = parser.parse_args()
    if args.degree < 3:
        parser.error("The finite-current basis requires degree at least three.")
    model = HopfModel()
    point = fit(WeakFit(degree=args.degree), model)
    gap_squared = 8*pi/point["weak_area"]
    print(f"Angular threshold = {sqrt(gap_squared)/1000:.7f} TeV")
    show_spectrum(*restored_forms(point, model), gap_squared)
    compare(point, model, point["epsilon"], args.degree, gap_squared)
    compare(point, model, 1e-18, args.degree, gap_squared)
    q = 2*pi*model.tensor_coefficient
    weak_norm = 8*point["cv"]/(3*gap_squared) + (q + 25/q)/(48*pi**2)
    print(f"Predicted limiting charged coefficient = {18*weak_norm:.7f}")
    for epsilon in (1e-10, 1e-12):
        compare(point, model, epsilon, args.degree, gap_squared, slope_test=True)


if __name__ == "__main__":
    main()
