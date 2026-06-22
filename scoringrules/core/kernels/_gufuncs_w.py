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


@guvectorize("(),(n),(n)->()")
def _ks_ensemble_uv_w_nrg_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _ks_ensemble_uv_w_fair_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _ks_ensemble_uv_w_akr_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(n)->()")
def _ks_ensemble_uv_w_akr_circperm_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(),(n),(),(n),(n)->()")
def _owks_ensemble_uv_w_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    w: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(),(n),(),(n),(n)->()")
def _vrks_ensemble_uv_w_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    w: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _ks_ensemble_mv_w_nrg_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _ks_ensemble_mv_w_fair_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _ks_ensemble_mv_w_akr_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _ks_ensemble_mv_w_akr_circperm_gufunc(
    obs: np.ndarray, fct: np.ndarray, w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(),(m),(m)->()")
def _owks_ensemble_mv_w_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    w: np.ndarray,
    out: np.ndarray,
):
    pass


def _vrks_ensemble_mv_w_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    w: np.ndarray,
    out: np.ndarray,
):
    pass


estimator_gufuncs_uv_w = {
    "fair": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_w_fair_gufunc),
    "nrg": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_w_nrg_gufunc),
    "akr": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_w_akr_gufunc),
    "akr_circperm": lazy_gufunc_wrapper_uv(_ks_ensemble_uv_w_akr_circperm_gufunc),
    "ow": lazy_gufunc_wrapper_uv(_owks_ensemble_uv_w_gufunc),
    "vr": lazy_gufunc_wrapper_uv(_vrks_ensemble_uv_w_gufunc),
}

estimator_gufuncs_mv_w = {
    "fair": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_w_fair_gufunc),
    "nrg": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_w_nrg_gufunc),
    "akr": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_w_akr_gufunc),
    "akr_circperm": lazy_gufunc_wrapper_mv(_ks_ensemble_mv_w_akr_circperm_gufunc),
    "ow": lazy_gufunc_wrapper_mv(_owks_ensemble_mv_w_gufunc),
    "vr": lazy_gufunc_wrapper_mv(_vrks_ensemble_mv_w_gufunc),
}

__all__ = [
    "_ks_ensemble_uv_w_fair_gufunc",
    "_ks_ensemble_uv_w_nrg_gufunc",
    "_ks_ensemble_uv_w_akr_gufunc",
    "_ks_ensemble_uv_w_akr_circperm_gufunc",
    "_owks_ensemble_uv_w_gufunc",
    "_vrks_ensemble_uv_w_gufunc",
    "_ks_ensemble_mv_w_fair_gufunc",
    "_ks_ensemble_mv_w_nrg_gufunc",
    "_ks_ensemble_mv_w_akr_gufunc",
    "_ks_ensemble_mv_w_akr_circperm_gufunc",
    "_owks_ensemble_mv_w_gufunc",
    "_vrks_ensemble_mv_w_gufunc",
]
