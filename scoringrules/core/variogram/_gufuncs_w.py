import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_mv


@guvectorize("(d),(m,d),(d,d),(m),()->()")
def _variogram_score_nrg_gufunc_w(obs, fct, w, ens_w, p, out):
    pass


@guvectorize("(d),(m,d),(d,d),(m),()->()")
def _variogram_score_fair_gufunc_w(obs, fct, w, ens_w, p, out):
    pass


@guvectorize("(d),(m,d),(d,d),(),(m),(m),()->()")
def _owvariogram_score_gufunc_w(obs, fct, w, ow, fw, ens_w, p, out):
    pass


@guvectorize("(d),(m,d),(d,d),(),(m),(m),()->()")
def _vrvariogram_score_gufunc_w(obs, fct, w, ow, fw, ens_w, p, out):
    pass


estimator_gufuncs_w = {
    "fair": lazy_gufunc_wrapper_mv(_variogram_score_fair_gufunc_w),
    "nrg": lazy_gufunc_wrapper_mv(_variogram_score_nrg_gufunc_w),
    "ownrg": lazy_gufunc_wrapper_mv(_owvariogram_score_gufunc_w),
    "vrnrg": lazy_gufunc_wrapper_mv(_vrvariogram_score_gufunc_w),
}

__all__ = [
    "_variogram_score_fair_gufunc_w",
    "_variogram_score_nrg_gufunc_w",
    "_owvariogram_score_gufunc_w",
    "_vrvariogram_score_gufunc_w",
]
