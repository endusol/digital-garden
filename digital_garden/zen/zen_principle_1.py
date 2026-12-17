"""
Each note captures exactly one idea or concept, but is completely enough to be understood
on its own - without navigating to other notes. A concept warrants its own note only if
it has genuine reuse potential as an independent entity across multiple contexts.
"""
from digital_garden.zen.zen_principle import ZenPrinciple


__justification__ = 'todo'


class ZenPrinciple1(ZenPrinciple):
    name = 'document-atomicity-and-self-containment'
    # noinspection unresolved-references
    description = __doc__.strip()
    justification = __justification__.strip()
