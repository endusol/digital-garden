"""Digital garden shared enum classes."""
import enum


class RequiredFrontmatterFields(enum.StrEnum):
    """Digital garden document's frontmatter required fields."""
    TAGS = 'tags'
    ALIASES = 'aliases'
    STATUS = 'status'


class DocumentStatus(enum.StrEnum):
    """Allowed document maturity statuses/stages."""
    SEEDS = 'seeds'
    SPROUT = 'sprout'
    EVERGREEN = 'evergreen'
