import typing as tp

from scoringrules.backend import backends

if tp.TYPE_CHECKING:
    from scoringrules.core.typing import Array, Backend


def es_ensemble_w(
    obs: "Array", fct: "Array", ens_w: "Array", estimator: str = "nrg", backend=None
) -> "Array":
    pass


def _es_ensemble_nrg_w(
    obs: "Array", fct: "Array", ens_w: "Array", backend=None
) -> "Array":
    pass


def _es_ensemble_fair_w(
    obs: "Array", fct: "Array", ens_w: "Array", backend=None
) -> "Array":
    pass


def _es_ensemble_akr_w(
    obs: "Array", fct: "Array", ens_w: "Array", backend: "Backend" = None
) -> "Array":
    pass


def _es_ensemble_akr_circperm_w(
    obs: "Array", fct: "Array", ens_w: "Array", backend: "Backend" = None
) -> "Array":
    pass


def owes_ensemble_w(
    obs: "Array",  # (... D)
    fct: "Array",  # (... M D)
    ow: "Array",  # (...)
    fw: "Array",  # (... M)
    ens_w: "Array",  # (... M)
    backend: "Backend" = None,
) -> "Array":
    pass


def vres_ensemble_w(
    obs: "Array",
    fct: "Array",
    ow: "Array",
    fw: "Array",
    ens_w: "Array",
    backend: "Backend" = None,
) -> "Array":
    pass
