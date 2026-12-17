"""Field `aliases` must exist in the frontmatter and its value must be a list of strings."""
from digital_garden.contract.contract_rule import ContractRule
from digital_garden.exceptions import ContractViolationException
from digital_garden.enum import RequiredFrontmatterFields


class ContractRule3(ContractRule):
    name = 'frontmatter-aliases-presence-and-type'
    # noinspection unresolved-references
    description = __doc__.strip()

    @classmethod
    def check(cls, document):
        # noinspection not-iterable
        if False \
                or RequiredFrontmatterFields.ALIASES not in document.frontmatter \
                or not isinstance(document.frontmatter[RequiredFrontmatterFields.ALIASES] or [], list) \
                or not all(isinstance(_, str) for _ in document.frontmatter[RequiredFrontmatterFields.ALIASES] or []):
            raise ContractViolationException(cls.description)
