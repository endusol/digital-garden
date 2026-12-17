# Roadmap

## v1.1.0 — Document Editing API

### Motivation

The current version (`v1.0.x`) is read-only: you can load a document and validate it against
the contract, but you cannot modify and save it back to disk via the framework.

This is intentional for the initial release. Editing is covered by external tools.
However, there are valid scenarios where programmatic editing is useful:

- **Onboarding an existing note collection.** A user may already have hundreds of notes that
  predate the framework and do not comply with the contract. Patching them manually is
  impractical, and writing a one-off script just to add missing frontmatter fields is
  unnecessary friction. The editing API covers this out of the box.
- Adding frontmatter to a document generated without it (e.g. by a content generation pipeline)
- Bulk migrations across a large note collection (renaming a tag, changing status across a folder)
- Automation pipelines (CI, cron) that need to update status or tags without a UI

The key value of doing this inside the framework — rather than in the generation tool or via
a plain script — is that only the framework knows the contract. Editing through it gives you
validation at commit time for free.

---

### Planned API

All editing methods will be added to the `Document` class.

#### `update_field(name: str, value) -> None`

Sets a frontmatter field to the given value. Works for both required fields (`tags`, `aliases`,
`status`) and custom technical fields. Creates the field if it does not exist, updates it if
it does.

```python
doc.update_field("status", "sprout")
doc.update_field("tags", ["#engineering", "#principles"])
doc.update_field("_my_custom_field", "some value")
```

No validation is performed at this point. Validation happens on `commit()`.

---

#### `drop_field(name: str) -> None`

Removes a frontmatter field entirely. Works for any field including required ones — if the
document ends up invalid after dropping, `commit()` will catch it.

```python
doc.drop_field("_my_custom_field")
doc.drop_field("aliases")  # allowed; will fail on commit() unless re-added
```

---

#### `commit(force: bool = False) -> None`

Validates the current document state against the full contract and, if valid, snapshots it
as the new committed state. The snapshot is what `write()` will persist.

Raises `ContractViolationException` if any contract rule is violated, unless `force=True`.

```python
doc.commit()         # raises if contract is violated
doc.commit(force=True)  # commits regardless of violations
```

The `force` flag exists to handle edge cases: for example, committing an intentionally
incomplete draft, or fixing a document that is currently invalid and needs to be written
to disk mid-repair.

---

#### `rollback() -> None`

Reverts all uncommitted changes back to the last committed (or originally loaded) state.

```python
doc.update_field("status", "evergreen")
doc.rollback()
# doc is back to its state at load time (or last commit)
```

---

#### `write() -> None`

Writes the last **committed** snapshot to disk at the path the document was loaded from.
Uncommitted changes are not written.

```python
doc.update_field("status", "sprout")
doc.commit()
doc.write()  # file on disk is now updated
```

Calling `write()` without a prior `commit()` writes the state as it was when the document
was first loaded (the initial implicit commit).

---

### Design notes

- Validation is enforced **only on `commit()`**, not on individual field mutations. This is
  deliberate: it allows fixing a currently-invalid document without being blocked mid-edit.
- `write()` only persists committed state. This separates the in-memory editing session from
  disk I/O and prevents partial writes.
- The `force` flag on `commit()` is a deliberate escape hatch, not an invitation to bypass
  the contract in normal usage.

### Raw code

```python
"""Document class representing a single note in the digital garden."""
import copy
import pathlib
import frontmatter
# import typing as t
# from digital_garden.exceptions import ContractViolationException
# from digital_garden.contract import ContractRule1, ContractRule2
# from digital_garden.enum import DocumentStatus, RequiredFrontmatterFields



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

    # def commit(self, force: bool = False):
    #     """
    #     Commits current document changes.
    #     :param force: Allows to commit even if current document state violates the contract.
    #     :raise ContractViolationException: If the document violates the contract and the force flag is false.
    #     """
    #
    #
    # def rollback(self):
    #     """Rollbacks the current document changes to the latest commited/read document state."""
    #
    # def set_status(self, status: DocumentStatus):
    #     """
    #     Set the status of the document.
    #     :param status: new status.
    #     :return:
    #     """
    #     assert status in DocumentStatus, f'Passed status `{status}` is not supported by the contract!'
    #     self._document.metadata['status'] = str(status)
    #
    # def add_tag(self, tag: str):
    #     """
    #     Add a tag to the document frontmatter.
    #     :param tag: new tag to add.
    #     """
    #
    # def drop_tag(self, tag: str): ...
    #
    # def add_alias(self, alias: str):
    #     """
    #     Adds an aliases to the document frontmatter.
    #     :param alias:
    #     :return:
    #     """
    #
    # def drop_alias(self, alias: str):
    #     """
    #     Drops an alias from the document frontmatter. If there are duplicates - drops all of them.
    #     :param alias: Alias to drop.
    #     """
    #     aliases = self._document.metadata.get(RequiredFrontmatterFields.ALIASES)
    #     if not isinstance(aliases, list):
    #         raise ContractViolationException(ContractRule2.description)
    #     self._document.metadata['aliases'] = list(filter(alias.__ne__, aliases))
    #
    #
    #
    # def add_frontmatter_field(self, name: str, value):
    #     """
    #     Adds a custom technical field to the document frontmatter.
    #     :param name: Name of the field to add.
    #     :param value: Field's value.
    #     :raise AttributeError: If passed name doesn't comply with the contract or is one of the required fields.
    #     """
    #     self._document.metadata[name] = value
    #
    # def drop_frontmatter_field(self, name: str):
    #     """
    #     Drops a field from a document frontmatter.
    #     :param name: Name of the field to drop.
    #     :raise AttributeError: if passed name is a required field.
    #     """
    #     del self._document.metadata[name]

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
```