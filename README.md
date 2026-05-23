# DocsToJson

A multi-format document converter that transforms RDF, PDF, DOCX, and Excel files into JSONL format suitable for RAG (Retrieval-Augmented Generation) and embeddings pipelines.

## Features

- **RDF/Turtle/OWL Conversion**: Extract RDF triples and convert them into readable text chunks with semantic metadata
- **PDF Processing**: Extract text and OCR-processed images from PDF files
- **DOCX Processing**: Convert Word documents including paragraphs and tables
- **Excel Processing**: Extract rows from Excel spreadsheets with column headers
- **JSONL Output**: All conversions output to standardized JSONL format for easy integration with ML pipelines

## Installation
pip install -r requirements.txt


### Dependencies
- `rdflib` - RDF graph processing
- `pdfplumber` - PDF text extraction
- `pytesseract` - OCR for PDF images
- `python-docx` - DOCX parsing
- `openpyxl` - Excel file handling
- `Pillow` - Image processing

## Usage Examples

python DocsToJson.py <input_file> <output_jsonl>

## Convert RDF file
python DocsToJson.py file_name.ttl output_name.jsonl

## Convert PDF
python DocsToJson.py file_name.pdf output_name.jsonl

## Convert Word document
python DocsToJson.py file_name.docx output_name.jsonl


## Supported Formats

| Format		 | Extensions | Status							  |
|----------------|------------------------|-----------------------|
| RDF/Turtle	 | `.ttl`, `.rdf`, `.owl` | ✅ Fully Supported	  |
| Word Documents | `.docx`				  | ✅ Basic Support      |
| PDF			 | `.pdf`				  | ✅ Basic Support      |
| Excel			 | `.xlsx`, `.xls`		  | ⚠️ Currently Disabled |

## Output Format

All conversions produce JSONL (JSON Lines) format where each line is a valid JSON object:


## Important Disclaimer ⚠️

**This program is optimized for RDF to JSONL conversion and works best with simple, well-structured documents.**

### Limitations:
- **RDF Processing**: Fully functional and well-tested for semantic web ontologies and linked data
- **PDF Files**: Basic text extraction works, but complex layouts, multi-column documents, or highly styled PDFs may not convert accurately. For production use with complex PDFs, consider specialized tools like AI-powered extraction services, Adobe PDF extraction API, or document intelligence platforms
- **Word Documents**: Simple documents convert well, but complex formatting, embedded objects, or intricate layouts may not be fully preserved. For complex documents, consider using tools like Microsoft Document Intelligence or similar specialized solutions
- **Excel Files**: Currently disabled but available. Works for simple tabular data

### When to Use Alternatives:
- Complex PDF layouts with multiple columns, graphics, or watermarks
- Word documents with advanced formatting, macros, or embedded media
- Scanned documents requiring advanced OCR
- Documents requiring layout preservation and spatial analysis