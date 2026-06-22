import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_uv

INV_SQRT_PI = 1 / np.sqrt(np.pi)
EPSILON = 1e-6


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_akr_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_akr_circperm_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_fair_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_int_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_nrg_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_pwm_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _crps_ensemble_qd_w_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(),(n),(n)->()")
def _owcrps_ensemble_nrg_w_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    ens_w: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(),(n),(),(n),(n)->()")
def _vrcrps_ensemble_nrg_w_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    ens_w: np.ndarray,
    out: np.ndarray,
):
    pass


def estimator_gufuncs_w(estimator):
    if estimator not in _estimator_gufuncs_w:
        raise ValueError(f"Unknown estimator: {estimator}")
    return _estimator_gufuncs_w[estimator]


_estimator_gufuncs_w = {
    "akr_circperm": lazy_gufunc_wrapper_uv(_crps_ensemble_akr_circperm_w_gufunc),
    "akr": lazy_gufunc_wrapper_uv(_crps_ensemble_akr_w_gufunc),
    "fair": lazy_gufunc_wrapper_uv(_crps_ensemble_fair_w_gufunc),
    "int": lazy_gufunc_wrapper_uv(_crps_ensemble_int_w_gufunc),
    "nrg": lazy_gufunc_wrapper_uv(_crps_ensemble_nrg_w_gufunc),
    "pwm": lazy_gufunc_wrapper_uv(_crps_ensemble_pwm_w_gufunc),
    "qd": lazy_gufunc_wrapper_uv(_crps_ensemble_qd_w_gufunc),
    "ownrg": lazy_gufunc_wrapper_uv(_owcrps_ensemble_nrg_w_gufunc),
    "vrnrg": lazy_gufunc_wrapper_uv(_vrcrps_ensemble_nrg_w_gufunc),
}

__all__ = [
    "_crps_ensemble_akr_circperm_w_gufunc",
    "_crps_ensemble_akr_w_gufunc",
    "_crps_ensemble_fair_w_gufunc",
    "_crps_ensemble_int_w_gufunc",
    "_crps_ensemble_nrg_w_gufunc",
    "_crps_ensemble_pwm_w_gufunc",
    "_crps_ensemble_qd_w_gufunc",
    "_owcrps_ensemble_nrg_w_gufunc",
    "_vrcrps_ensemble_nrg_w_gufunc",
]
