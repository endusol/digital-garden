"""Document class representing a single note in the digital garden."""
import copy
import pathlib
import frontmatter
import typing as t
from digital_garden.exceptions import ContractViolationException
from digital_garden.contract import ContractRule1, ContractRule2
from digital_garden.enum import DocumentStatus, RequiredFrontmatterFields



class Document:
    """Digital garden document."""

    def __init__(self, path: pathlib.Path):
        """
        Read the document from the given path.
        :param path: path to the document/note.
        """
        self._path = path
        self._document = frontmatter.load(path)
        self._document_commited = copy.deepcopy(self._document)

    @property
    def content(self) -> str:
        """Document content."""
        return self._document.content

    @content.setter
    def content(self, content: str):
        self._document.content = str(content)

    @property
    def frontmatter(self) -> dict[str, object]:
        """Document frontmatter."""
        return copy.deepcopy(self._document.metadata)

    def commit(self, force: bool = False):
        """
        Commits current document changes.
        :param force: Allows to commit even if current document state violates the contract.
        :raise ContractViolationException: If the document violates the contract and the force flag is false.
        """


    def rollback(self):
        """Rollbacks the current document changes to the latest commited/read document state."""

    def set_status(self, status: DocumentStatus):
        """
        Set the status of the document.
        :param status: new status.
        :return:
        """
        assert status in DocumentStatus, f'Passed status `{status}` is not supported by the contract!'
        self._document.metadata['status'] = str(status)

    def add_tag(self, tag: str):
        """
        Add a tag to the document frontmatter.
        :param tag: new tag to add.
        """

    def drop_tag(self, tag: str): ...

    def add_alias(self, alias: str):
        """
        Adds an aliases to the document frontmatter.
        :param alias:
        :return:
        """

    def drop_alias(self, alias: str):
        """
        Drops an alias from the document frontmatter. If there are duplicates - drops all of them.
        :param alias: Alias to drop.
        """
        aliases = self._document.metadata.get(RequiredFrontmatterFields.ALIASES)
        if not isinstance(aliases, list):
            raise ContractViolationException(ContractRule2.description)
        self._document.metadata['aliases'] = list(filter(alias.__ne__, aliases))



    def add_frontmatter_field(self, name: str, value):
        """
        Adds a custom technical field to the document frontmatter.
        :param name: Name of the field to add.
        :param value: Field's value.
        :raise AttributeError: If passed name doesn't comply with the contract or is one of the required fields.
        """
        self._document.metadata[name] = value

    def drop_frontmatter_field(self, name: str):
        """
        Drops a field from a document frontmatter.
        :param name: Name of the field to drop.
        :raise AttributeError: if passed name is a required field.
        """
        del self._document.metadata[name]

# TODO:
#   Current interface is way to complex - it requires mirroring the same logic from the contract rule checkers and,
#   therefore, non-volatile in scope of code changes. Moreover, it roughly violates the DRY principle.
#   Let's simplify the logic:
#   - We allow any changes from now on. The user may freely drop any attribute (`drop_frontmatter_field` -> `drop_field`).
#   - We allow any custom attribute changes (including required attributes) (`add_frontmatter_field` -> `update_field`).
#   - We allow any status manipulations (`set_status`).
#   - We allow any tags and aliases manipulations (`add_tag`, `drop_tag`, `add_alias`, `drop_alias`).
#   Why?? In case the document is already invalid, user must have a way to fix it. If we just reuse contract rules,
#   we'll get the document locked from editing and, therefore, fixing.
#   But, we need to ensure the document is correct in the end. So, here's what we may do:
#   - Add special hidden property mirroring the original document.
#   - Add the `commit` method - updates the mirroring copy by the current document state (with current edits).
#   - Add the `rollback` method - reverts the original document property (all the current edits) to the mirroring copy.
#   - Add the `write` method - writes the commited mirroring copy to the disc.
#   When will we ensure the contract is not violated??
#   - ON-COMMIT - we are not allowed to commit invalid document. Even if changes to fix it were made. If it stills
#     invalid, we cannot commit. But, the method will have the `force` flag, that will allow us to commit anything.
