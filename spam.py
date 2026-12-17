"""spam"""
from pathlib import Path
from digital_garden.document import Document
from digital_garden.zen import get_zen
from digital_garden.contract import check_contract


path = Path('/home/endusol/Projects/Obsidian/obsidian--work/digital-garden/valid document.md')
document = Document(path)
check_contract(document)
print(get_zen({1, 2, 3}))
