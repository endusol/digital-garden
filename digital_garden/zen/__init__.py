"""Digital Garden Zen - philosophy/principles of notes taking in the digital garden."""

import copy
import typing as t
from digital_garden.zen.zen_principle import ZenPrinciple
from digital_garden.zen.zen_principle_1 import ZenPrinciple1
from digital_garden.zen.zen_principle_2 import ZenPrinciple2
from digital_garden.zen.zen_principle_3 import ZenPrinciple3


_PRINCIPLES: list[type[ZenPrinciple]] = [
    ZenPrinciple1,
    ZenPrinciple2,
    ZenPrinciple3,
]
_NAMES = [_.name for _ in _PRINCIPLES]
assert len(_NAMES) == len(set(_NAMES)), (
    "Zen principles names collision: names must be unique!"
)
_ZEN: dict[str, type[ZenPrinciple]] = {p.name: p for p in _PRINCIPLES}


def get_zen(
    request: t.Collection[t.Union[str, int]] | None = None,
) -> dict[str, type[ZenPrinciple]]:
    """
    Returns a zen subset containing only requested elements. Returns a full zen by default.
    :param request: Requested zen principles - collection of names or indexes (starting from 1: 1..N).
    :return: Zen subset.
    :raises TypeError: If passed request is not a collection.
    """
    if request is None:
        return copy.copy(_ZEN)
    if not isinstance(request, t.Collection):
        raise TypeError("Requested principles must be a collection!")
    return {
        name: principle
        for idx, (name, principle) in enumerate(_ZEN.items())
        if name in request or idx + 1 in request
    }
