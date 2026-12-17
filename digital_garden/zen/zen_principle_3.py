"""
A topic that grows over time must not be represented as a single `evergreen` note.
Instead, it is organized as a collection of independent notes, each covering one addition.
New knowledge is added as new notes, not by modifying existing ones.
"""
from digital_garden.zen.zen_principle import ZenPrinciple


__justification__ = '''
Status `evergreen` is a promise to the reader: this topic is fully covered here. 
A growing topic breaks that promise silently - the note stays accurate, but becomes incomplete. 
A broken promise of completeness is as misleading as inaccuracy.
'''


class ZenPrinciple3(ZenPrinciple):
    name = 'evergreen-completeness'
    # noinspection unresolved-references
    description = __doc__.strip()
    justification = __justification__.strip()
