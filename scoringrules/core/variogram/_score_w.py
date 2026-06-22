import typing as tp

from scoringrules.backend import backends

if tp.TYPE_CHECKING:
    from scoringrules.core.typing import Array, Backend


def vs_ensemble_w(
    obs: "Array",  # (... D)
    fct: "Array",  # (... M D)
    w: "Array",  # (..., D D)
    ens_w: "Array",  # (... M)
    p: float = 1,
    estimator: str = "nrg",
    backend: "Backend" = None,
) -> "Array":
    pass


def owvs_ensemble_w(
    obs: "Array",
    fct: "Array",
    w: "Array",
    ow: "Array",
    fw: "Array",
    ens_w: "Array",
    p: float = 1,
    backend: "Backend" = None,
) -> "Array":
    pass


def vrvs_ensemble_w(
    obs: "Array",
    fct: "Array",
    w: "Array",
    ow: "Array",
    fw: "Array",
    ens_w: "Array",
    p: float = 1,
    backend: "Backend" = None,
) -> "Array":
    pass
