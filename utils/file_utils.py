import os
import json

def infer_rdf_format(filename):
    ext = os.path.splitext(filename)[1].lower()
    mapping = {
        '.ttl': 'turtle', '.nt': 'nt', '.jsonld': 'json-ld', 
        '.rdf': 'xml', '.owl': 'xml'
    }
    return mapping.get(ext)

def get_file_extension(path):
    return os.path.splitext(path)[1].lower()

def save_jsonl(records: list[dict], output_path: str):
        with open(output_path, 'w', encoding='utf-8') as f:
            for record in records:
                f.write(json.dumps(record, ensure_ascii=False) + '\n')