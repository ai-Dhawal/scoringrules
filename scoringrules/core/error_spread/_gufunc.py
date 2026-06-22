import numpy as np
from numba import guvectorize

from scoringrules.core.utils import lazy_gufunc_wrapper_uv


@lazy_gufunc_wrapper_uv
@guvectorize("(),(n)->()")
def _error_spread_score_gufunc(obs: np.ndarray, fct: np.ndarray, out: np.ndarray):
    pass
