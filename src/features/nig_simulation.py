"""
This file contains the functions for the simulation of the JIVR innovations: standardized NIG marginals linked by a Gaussian copula
(we follow Francois et al. 2023, Sections 4.3 and Appendix F).

We note that the paper writes the standardized NIG with two parameters (beta_NIG = skewness parameter,
gamma_NIG = tail parameter).For that reason, matching its cumulant generating function
    psi(z) = gamma^2/(gamma^2+beta^2) * (-beta z + gamma^2 - gamma sqrt(gamma^2 + beta^2 - (beta+z)^2))
with the standard parametrization NIG(alpha, beta, mu, delta) gives the mapping in `nig_classical_params`,
which we pass to scipy.stats.norminvgauss.
"""

import numpy as np
from scipy.stats import norm, norminvgauss

# Here we just follow the original code, which clips the copula uniforms to [0.0001, 0.9995] before the NIG quantile.
U_MIN, U_MAX = 0.0001, 0.9995


# As shortly mentioned above we are just changing the parametrization here
def nig_classical_params(beta_nig, gamma_nig):
    """Standardized NIG of the paper (mean 0, variance 1) -> into the scipy parametrization (a, b, loc, scale)."""
    alpha = np.sqrt(gamma_nig**2 + beta_nig**2)
    delta = gamma_nig**3 / alpha**2
    mu = -beta_nig * gamma_nig**2 / alpha**2
    return alpha * delta, beta_nig * delta, mu, delta


# Here we we are just computing the cumulant generating function for the innovation distribution
def nig_cgf(z, beta_nig, gamma_nig):
    """Cumulant generating function psi(z) of the standardized NIG (used in the return equation)."""
    return (gamma_nig**2 / (gamma_nig**2 + beta_nig**2)) * (
        -beta_nig * z
        + gamma_nig**2
        - gamma_nig * np.sqrt(gamma_nig**2 + beta_nig**2 - (beta_nig + z) ** 2)
    )


# We now define a class to store the innovation sampling
class InnovationSampler:
    """This draws vectors of innovations (change in parameters) (eps_1, ..., eps_5, eps_R).
    What will be P? A parameter table (14 x 6), where rows 12/13 hold beta_NIG / gamma_NIG, columns beta_1..beta_5, SP500
    The method requires a copula : 6 x 6 correlation matrix in the order (SP500, beta_1, ..., beta_5)
    """

    def __init__(self, P, copula, x_max=20.0, n_grid=40001):
        self.copula = copula
        # We note that the NIG density has a closed form but scipy's quantile function is solved numerically and
        # is very slow. Hence, we integrate the density once on a symmetric fine grid (cdf) and invert it by
        # linear interpolation when drawing to be more efficient.
        self.x = np.linspace(-x_max, x_max, n_grid)
        self.cdfs = []
        for j in range(6):
            a, b, loc, scale = nig_classical_params(
                P[12, j], P[13, j]
            )  # We get the beta and gamma for the NIG
            pdf = norminvgauss.pdf(self.x, a, b, loc=loc, scale=scale)  # we get the pdf
            cdf = np.concatenate(
                [[0.0], np.cumsum(0.5 * (pdf[1:] + pdf[:-1]) * np.diff(self.x))]
            )
            self.cdfs.append(cdf / cdf[-1])

    # We applied trapezoidal integration of the density in the lines before to get the CDF on the grid (starts at 0),
    # We normalized it so that it ends exactly at 1. The following draw() function inverts it with np.interp.
    def draw(self, n, rng):
        """Returns an (n, 6) array, columns in the parameter-table order (beta_1, ..., beta_5, SP500)."""
        # From correlated standard normals to uniforms (Gaussian copula)
        z = rng.multivariate_normal(np.zeros(6), self.copula, size=n)
        z = z[:, [1, 2, 3, 4, 5, 0]]  # here we just reorder to beta_1..beta_5, SP500
        u = np.clip(norm.cdf(z), U_MIN, U_MAX)  # we apply the clipping from the paper
        # So that from uniforms we yield NIG quantiles
        return np.column_stack(
            [np.interp(u[:, j], self.cdfs[j], self.x) for j in range(6)]
        )
