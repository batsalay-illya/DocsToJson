import argparse
from converter.rdf_converter import RdfConverter
from converter.docx_converter import DocxConverter
from converter.pdf_converter import PdfConverter
from converter.excel_converter import ExcelConverter
from utils.file_utils import get_file_extension, save_jsonl

def main():
    parser = argparse.ArgumentParser(description="Multi-format Converter")
    parser.add_argument("input", help="Input file path")
    parser.add_argument("output", help="Output JSONL path")
    args = parser.parse_args()

    ext = get_file_extension(args.input)
    
    if ext in ['.ttl', '.rdf', '.owl']:
        conv = RdfConverter()
    elif ext == '.docx':
        conv = DocxConverter()
    elif ext == '.pdf':
        conv = PdfConverter()
    elif ext in ['.xlsx', '.xls']:
        #conv = ExcelConverter()
        pass
    else:
        print(f"Unsupported format: {ext}")
        return

    print(f"Converting {args.input}...")
    data = conv.convert(args.input)
    save_jsonl(data, args.output)
    print(f"Done! Saved to {args.output}")

if __name__ == "__main__":
    main()