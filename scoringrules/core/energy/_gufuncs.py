import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_mv


@guvectorize(
    [
        "void(float32[:], float32[:,:], float32[:])",
        "void(float64[:], float64[:,:], float64[:])",
    ],
    "(d),(m,d)->()",
    cache=True,
)
def _energy_score_nrg_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize(
    [
        "void(float32[:], float32[:,:], float32[:])",
        "void(float64[:], float64[:,:], float64[:])",
    ],
    "(d),(m,d)->()",
    cache=True,
)
def _energy_score_fair_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d)->()")
def _energy_score_akr_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass


@guvectorize("(d),(m,d)->()")
def _energy_score_akr_circperm_gufunc(
    obs: np.ndarray, fct: np.ndarray, out: np.ndarray
):
    pass


@guvectorize("(d),(m,d),(),(m)->()")
def _owenergy_score_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(),(m)->()")
def _vrenergy_score_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    ow: np.ndarray,
    fw: np.ndarray,
    out: np.ndarray,
):
    pass


estimator_gufuncs = {
    "akr_circperm": lazy_gufunc_wrapper_mv(_energy_score_akr_circperm_gufunc),
    "akr": lazy_gufunc_wrapper_mv(_energy_score_akr_gufunc),
    "fair": lazy_gufunc_wrapper_mv(_energy_score_fair_gufunc),
    "nrg": lazy_gufunc_wrapper_mv(_energy_score_nrg_gufunc),
    "ownrg": lazy_gufunc_wrapper_mv(_owenergy_score_gufunc),
    "vrnrg": lazy_gufunc_wrapper_mv(_vrenergy_score_gufunc),
}

__all__ = [
    "_energy_score_akr_circperm_gufunc",
    "_energy_score_akr_gufunc",
    "_energy_score_fair_gufunc",
    "_energy_score_nrg_gufunc",
    "_owenergy_score_gufunc",
    "_vrenergy_score_gufunc",
]
