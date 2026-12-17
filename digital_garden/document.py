"""Document class representing a single note in the digital garden."""
import copy
import pathlib
import frontmatter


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
