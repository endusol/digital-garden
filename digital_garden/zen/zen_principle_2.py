"""
An `evergreen` note must not become inaccurate on its own over time. If a topic is inherently mutable,
it must be scoped and frozen - for example, by anchoring it to a specific point in time or context - so that
it remains permanently accurate. A note may always be revised by the author - but its idea must be constant
so that revision is a choice, not a necessity. A note that cannot be frozen this way has no place in the garden.
"""

from digital_garden.zen.zen_principle import ZenPrinciple


__justification__ = '''
A note that cannot be trusted is worse than no note at all. Note's trustworthiness must be 
guaranteed by its design, not by the author's discipline to keep the note updated. As a garden grows, 
the cost of maintaining stale notes compounds - in time, cognitive load, and other resources. 
A garden that demands constant upkeep becomes a burden rather than help.
'''


class ZenPrinciple2(ZenPrinciple):
    name = 'evergreen-trustworthiness'
    # noinspection unresolved-references
    description = __doc__.strip()
    justification = __justification__.strip()
