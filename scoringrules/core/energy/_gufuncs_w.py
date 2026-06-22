import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_mv


@guvectorize("(d),(m,d),(m)->()")
def _energy_score_nrg_gufunc_w(
    obs: np.ndarray,
    fct: np.ndarray,
    ens_w: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _energy_score_fair_gufunc_w(
    obs: np.ndarray,
    fct: np.ndarray,
    ens_w: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _energy_score_akr_gufunc_w(
    obs: np.ndarray, fct: np.ndarray, ens_w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(m)->()")
def _energy_score_akr_circperm_gufunc_w(
    obs: np.ndarray, fct: np.ndarray, ens_w: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(),(m),(m)->()")
def _owenergy_score_gufunc_w(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    ens_w: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(),(m),(m)->()")
def _vrenergy_score_gufunc_w(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    ens_w: np.ndarray,
    out: np.ndarray,
):
    pass


estimator_gufuncs_w = {
    "akr_circperm": lazy_gufunc_wrapper_mv(_energy_score_akr_circperm_gufunc_w),
    "akr": lazy_gufunc_wrapper_mv(_energy_score_akr_gufunc_w),
    "fair": lazy_gufunc_wrapper_mv(_energy_score_fair_gufunc_w),
    "nrg": lazy_gufunc_wrapper_mv(_energy_score_nrg_gufunc_w),
    "ownrg": lazy_gufunc_wrapper_mv(_owenergy_score_gufunc_w),
    "vrnrg": lazy_gufunc_wrapper_mv(_vrenergy_score_gufunc_w),
}

__all__ = [
    "_energy_score_akr_circperm_gufunc_w",
    "_energy_score_akr_gufunc_w",
    "_energy_score_fair_gufunc_w",
    "_energy_score_nrg_gufunc_w",
    "_owenergy_score_gufunc_w",
    "_vrenergy_score_gufunc_w",
]
