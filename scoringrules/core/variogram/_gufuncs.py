import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_mv


@guvectorize("(d),(m,d),(d,d),()->()")
def _variogram_score_nrg_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    w: np.ndarray,
    p: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(d,d),()->()")
def _variogram_score_fair_gufunc(
    obs: np.ndarray,
    fct: np.ndarray,
    w: np.ndarray,
    p: np.ndarray,
    out: np.ndarray,
):
    pass


@guvectorize("(d),(m,d),(d,d),(),(m),()->()")
def _owvariogram_score_gufunc(obs, fct, w, ow, fw, p, out):
    pass


@guvectorize("(d),(m,d),(d,d),(),(m),()->()")
def _vrvariogram_score_gufunc(obs, fct, w, ow, fw, p, out):
    pass


estimator_gufuncs = {
    "fair": lazy_gufunc_wrapper_mv(_variogram_score_fair_gufunc),
    "nrg": lazy_gufunc_wrapper_mv(_variogram_score_nrg_gufunc),
    "ownrg": lazy_gufunc_wrapper_mv(_owvariogram_score_gufunc),
    "vrnrg": lazy_gufunc_wrapper_mv(_vrvariogram_score_gufunc),
}

__all__ = [
    "_variogram_score_fair_gufunc",
    "_variogram_score_nrg_gufunc",
    "_owvariogram_score_gufunc",
    "_vrvariogram_score_gufunc",
]
