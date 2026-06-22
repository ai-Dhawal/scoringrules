import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_uv

INV_SQRT_PI = 1 / np.sqrt(np.pi)
EPSILON = 1e-6


@lazy_gufunc_wrapper_uv
@guvectorize("(),(a),(a)->()")
def quantile_pinball_gufunc(
    obs: np.ndarray, fct: np.ndarray, alpha: np.ndarray, out: np.ndarray
):
    """Pinball loss based estimator for the CRPS from quantiles."""
    Q = fct.shape[0]
    pb = 0
    for fc, level in zip(fct, alpha):  # noqa: B905
        pb += (obs > fc) * level * (obs - fc) + (obs <= fc) * (1 - level) * (fc - obs)
    out[0] = 2 * (pb / Q)


@guvectorize("(),(n)->()")
def _crps_ensemble_int_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize(
    [
        "void(float32[:], float32[:], float32[:])",
        "void(float64[:], float64[:], float64[:])",
    ],
    "(),(n)->()",
)
def _crps_ensemble_qd_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize(
    [
        "void(float32[:], float32[:], float32[:])",
        "void(float64[:], float64[:], float64[:])",
    ],
    "(),(n)->()",
)
def _crps_ensemble_nrg_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize(
    [
        "void(float32[:], float32[:], float32[:])",
        "void(float64[:], float64[:], float64[:])",
    ],
    "(),(n)->()",
)
def _crps_ensemble_fair_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(),(n)->()")
def _crps_ensemble_pwm_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(),(n)->()")
def _crps_ensemble_akr_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(),(n)->()")
def _crps_ensemble_akr_circperm_gufunc(
    obs: np.ndarray, fct: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(),(n)->()")
def _owcrps_ensemble_nrg_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(),(n),(),(n)->()")
def _vrcrps_ensemble_nrg_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


_estimator_gufuncs = {
    "akr_circperm": lazy_gufunc_wrapper_uv(_crps_ensemble_akr_circperm_gufunc),
    "akr": lazy_gufunc_wrapper_uv(_crps_ensemble_akr_gufunc),
    "fair": _crps_ensemble_fair_gufunc,
    "int": lazy_gufunc_wrapper_uv(_crps_ensemble_int_gufunc),
    "nrg": _crps_ensemble_nrg_gufunc,
    "pwm": lazy_gufunc_wrapper_uv(_crps_ensemble_pwm_gufunc),
    "qd": _crps_ensemble_qd_gufunc,
    "ownrg": lazy_gufunc_wrapper_uv(_owcrps_ensemble_nrg_gufunc),
    "vrnrg": lazy_gufunc_wrapper_uv(_vrcrps_ensemble_nrg_gufunc),
}


def estimator_gufuncs(estimator):
    if estimator not in _estimator_gufuncs:
        raise ValueError(f"Unknown estimator: {estimator}")
    return _estimator_gufuncs[estimator]




@guvectorize("(),(n)->()")
def _crps_ensemble_akr_nanomit_gufunc(
    obs: np.ndarray, fct: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n)->()")
def _crps_ensemble_akr_circperm_nanomit_gufunc(
    obs: np.ndarray, fct: np.ndarray, out: np.ndarray
):
    pass


estimator_gufuncs_nanomit = {
    "akr_circperm": lazy_gufunc_wrapper_uv(_crps_ensemble_akr_circperm_nanomit_gufunc),
    "akr": lazy_gufunc_wrapper_uv(_crps_ensemble_akr_nanomit_gufunc),
}
