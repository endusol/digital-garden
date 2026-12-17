"""Field `tags` must exist in the frontmatter and its value must be a list of strings."""
from digital_garden.contract.contract_rule import ContractRule
from digital_garden.exceptions import ContractViolationException
from digital_garden.enum import RequiredFrontmatterFields


class ContractRule2(ContractRule):
    name = 'frontmatter-tags-presence-and-type'
    # noinspection unresolved-references
    description = __doc__.strip()

    @classmethod
    def check(cls, document):
        # noinspection not-iterable
        if False \
                or not RequiredFrontmatterFields.TAGS in document.frontmatter \
                or not isinstance(document.frontmatter[RequiredFrontmatterFields.TAGS] or [], list) \
                or not all(isinstance(_, str) for _ in document.frontmatter[RequiredFrontmatterFields.TAGS] or []):
            raise ContractViolationException(cls.description)
