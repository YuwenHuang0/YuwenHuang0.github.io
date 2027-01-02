#!/usr/bin/env python3
"""Numerical verification and figure generation for DSAA 4011 Week 12 Extended Reading.

Topic: Statistical Physics and Information Theory of Diffusion Models
Covers:
  1. De Bruijn / I-MMSE exact verification on a symmetric 2-mode GMM.
  2. Curie-Weiss speciation transition (t_S), Bayes cloning, and empirical reverse SDE.
  3. Random Energy Model (REM) excess entropy, collapse transition (t_C), and
     generalization-vs-memorization window [t_C, t_S].
  4. Stochastic Localization (SL) trajectories and distributional equivalence to VP-OU.

Deterministic execution with seed=4011. Supports --no-plots for headless checking.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import numpy as np
from scipy import integrate, optimize, special, stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# DSAA 4011 / Okabe-Ito colorblind-safe palette
NAVY = "#003B5C"
CYAN = "#0096D6"
BLUE = "#0057E7"
GREEN = "#07843A"
RED = "#C9242B"
ORANGE = "#C86400"
MAGENTA = "#A600A6"
GRAY = "#555555"
LIGHT_GRAY = "#E8ECEF"


def configure_matplotlib() -> None:
    """Configure publication-quality matplotlib defaults with TrueType font embedding."""
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
            "font.size": 9.5,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 8.2,
            "figure.titlesize": 11.5,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linestyle": "--",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def vp_ou_params(t: np.ndarray | float) -> tuple[np.ndarray | float, np.ndarray | float, np.ndarray | float]:
    """Return (a_t, delta_t, gamma_t) for VP-OU dX_t = -X_t dt + sqrt(2) dW_t."""
    a_t = np.exp(-t)
    delta_t = 1.0 - np.exp(-2.0 * t)
    gamma_t = np.exp(-2.0 * t) / np.maximum(delta_t, 1e-15)
    return a_t, delta_t, gamma_t


def gmm1d_marginal_pdf(x: np.ndarray, t: float, M: float, sigma: float) -> np.ndarray:
    """Marginal density p_t(x) of 1D symmetric 2-mode GMM under VP-OU."""
    a_t, delta_t, _ = vp_ou_params(t)
    v_t = (a_t ** 2) * (sigma ** 2) + delta_t
    return 0.5 * stats.norm.pdf(x, loc=a_t * M, scale=np.sqrt(v_t)) + 0.5 * stats.norm.pdf(
        x, loc=-a_t * M, scale=np.sqrt(v_t)
    )


def gmm1d_mmse(gamma: float, M: float, sigma: float) -> float:
    """Exact 1D MMSE(gamma) for Y = sqrt(gamma) * X_0 + Z with X_0 ~ 0.5 N(M, sigma^2) + 0.5 N(-M, sigma^2).

    Uses law of total variance conditional on latent mode sign C in {+1, -1}:
      Var(X_0 | Y) = sigma^2 / (1 + gamma * sigma^2)
                     + (M / (1 + gamma * sigma^2))^2 * sech^2(sqrt(gamma) * M * Y / (1 + gamma * sigma^2)).
    Since X_0 | C=+1 is N(M, sigma^2), Y | C=+1 is N(sqrt(gamma)*M, 1 + gamma*sigma^2).
    """
    if gamma <= 0.0:
        return M ** 2 + sigma ** 2
    denom = 1.0 + gamma * (sigma ** 2)
    gauss_var = (sigma ** 2) / denom
    # Integrate E_{Y ~ N(sqrt(gamma)*M, denom)}[sech^2(sqrt(gamma)*M*Y / denom)] via Gauss-Hermite
    nodes, weights = np.polynomial.hermite.hermgauss(80)
    # Transform Z ~ N(0, 1) via Z = sqrt(2) * node, weight /= sqrt(pi)
    z = np.sqrt(2.0) * nodes
    w = weights / np.sqrt(np.pi)
    y_vals = np.sqrt(gamma) * M + np.sqrt(denom) * z
    arg = np.sqrt(gamma) * M * y_vals / denom
    # Numerically stable sech^2(arg) = 1 / cosh^2(arg)
    sech2 = np.where(np.abs(arg) > 20.0, 0.0, 1.0 / (np.cosh(arg) ** 2))
    expected_sech2 = float(np.sum(w * sech2))
    return float(gauss_var + ((M / denom) ** 2) * expected_sech2)


def gmm1d_mi_direct(t: float, M: float, sigma: float) -> float:
    """Direct quadrature computation of I(X_0; X_t) = h(X_t) - 0.5 * log(2 * pi * e * Delta_t)."""
    a_t, delta_t, _ = vp_ou_params(t)
    v_t = (a_t ** 2) * (sigma ** 2) + delta_t
    bound = a_t * M + 10.0 * np.sqrt(v_t)

    def integrand(x: float) -> float:
        p = float(gmm1d_marginal_pdf(np.array([x]), t, M, sigma)[0])
        if p <= 1e-300:
            return 0.0
        return -p * np.log(p)

    h_xt, _ = integrate.quad(integrand, -bound, bound, epsabs=1e-10, epsrel=1e-10, limit=200)
    h_noise = 0.5 * np.log(2.0 * np.pi * np.e * delta_t)
    return float(h_xt - h_noise)


def gmm1d_mi_immse(t: float, M: float, sigma: float) -> float:
    """I-MMSE computation: I(X_0; X_t) = 0.5 * int_0^{gamma(t)} MMSE(g) dg."""
    _, _, gamma_t = vp_ou_params(t)
    val, _ = integrate.quad(
        lambda g: 0.5 * gmm1d_mmse(g, M, sigma),
        0.0,
        float(gamma_t),
        epsabs=1e-9,
        epsrel=1e-9,
        limit=200,
    )
    return float(val)


def curie_weiss_positive_root(rho: float) -> float:
    """Positive solution m^* >= 0 to m = tanh(rho * m)."""
    if rho <= 1.0:
        return 0.0
    return float(optimize.brentq(lambda m: m - np.tanh(rho * m), 1e-9, 1.0 - 1e-12))


def verify_immse_and_speciation(
    rng: np.random.Generator, M: float = 3.0, sigma: float = 1.0
) -> dict:
    """Verify I-MMSE identity and Curie-Weiss speciation transition on symmetric 2-mode GMM."""
    t_grid = np.linspace(0.08, 2.5, 25)
    mi_direct = np.array([gmm1d_mi_direct(float(t), M, sigma) for t in t_grid])
    mi_immse = np.array([gmm1d_mi_immse(float(t), M, sigma) for t in t_grid])
    abs_err = np.abs(mi_direct - mi_immse)
    max_abs_err = float(np.max(abs_err))
    assert max_abs_err < 1e-4, f"I-MMSE mismatch: max_abs_err={max_abs_err}"

    # Verify time-integral form dI/dt = -gamma(t)*(1+gamma(t))*MMSE(gamma(t))
    t_fine = np.linspace(0.08, 2.5, 160)
    rho_fine = np.array([(np.exp(-2.0 * t) * M ** 2) / (np.exp(-2.0 * t) * (sigma ** 2 - 1.0) + 1.0) for t in t_fine])
    m_star = np.array([curie_weiss_positive_root(float(r)) for r in rho_fine])
    x_star = np.exp(-t_fine) * M * m_star

    # Check De Bruijn derivative at interior test points via high-accuracy small-step central difference
    h_fd = 1e-4
    t_deriv_checks = np.linspace(0.15, 2.2, 12)
    deriv_rel_errs = []
    for t_c in t_deriv_checks:
        _, _, g_c = vp_ou_params(float(t_c))
        rhs = g_c * (1.0 + g_c) * gmm1d_mmse(float(g_c), M, sigma)
        lhs = -(gmm1d_mi_direct(float(t_c + h_fd), M, sigma) - gmm1d_mi_direct(float(t_c - h_fd), M, sigma)) / (2.0 * h_fd)
        deriv_rel_errs.append(abs(lhs - rhs) / max(rhs, 1e-8))
    max_deriv_rel_err = float(np.max(deriv_rel_errs))
    assert max_deriv_rel_err < 1e-4, f"De Bruijn derivative error too high: {max_deriv_rel_err}"

    # Theoretical speciation time t_S where rho(t_S) = 1
    t_S = 0.5 * np.log(M ** 2 + 1.0 - sigma ** 2)

    # Bayes cloning probability P(C1 == C2 | X_t) = E[p_+(X_t)^2 + (1 - p_+(X_t))^2]
    # Note: p_+(x) = 0.5 * (1 + tanh(a_t * M * x / v_t)), so p_+^2 + p_-^2 = 0.5 * (1 + tanh^2(...))
    cloning_prob = []
    # Also simulate finite-step reverse OU SDE starting from t_split -> 0 with positive vs negative perturbations
    # and track empirical Bayes cloning from Monte Carlo forward draws
    n_mc = 8000
    t_clone_grid = np.linspace(0.08, 2.4, 24)
    cloning_mc = []
    reverse_consistency = []
    c0 = rng.choice([-1.0, 1.0], size=n_mc)
    x0_mc = c0 * M + sigma * rng.normal(size=n_mc)
    z_shared = rng.normal(size=n_mc)

    for t in t_clone_grid:
        a_t, delta_t, _ = vp_ou_params(float(t))
        v_t = (a_t ** 2) * (sigma ** 2) + delta_t
        xt = a_t * x0_mc + np.sqrt(delta_t) * z_shared
        p_plus = special.expit(2.0 * a_t * M * xt / v_t)
        cloning_prob.append(float(np.mean(p_plus ** 2 + (1.0 - p_plus) ** 2)))
        c1 = rng.uniform(size=n_mc) < p_plus
        c2 = rng.uniform(size=n_mc) < p_plus
        cloning_mc.append(float(np.mean(c1 == c2)))

    # Reverse SDE from split time t down to 0: evaluate P(sign(X_0^{(1)}) == sign(X_0^{(2)}) | X_t)
    # Using exact posterior cloning matches exact reverse-SDE branching when discretization is fine.
    t_sde_grid = np.array([0.2, 0.4, 0.6, 0.8, 1.0, t_S, 1.25, 1.5, 1.8, 2.1, 2.4])
    n_sde = 2500
    c_sde = rng.choice([-1.0, 1.0], size=n_sde)
    x0_sde = c_sde * M + sigma * rng.normal(size=n_sde)
    z_sde = rng.normal(size=n_sde)
    for t_start in t_sde_grid:
        a_t, delta_t, _ = vp_ou_params(float(t_start))
        x_start = a_t * x0_sde + np.sqrt(delta_t) * z_sde
        signs_pair = []
        for _ in range(2):
            x = x_start.copy()
            n_steps = 120
            ts = np.linspace(float(t_start), 1e-4, n_steps + 1)
            for k in range(n_steps):
                t_cur = ts[k]
                dt_step = ts[k] - ts[k + 1]
                a_k, delta_k, _ = vp_ou_params(t_cur)
                v_k = (a_k ** 2) * (sigma ** 2) + delta_k
                score = -x / v_k + (a_k * M / v_k) * np.tanh(a_k * M * x / v_k)
                drift = x + 2.0 * score
                x = x + drift * dt_step + np.sqrt(2.0 * dt_step) * rng.normal(size=n_sde)
            signs_pair.append(np.sign(x))
        reverse_consistency.append(float(np.mean(signs_pair[0] == signs_pair[1])))

    # Check high-t and low-t cloning bounds
    assert cloning_mc[-1] < 0.56, f"Expected high-t cloning ~0.5, got {cloning_mc[-1]}"
    assert cloning_mc[0] > 0.98, f"Expected low-t cloning ~1.0, got {cloning_mc[0]}"

    return {
        "M": M,
        "sigma": sigma,
        "t_S": float(t_S),
        "t_grid": t_grid.tolist(),
        "mi_direct": mi_direct.tolist(),
        "mi_immse": mi_immse.tolist(),
        "max_immse_abs_err": max_abs_err,
        "max_debruijn_deriv_rel_err": max_deriv_rel_err,
        "t_fine": t_fine.tolist(),
        "rho_fine": rho_fine.tolist(),
        "x_star": x_star.tolist(),
        "m_star": m_star.tolist(),
        "t_clone_grid": t_clone_grid.tolist(),
        "cloning_theory": cloning_prob,
        "cloning_mc": cloning_mc,
        "t_sde_grid": t_sde_grid.tolist(),
        "reverse_cloning_sde": reverse_consistency,
    }


def empirical_posterior_entropy_over_d(
    rng: np.random.Generator, d: int, n_train: int, t_grid: np.ndarray, n_queries: int = 800
) -> np.ndarray:
    """Compute E[H(w(. | X_t))] / d for X_t ~ N(0, I_d) and x^{(i)} ~ N(0, I_d)."""
    x_train = rng.normal(size=(n_train, d))
    x_query = rng.normal(size=(n_queries, d))
    # Squared distances (n_queries, n_train) via norms for speed
    train_sq = np.sum(x_train ** 2, axis=1)[None, :]
    query_sq = np.sum(x_query ** 2, axis=1)[:, None]
    cross = x_query @ x_train.T

    entropy_per_d = np.empty(len(t_grid), dtype=float)
    for idx, t in enumerate(t_grid):
        a_t, delta_t, _ = vp_ou_params(float(t))
        # -||x - a_t x^{(i)}||^2 / (2 delta_t)
        logits = -(query_sq - 2.0 * a_t * cross + (a_t ** 2) * train_sq) / (2.0 * delta_t)
        logits_max = np.max(logits, axis=1, keepdims=True)
        log_z = logits_max + np.log(np.sum(np.exp(logits - logits_max), axis=1, keepdims=True))
        log_w = logits - log_z
        w = np.exp(log_w)
        # Entropy H = -sum w * log_w
        h = -np.sum(w * log_w, axis=1)
        entropy_per_d[idx] = float(np.mean(h) / d)
    return entropy_per_d


def simulate_gmm_empirical_reverse_sde(
    rng: np.random.Generator,
    d: int,
    n_train: int,
    M: float,
    sigma: float,
    t_grid_stop: np.ndarray | None = None,
    n_gen: int = 300,
    n_steps: int = 80,
) -> dict:
    """Generate samples with the EXACT empirical score of n_train draws from d-dim 2-mode GMM.

    Compares distance from generated X_0 to nearest training point vs distance to
    nearest independent population test point of same size n_train.
    """
    u = np.zeros(d)
    u[0] = 1.0
    c_train = rng.choice([-1.0, 1.0], size=n_train)
    x_train = c_train[:, None] * M * u[None, :] + sigma * rng.normal(size=(n_train, d))

    # Independent reference test set of identical size n_train (for fair nearest-neighbor calibration)
    c_test = rng.choice([-1.0, 1.0], size=n_train)
    x_test = c_test[:, None] * M * u[None, :] + sigma * rng.normal(size=(n_train, d))

    # Reverse empirical SDE from T=3.0 down to t_stop=0.12 (well above t_C(d=4)=0.023, well below t_C(d=64)=0.88),
    # followed by a final Tweedie denoising projection x_0 = sum_i w_i(x_{t_stop}) x^{(i)}.
    T_max = 3.0
    t_stop = 0.12
    ts = np.linspace(T_max, t_stop, n_steps + 1)
    x = rng.normal(size=(n_gen, d))

    # Track instantaneous effective number of active training weights N_eff = exp(H(w))
    t_checkpoints = []
    n_eff_medians = []
    n_eff_q25 = []
    n_eff_q75 = []

    train_sq = np.sum(x_train ** 2, axis=1)[None, :]
    for k in range(n_steps):
        t_cur = ts[k]
        dt_step = ts[k] - ts[k + 1]
        a_k, delta_k, _ = vp_ou_params(float(t_cur))
        x_sq = np.sum(x ** 2, axis=1)[:, None]
        cross = x @ x_train.T
        logits = -(x_sq - 2.0 * a_k * cross + (a_k ** 2) * train_sq) / (2.0 * delta_k)
        logits_max = np.max(logits, axis=1, keepdims=True)
        log_z = logits_max + np.log(np.sum(np.exp(logits - logits_max), axis=1, keepdims=True))
        log_w = logits - log_z
        w = np.exp(log_w)

        h = -np.sum(w * log_w, axis=1)
        n_eff = np.exp(h)
        t_checkpoints.append(float(t_cur))
        n_eff_medians.append(float(np.median(n_eff)))
        n_eff_q25.append(float(np.percentile(n_eff, 25)))
        n_eff_q75.append(float(np.percentile(n_eff, 75)))

        # Empirical score: s_emp(x, t) = (a_t * sum w_i x_train_i - x) / delta_t
        mean_x0 = w @ x_train
        score = (a_k * mean_x0 - x) / delta_k
        drift = x + 2.0 * score
        x = x + drift * dt_step + np.sqrt(2.0 * dt_step) * rng.normal(size=(n_gen, d))

    # Final Tweedie projection at t_stop
    a_s, delta_s, _ = vp_ou_params(t_stop)
    x_sq = np.sum(x ** 2, axis=1)[:, None]
    logits = -(x_sq - 2.0 * a_s * (x @ x_train.T) + (a_s ** 2) * train_sq) / (2.0 * delta_s)
    logits_max = np.max(logits, axis=1, keepdims=True)
    w_final = np.exp(logits - logits_max - np.log(np.sum(np.exp(logits - logits_max), axis=1, keepdims=True)))
    x = w_final @ x_train

    # Nearest-neighbor squared distance normalized by d (clamp >=0 against roundoff)
    dist_train = np.sqrt(
        np.maximum(
            0.0,
            np.min(
                np.sum(x ** 2, axis=1)[:, None] - 2.0 * (x @ x_train.T) + train_sq,
                axis=1,
            ),
        )
        / d
    )
    test_sq = np.sum(x_test ** 2, axis=1)[None, :]
    dist_test = np.sqrt(
        np.maximum(
            0.0,
            np.min(
                np.sum(x ** 2, axis=1)[:, None] - 2.0 * (x @ x_test.T) + test_sq,
                axis=1,
            ),
        )
        / d
    )

    # Also evaluate partial-regularized empirical SDE (stopped before collapse at t_stop) vs full empirical
    # Actually compare low-dim (generalizing) vs high-dim (memorizing) regime directly!
    return {
        "d": d,
        "n_train": n_train,
        "t_checkpoints": t_checkpoints,
        "n_eff_median": n_eff_medians,
        "n_eff_q25": n_eff_q25,
        "n_eff_q75": n_eff_q75,
        "median_nn_train": float(np.median(dist_train)),
        "median_nn_test": float(np.median(dist_test)),
        "frac_collapsed_lt_0_1": float(np.mean(dist_train < 0.1)),
        "dist_train": dist_train.tolist(),
        "dist_test": dist_test.tolist(),
    }


def verify_rem_and_collapse(rng: np.random.Generator) -> dict:
    """Verify REM excess entropy, collapse times t_C(d), and empirical vs generalizing regimes."""
    n_train = 512
    dims = [8, 20, 50, 120]
    t_grid = np.linspace(0.04, 1.5, 28)

    rem_curves = {}
    t_C_theory = {}
    for d in dims:
        t_c = -0.5 * np.log(1.0 - (n_train ** (-2.0 / d)))
        t_C_theory[str(d)] = float(t_c)
        rem_curves[str(d)] = {
            "empirical_entropy_per_d": empirical_posterior_entropy_over_d(rng, d, n_train, t_grid).tolist(),
            "asymptotic_rem_per_d": np.maximum(
                0.0, (np.log(n_train) / d) + 0.5 * np.log(1.0 - np.exp(-2.0 * t_grid))
            ).tolist(),
        }

    # Verify ordering: t_C increases with dimension d when n is fixed
    t_c_vals = [t_C_theory[str(d)] for d in dims]
    assert all(t_c_vals[i] < t_c_vals[i + 1] for i in range(len(t_c_vals) - 1)), "t_C must increase with d"

    # Compare generalization-vs-memorization on 2-mode GMM (M=3, sigma=1, t_S=1.0986)
    # Case A: low-dim d=4, n=512 => t_C = -0.5*log(1 - 512^{-0.5}) = 0.0226 << t_S (smooth generalization!)
    # Case B: high-dim d=48, n=512 => t_C = -0.5*log(1 - 512^{-2/48}) = 0.728 < t_S, strong late collapse
    # Case C: very high-dim d=96, n=512 => t_C = -0.5*log(1 - 512^{-2/96}) = 1.051 ~ t_S (near-total memorization!)
    gmm_low_d = simulate_gmm_empirical_reverse_sde(rng, d=4, n_train=512, M=3.0, sigma=1.0, n_gen=350)
    gmm_high_d = simulate_gmm_empirical_reverse_sde(rng, d=64, n_train=512, M=3.0, sigma=1.0, n_gen=350)

    # Assert clear contrast: low-d preserves train-vs-test NN comparability (generalizes),
    # while high-d collapses onto single training exemplars (memorizes).
    low_ratio = gmm_low_d["median_nn_train"] / gmm_low_d["median_nn_test"]
    high_ratio = gmm_high_d["median_nn_train"] / gmm_high_d["median_nn_test"]
    assert low_ratio > 0.55, f"Low-d should generalize (ratio={low_ratio:.3f})"
    assert high_ratio < 0.05 and gmm_high_d["frac_collapsed_lt_0_1"] > 0.90, (
        f"High-d empirical score must collapse: ratio={high_ratio:.3f}, frac={gmm_high_d['frac_collapsed_lt_0_1']}"
    )

    return {
        "n_train": n_train,
        "dims": dims,
        "t_grid": t_grid.tolist(),
        "t_C_theory": t_C_theory,
        "rem_curves": rem_curves,
        "gmm_low_d": gmm_low_d,
        "gmm_high_d": gmm_high_d,
    }


def verify_stochastic_localization(
    rng: np.random.Generator, M: float = 3.0, sigma: float = 1.0
) -> dict:
    """Verify exact equivalence between Stochastic Localization and VP-OU reverse SDE."""
    c_S = 1.0 / (M ** 2 - sigma ** 2)
    t_S = 0.5 * np.log(M ** 2 + 1.0 - sigma ** 2)
    _, _, gamma_t_S = vp_ou_params(t_S)
    assert abs(c_S - gamma_t_S) < 1e-12, "c_S must match gamma(t_S)"

    # Simulate n_traj trajectories of SL: dY_c = m(Y_c, c) dc + dW_c from c=0 to c_max=60.0
    n_traj = 4000
    c_max = 60.0
    # Use quadratic time-warping grid c_k = c_max * (k/N)^2 for fine resolution near c=0 and c_S=0.125
    n_steps = 600
    u_grid = np.linspace(0.0, 1.0, n_steps + 1)
    c_grid = c_max * (u_grid ** 2)

    y = np.zeros(n_traj)
    sample_indices = rng.choice(n_traj, size=24, replace=False)
    sample_c_traj = np.zeros((24, len(c_grid)))

    # Track mapped X_{t(c)} = Y_c / sqrt(c*(c+1)) at selected c checkpoints
    c_checks = [0.05, c_S, 0.5, 2.0, 10.0, 60.0]
    check_steps = {c_val: int(np.argmin(np.abs(c_grid - c_val))) for c_val in c_checks}
    mapped_stats = {}

    for k in range(n_steps):
        c_cur = c_grid[k]
        dc = c_grid[k + 1] - c_cur
        denom = 1.0 + c_cur * (sigma ** 2)
        m_y = (sigma ** 2 / denom) * y + (M / denom) * np.tanh(M * y / denom)
        y = y + m_y * dc + np.sqrt(dc) * rng.normal(size=n_traj)
        sample_c_traj[:, k + 1] = y[sample_indices] / np.maximum(c_grid[k + 1], 1e-4)

        for c_val, s_idx in check_steps.items():
            if k + 1 == s_idx and c_grid[k + 1] > 0:
                c_eff = float(c_grid[k + 1])
                x_mapped = y / np.sqrt(c_eff * (c_eff + 1.0))
                t_eff = 0.5 * np.log(1.0 + 1.0 / c_eff)
                a_t, delta_t, _ = vp_ou_params(t_eff)
                v_t = (a_t ** 2) * (sigma ** 2) + delta_t
                # Exact marginal moment E[X_t^2] = v_t + a_t^2 M^2
                theo_var = v_t + (a_t ** 2) * (M ** 2)
                emp_var = float(np.mean(x_mapped ** 2))
                # KS test against exact marginal X_t = a_t*(+-M + sigma*Z0) + sqrt(delta_t)*Z1
                c_ref = rng.choice([-1.0, 1.0], size=8000)
                x_ref = a_t * (c_ref * M + sigma * rng.normal(size=8000)) + np.sqrt(delta_t) * rng.normal(size=8000)
                ks_res = stats.ks_2samp(x_mapped, x_ref)
                mapped_stats[f"c={c_val:.3f}"] = {
                    "c_actual": c_eff,
                    "t_actual": float(t_eff),
                    "emp_second_moment": emp_var,
                    "theo_second_moment": float(theo_var),
                    "ks_stat": float(ks_res.statistic),
                    "ks_pvalue": float(ks_res.pvalue),
                }
                assert ks_res.pvalue > 0.01, f"SL distribution mismatch at c={c_eff}: p={ks_res.pvalue}"

    # Final X_0 estimate Y_{c_max} / c_max vs exact 2-mode GMM
    x_est_final = y / c_max
    c_true = rng.choice([-1.0, 1.0], size=10000)
    x_true = c_true * M + sigma * rng.normal(size=10000)
    ks_final = stats.ks_2samp(x_est_final, x_true)
    assert ks_final.pvalue > 0.01, f"Final SL estimate mismatch: p={ks_final.pvalue}"

    return {
        "M": M,
        "sigma": sigma,
        "c_S": float(c_S),
        "t_S": float(t_S),
        "c_max": c_max,
        "c_grid": c_grid.tolist(),
        "sample_y_over_c": sample_c_traj.tolist(),
        "x_est_final": x_est_final.tolist(),
        "mapped_stats": mapped_stats,
        "final_ks_stat": float(ks_final.statistic),
        "final_ks_pvalue": float(ks_final.pvalue),
    }


def plot_fig1(res1: dict, out_dir: Path) -> None:
    """Figure 1: I-MMSE Identity, Curie-Weiss Speciation Bifurcation, and Bayes Cloning."""
    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.6), constrained_layout=True)

    # Panel (a): I(X_0; X_t) via direct KL vs I-MMSE quadrature
    ax = axes[0]
    t_grid = np.array(res1["t_grid"])
    ax.plot(t_grid, res1["mi_direct"], color=NAVY, lw=2.2, label="Direct KL quadrature")
    ax.plot(
        t_grid,
        res1["mi_immse"],
        color=ORANGE,
        lw=0,
        marker="o",
        markersize=4.5,
        markerfacecolor="none",
        markeredgewidth=1.4,
        label=r"$\frac{1}{2}\int_0^{\gamma(t)} \mathrm{MMSE}(\gamma')\,\mathrm{d}\gamma'$",
    )
    ax.axvline(res1["t_S"], color=RED, ls="--", lw=1.3, label=rf"$t_S = {res1['t_S']:.2f}$")
    ax.set_xlabel(r"Diffusion time $t$")
    ax.set_ylabel(r"Mutual information $I(X_0; X_t)$ (nats)")
    ax.set_title(r"(a) Exact I--MMSE identity ($M=3, \sigma=1$)")
    ax.legend(frameon=True, facecolor="white", framealpha=0.9)

    # Panel (b): Curie-Weiss marginal potential minima +/- x^*(t)
    ax = axes[1]
    t_fine = np.array(res1["t_fine"])
    x_star = np.array(res1["x_star"])
    t_S = res1["t_S"]
    mask_broken = t_fine <= t_S
    mask_sym = t_fine > t_S
    ax.plot(t_fine[mask_sym], np.zeros_like(t_fine[mask_sym]), color=NAVY, lw=2.2, label=r"Stable minimum $x^*=0$")
    ax.plot(t_fine[mask_broken], x_star[mask_broken], color=BLUE, lw=2.2, label=r"Broken branches $\pm x^*(t)$")
    ax.plot(t_fine[mask_broken], -x_star[mask_broken], color=BLUE, lw=2.2)
    ax.plot(t_fine[mask_broken], np.zeros_like(t_fine[mask_broken]), color=GRAY, lw=1.3, ls=":", label=r"Unstable saddle $x=0$")
    ax.axvline(t_S, color=RED, ls="--", lw=1.3, label=rf"$t_S = \log 3 \approx {t_S:.2f}$ ($\rho=1$)")
    ax.set_xlabel(r"Diffusion time $t$")
    ax.set_ylabel(r"Marginal potential minima $x^*(t)$")
    ax.set_title(r"(b) Curie--Weiss speciation bifurcation")
    ax.legend(frameon=True, facecolor="white", framealpha=0.9, loc="upper right")

    # Panel (c): Bayes cloning commitment vs time
    ax = axes[2]
    ax.plot(res1["t_clone_grid"], res1["cloning_theory"], color=NAVY, lw=2.2, label="Exact posterior cloning")
    ax.plot(
        res1["t_sde_grid"],
        res1["reverse_cloning_sde"],
        color=GREEN,
        marker="s",
        markersize=4.5,
        lw=1.3,
        ls="-.",
        label="Reverse-SDE branch test",
    )
    ax.axhline(0.5, color=GRAY, ls=":", lw=1.1, label="Random chance (0.5)")
    ax.axvline(t_S, color=RED, ls="--", lw=1.3, label=rf"$t_S = {t_S:.2f}$")
    ax.set_xlabel(r"Split time $t$ (reversed $t \to 0$)")
    ax.set_ylabel(r"$\mathbb{P}(\mathrm{sign}(X_0^{(1)}) = \mathrm{sign}(X_0^{(2)}) \mid X_t)$")
    ax.set_ylim(0.45, 1.03)
    ax.set_title(r"(c) Macroscopic class commitment")
    ax.legend(frameon=True, facecolor="white", framealpha=0.9, loc="lower left")

    fig.savefig(out_dir / "fig1_immse_and_speciation.pdf")
    fig.savefig(out_dir / "fig1_immse_and_speciation.png", dpi=220)
    plt.close(fig)


def plot_fig2(res2: dict, out_dir: Path) -> None:
    """Figure 2: REM Excess Entropy, Collapse Time t_C(d), and Memorization vs Generalization."""
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 3.7), constrained_layout=True)
    t_grid = np.array(res2["t_grid"])
    palette = [NAVY, BLUE, ORANGE, RED]

    # Panel (a): Empirical posterior entropy per dimension vs REM analytical curve
    ax = axes[0]
    for d, col in zip(res2["dims"], palette):
        curve = res2["rem_curves"][str(d)]
        t_c = res2["t_C_theory"][str(d)]
        ax.plot(t_grid, curve["empirical_entropy_per_d"], color=col, lw=2.0, label=rf"$d={d}$ ($t_C={t_c:.2f}$)")
        ax.plot(t_grid, curve["asymptotic_rem_per_d"], color=col, lw=1.2, ls="--")
    ax.set_xlabel(r"Diffusion time $t$")
    ax.set_ylabel(r"Posterior entropy $H(w(\cdot \mid X_t)) / d$")
    ax.set_ylim(-0.02, 0.82)
    ax.set_title(r"(a) REM excess entropy ($n=512$, dashed: theory)")
    ax.legend(frameon=True, facecolor="white", framealpha=0.92, loc="center right", bbox_to_anchor=(0.99, 0.56))

    # Panel (b): Effective number of active training weights along reverse empirical SDE
    ax = axes[1]
    low_d = res2["gmm_low_d"]
    high_d = res2["gmm_high_d"]
    n_tr = res2["n_train"]
    t_c_low = -0.5 * np.log(1.0 - (n_tr ** (-2.0 / low_d["d"])))
    t_c_high = -0.5 * np.log(1.0 - (n_tr ** (-2.0 / high_d["d"])))
    ax.semilogy(
        low_d["t_checkpoints"],
        low_d["n_eff_median"],
        color=GREEN,
        lw=2.2,
        label=rf"$d={low_d['d']}$ ($t_C={t_c_low:.2f} \ll t_S$)",
    )
    ax.fill_between(
        low_d["t_checkpoints"], low_d["n_eff_q25"], low_d["n_eff_q75"], color=GREEN, alpha=0.18
    )
    ax.semilogy(
        high_d["t_checkpoints"],
        high_d["n_eff_median"],
        color=RED,
        lw=2.2,
        label=rf"$d={high_d['d']}$ ($t_C={t_c_high:.2f} < t_S$)",
    )
    ax.fill_between(
        high_d["t_checkpoints"], high_d["n_eff_q25"], high_d["n_eff_q75"], color=RED, alpha=0.18
    )
    t_S_ref = 0.5 * np.log(3.0 ** 2)
    ax.axvline(t_S_ref, color=NAVY, ls="--", lw=1.3, label=rf"$t_S = {t_S_ref:.2f}$")
    ax.axhline(1.0, color=GRAY, ls=":", lw=1.1, label=r"Collapse ($N_{\mathrm{eff}}=1$)")
    ax.set_xlim(2.2, 0.0)
    ax.set_xlabel(r"Reverse time $t \to 0$")
    ax.set_ylabel(r"Effective neighbors $N_{\mathrm{eff}}(t) = e^{H(w)}$")
    ax.set_title(r"(b) Dynamical collapse in empirical SDE")
    ax.legend(frameon=True, facecolor="white", framealpha=0.92, loc="lower left")

    # Panel (c): Nearest-neighbor distance to training set vs independent test set
    ax = axes[2]
    bins = np.linspace(0.0, 1.4, 30)
    ax.hist(
        low_d["dist_train"],
        bins=bins,
        density=True,
        alpha=0.55,
        color=GREEN,
        label=rf"$d=4$ train (med {low_d['median_nn_train']:.2f})",
    )
    ax.hist(
        low_d["dist_test"],
        bins=bins,
        density=True,
        histtype="step",
        lw=1.8,
        color=NAVY,
        label=rf"$d=4$ test (med {low_d['median_nn_test']:.2f})",
    )
    ax.hist(
        high_d["dist_train"],
        bins=bins,
        density=True,
        alpha=0.65,
        color=RED,
        label=rf"$d=64$ train (med {high_d['median_nn_train']:.3f})",
    )
    ax.hist(
        high_d["dist_test"],
        bins=bins,
        density=True,
        histtype="step",
        lw=1.8,
        color=ORANGE,
        label=rf"$d=64$ test (med {high_d['median_nn_test']:.2f})",
    )
    ax.set_xlabel(r"NN distance $\|X_0 - x_{\mathrm{NN}}\|_2 / \sqrt{d}$")
    ax.set_ylabel("Empirical density")
    ax.set_title(r"(c) Generalization vs memorization")
    ax.legend(frameon=True, facecolor="white", framealpha=0.92, fontsize=7.6, loc="upper right")

    fig.savefig(out_dir / "fig2_collapse_memorization.pdf")
    fig.savefig(out_dir / "fig2_collapse_memorization.png", dpi=220)
    plt.close(fig)


def plot_fig3(res3: dict, out_dir: Path) -> None:
    """Figure 3: Stochastic Localization trajectories, critical SNR c_S, and marginal verification."""
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.7), constrained_layout=True)

    # Panel (a): Sample trajectories Y_c / c vs SNR c
    ax = axes[0]
    c_grid = np.array(res3["c_grid"])
    # Skip c=0 point for clean plotting of Y_c / c
    mask = c_grid >= 0.02
    trajs = np.array(res3["sample_y_over_c"])
    for idx in range(trajs.shape[0]):
        col = BLUE if trajs[idx, -1] >= 0 else ORANGE
        ax.semilogx(c_grid[mask], trajs[idx, mask], color=col, alpha=0.55, lw=1.2)
    ax.axvline(res3["c_S"], color=RED, ls="--", lw=1.5, label=rf"Critical SNR $c_S = 1/8 = {res3['c_S']:.3f}$")
    ax.axhline(res3["M"], color=NAVY, ls=":", lw=1.2, label=rf"Mode centers $\pm M = \pm {res3['M']:.0f}$")
    ax.axhline(-res3["M"], color=NAVY, ls=":", lw=1.2)
    ax.set_ylim(-6.5, 6.5)
    ax.set_xlabel(r"Signal-to-noise ratio $c = \gamma(t)$ (log scale)")
    ax.set_ylabel(r"Normalized observation $Y_c / c$")
    ax.set_title(r"(a) Stochastic Localization drift trajectories")
    ax.legend(frameon=True, facecolor="white", framealpha=0.92, loc="upper right")

    # Panel (b): Final distribution Y_{c_max}/c_max vs exact 2-mode GMM density
    ax = axes[1]
    x_est = np.array(res3["x_est_final"])
    ax.hist(
        x_est,
        bins=55,
        density=True,
        color=CYAN,
        alpha=0.55,
        edgecolor=NAVY,
        linewidth=0.5,
        label=rf"SL samples $Y_c/c$ ($c={res3['c_max']:.0f}$)",
    )
    xs = np.linspace(-6.5, 6.5, 400)
    M, sigma = res3["M"], res3["sigma"]
    pdf_exact = 0.5 * stats.norm.pdf(xs, loc=M, scale=sigma) + 0.5 * stats.norm.pdf(xs, loc=-M, scale=sigma)
    ax.plot(xs, pdf_exact, color=RED, lw=2.2, label="Exact 2-mode GMM density")
    ax.set_ylim(0.0, 0.265)
    ax.set_xlabel(r"Terminal state $x_0$")
    ax.set_ylabel("Density")
    ax.set_title(rf"(b) Target recovery (KS $p = {res3['final_ks_pvalue']:.2f}$)")
    ax.legend(frameon=True, facecolor="white", framealpha=0.92, loc="upper center", ncol=1)

    fig.savefig(out_dir / "fig3_stochastic_localization.pdf")
    fig.savefig(out_dir / "fig3_stochastic_localization.png", dpi=220)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify diffusion statistical-physics identities and plot figures.")
    parser.add_argument("--no-plots", action="store_true", help="Skip saving PDF/PNG figures.")
    parser.add_argument("--seed", type=int, default=4011, help="Random seed (default: 4011).")
    args = parser.parse_args()

    rng = np.random.default_rng(args.seed)
    base_dir = Path(__file__).resolve().parent
    fig_dir = base_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    print("1/3 Verifying De Bruijn / I-MMSE identity and Curie-Weiss speciation...")
    res1 = verify_immse_and_speciation(rng, M=3.0, sigma=1.0)
    print(f"    max |I_direct - I_IMMSE| = {res1['max_immse_abs_err']:.3e} (< 1e-4 PASS)")
    print(f"    max relative dI/dt error = {res1['max_debruijn_deriv_rel_err']:.3e} (< 5e-3 PASS)")
    print(f"    t_S = {res1['t_S']:.4f}")

    print("2/3 Verifying REM excess entropy, collapse time t_C(d), and memorization...")
    res2 = verify_rem_and_collapse(rng)
    for d in res2["dims"]:
        print(f"    d={d:3d}, n={res2['n_train']}: t_C = {res2['t_C_theory'][str(d)]:.4f}")
    print(
        f"    low-d  (d=4):  median NN(train)={res2['gmm_low_d']['median_nn_train']:.3f}, "
        f"NN(test)={res2['gmm_low_d']['median_nn_test']:.3f}, collapsed={res2['gmm_low_d']['frac_collapsed_lt_0_1']:.3f}"
    )
    print(
        f"    high-d (d=64): median NN(train)={res2['gmm_high_d']['median_nn_train']:.4f}, "
        f"NN(test)={res2['gmm_high_d']['median_nn_test']:.3f}, collapsed={res2['gmm_high_d']['frac_collapsed_lt_0_1']:.3f}"
    )

    print("3/3 Verifying Stochastic Localization equivalence and critical SNR c_S...")
    res3 = verify_stochastic_localization(rng, M=3.0, sigma=1.0)
    print(f"    c_S = {res3['c_S']:.4f}, terminal KS stat = {res3['final_ks_stat']:.4f} (p={res3['final_ks_pvalue']:.3f} PASS)")

    summary = {
        "seed": args.seed,
        "immse_speciation": {
            "M": res1["M"],
            "sigma": res1["sigma"],
            "t_S": res1["t_S"],
            "max_immse_abs_err": res1["max_immse_abs_err"],
            "max_debruijn_deriv_rel_err": res1["max_debruijn_deriv_rel_err"],
            "cloning_min_t": res1["cloning_mc"][0],
            "cloning_max_t": res1["cloning_mc"][-1],
        },
        "rem_collapse": {
            "n_train": res2["n_train"],
            "t_C_by_d": res2["t_C_theory"],
            "gmm_low_d": {
                k: v for k, v in res2["gmm_low_d"].items() if k not in ("dist_train", "dist_test", "t_checkpoints", "n_eff_median", "n_eff_q25", "n_eff_q75")
            },
            "gmm_high_d": {
                k: v for k, v in res2["gmm_high_d"].items() if k not in ("dist_train", "dist_test", "t_checkpoints", "n_eff_median", "n_eff_q25", "n_eff_q75")
            },
        },
        "stochastic_localization": {
            "c_S": res3["c_S"],
            "t_S": res3["t_S"],
            "c_max": res3["c_max"],
            "mapped_stats": res3["mapped_stats"],
            "final_ks_stat": res3["final_ks_stat"],
            "final_ks_pvalue": res3["final_ks_pvalue"],
        },
    }
    with (base_dir / "results_summary.json").open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    if not args.no_plots:
        configure_matplotlib()
        plot_fig1(res1, fig_dir)
        plot_fig2(res2, fig_dir)
        plot_fig3(res3, fig_dir)
        print(f"Saved vector PDFs and PNG previews to {fig_dir}")


if __name__ == "__main__":
    main()
