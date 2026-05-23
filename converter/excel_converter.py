import os
from .base import BaseConverter
from utils.text_utils import normalize_text
from openpyxl import load_workbook

class ExcelConverter(BaseConverter):
    def convert(self, file_path: str) -> list[dict]:
        all_records = []
        
        try:
            workbook = load_workbook(file_path, data_only=True)
        except Exception as e:
            raise RuntimeError(f"Could not read Excel file {file_path}: {e}")
        
        for sheet_name in workbook.sheetnames:
            worksheet = workbook[sheet_name]
            
            all_rows = []
            for row in worksheet.iter_rows(values_only=True):
                if row and any(cell is not None for cell in row):
                    all_rows.append(row)
            
            if not all_rows:
                continue
            
            raw_headers = all_rows[0]
            headers = [str(h).strip() if h is not None else f"col_{i}" for i, h in enumerate(raw_headers)]
            
            last_row_content = ""
            
            for r_idx, row in enumerate(all_rows[1:], start=2):
                unique_pairs = []
                seen_pairs = set()
                
                for h, v in zip(headers, row):
                    val_str = str(v).strip() if v is not None else ""
                    if val_str:
                        pair = f"{h}: {val_str}"
                        if pair not in seen_pairs:
                            unique_pairs.append(pair)
                            seen_pairs.add(pair)
                
                if not unique_pairs:
                    continue
                
                row_text = f"Sheet: {sheet_name}. " + "; ".join(unique_pairs)
                row_text = normalize_text(row_text)
                
                # Skip duplicate rows
                if row_text == last_row_content:
                    continue
                
                last_row_content = row_text
                
                all_records.append({
                    "id": f"{os.path.basename(file_path)}#{sheet_name}#row{r_idx}",
                    "text": row_text,
                    "metadata": {
                        "source": file_path,
                        "sheet": sheet_name,
                        "type": "excel_row",
                        "row_index": int(r_idx)
                    }
                })
        
        workbook.close()
        return all_records