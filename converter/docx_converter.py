import os
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from .base import BaseConverter
from utils.text_utils import normalize_text

class DocxConverter(BaseConverter):
    def convert(self, file_path: str) -> list[dict]:
        doc = Document(file_path)
        chunks = []
        filename = os.path.basename(file_path)
        block_idx = 0
        
        for block in self._iter_block_items(doc):
            if isinstance(block, Paragraph):
                text = normalize_text(block.text)
                if text:
                    chunks.append({
                        "id": f"{filename}#block{block_idx}",
                        "text": text,
                        "metadata": {
                            "source": file_path, 
                            "type": "paragraph"
                        }
                    })
                block_idx += 1
            elif isinstance(block, Table):
                # Extract only text from table cells
                table_text = self._extract_table_text(block)
                if table_text:
                    chunks.append({
                        "id": f"{filename}#block{block_idx}",
                        "text": table_text,
                        "metadata": {
                            "source": file_path,
                            "type": "table_text"
                        }
                    })
                block_idx += 1
        
        return chunks

    def _iter_block_items(self, parent):
        parent_elm = parent.element.body
        for child in parent_elm.iterchildren():
            if child.tag.endswith('}p'):
                yield Paragraph(child, parent)
            elif child.tag.endswith('}tbl'):
                yield Table(child, parent)

    def _extract_table_text(self, table) -> str:
        """Extract all text from table cells without preserving structure."""
        all_text = []
        for row in table.rows:
            for cell in row.cells:
                text = normalize_text(cell.text)
                if text:
                    all_text.append(text)
        return " ".join(all_text) if all_text else ""