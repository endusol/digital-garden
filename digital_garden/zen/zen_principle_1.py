"""
Each note captures exactly one idea or concept, but is completely enough to be understood
on its own - without navigating to other notes. A concept warrants its own note only if
it has genuine reuse potential as an independent entity across multiple contexts.
"""
from digital_garden.zen.zen_principle import ZenPrinciple


__justification__ = '''
A note that is too fragmented forces readers to chase links to understand it - breaking the focus. 
A note that is too broad cannot be reused without dragging in unrelated context. Keeping notes atomic 
yet self-contained makes each one both easy to understand and easy to reuse.
'''


class ZenPrinciple1(ZenPrinciple):
    name = 'document-atomicity-and-self-containment'
    # noinspection unresolved-references
    description = __doc__.strip()
    justification = __justification__.strip()
