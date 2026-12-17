"""
Field `status` must exist in the frontmatter and its value must be one of the allowed
document maturity stages: `seeds`, `sprout`, `evergreen`.
"""
from digital_garden.contract.contract_rule import ContractRule
from digital_garden.exceptions import ContractViolationException
from digital_garden.enum import RequiredFrontmatterFields, DocumentStatus


class ContractRule4(ContractRule):
    name = 'frontmatter-status-presence-and-type'
    # noinspection unresolved-references
    description = __doc__.strip()

    @classmethod
    def check(cls, document):
        if document.frontmatter.get(RequiredFrontmatterFields.STATUS) not in DocumentStatus:
            raise ContractViolationException(cls.description)
