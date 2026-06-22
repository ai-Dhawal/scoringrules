import math

import numpy as np
from numba import njit, guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_uv, lazy_gufunc_wrapper_mv


@njit(["float32(float32, float32)", "float64(float64, float64)"])
def _gauss_kern_uv(x1: float, x2: float) -> float:
    pass


@njit(["float32(float32[:], float32[:])", "float64(float64[:], float64[:])"])
def _gauss_kern_mv(x1: float, x2: float) -> float:
    pass


@guvectorize("(),(n)->()")
def _ks_ensemble_uv_nrg_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(),(n)->()")
def _ks_ensemble_uv_fair_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(),(n)->()")
def _ks_ensemble_uv_akr_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(),(n)->()")
def _ks_ensemble_uv_akr_circperm_gufunc(
    obs: np.ndarray, fct: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(),(n)->()")
def _owks_ensemble_uv_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(),(n),(),(n)->()")
def _vrks_ensemble_uv_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d)->()")
def _ks_ensemble_mv_nrg_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(d),(m,d)->()")
def _ks_ensemble_mv_fair_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(d),(m,d)->()")
def _ks_ensemble_mv_akr_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(d),(m,d)->()")
def _ks_ensemble_mv_akr_circperm_gufunc(
    obs: np.ndarray, fct: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(),(m)->()")
def _owks_ensemble_mv_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(),(m)->()")
def _vrks_ensemble_mv_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


estimator_gufuncs_uv = {
    "akr": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_akr_gufunc),
    "akr_circperm": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_akr_circperm_gufunc),
    "fair": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_fair_gufunc),
    "nrg": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_nrg_gufunc),
    "ow": lazy_gufunc_wrapper_uv(_owks_ensemble_uv_gufunc),
    "vr": lazy_gufunc_wrapper_uv(_vrks_ensemble_uv_gufunc),
}

estimator_gufuncs_mv = {
    "akr": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_akr_gufunc),
    "akr_circperm": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_akr_circperm_gufunc),
    "fair": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_fair_gufunc),
    "nrg": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_nrg_gufunc),
    "ow": lazy_gufunc_wrapper_mv(_owks_ensemble_mv_gufunc),
    "vr": lazy_gufunc_wrapper_mv(_vrks_ensemble_mv_gufunc),
}

__all__ = [
    "_ks_ensemble_uv_akr_gufunc",
    "_ks_ensemble_uv_akr_circperm_gufunc",
    "_ks_ensemble_uv_fair_gufunc",
    "_ks_ensemble_uv_nrg_gufunc",
    "_owks_ensemble_uv_gufunc",
    "_vrks_ensemble_uv_gufunc",
    "_ks_ensemble_mv_akr_gufunc",
    "_ks_ensemble_mv_akr_circperm_gufunc",
    "_ks_ensemble_mv_fair_gufunc",
    "_ks_ensemble_mv_nrg_gufunc",
    "_owks_ensemble_mv_gufunc",
    "_vrks_ensemble_mv_gufunc",
]
