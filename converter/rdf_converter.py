import os
from rdflib import Graph
from .base import BaseConverter
from utils.text_utils import normalize_text, get_clean_label

_EXT_TO_FORMAT = {
    '.rdf': 'xml',      # RDF/XML
    '.xml': 'xml',      # sometimes RDF/XML uses .xml
    '.ttl': 'turtle',   # Turtle
    '.turtle': 'turtle',
    '.nt': 'nt',        # N-Triples
    '.ntriples': 'nt',
}

# Target maximum characters per chunk for RAG-friendly embeddings.
# Keep chunks reasonably sized (configurable).
_DEFAULT_MAX_CHARS = 1000


class RdfConverter(BaseConverter):
    def convert(self, file_path: str, rdf_format: str = None) -> list[dict]:
        graph = Graph()

        if rdf_format is None:
            _, ext = os.path.splitext(file_path.lower())
            rdf_format = _EXT_TO_FORMAT.get(ext)
        try:
            graph.parse(file_path, format=rdf_format)
        except Exception as e:
            raise RuntimeError(f"Failed to parse RDF file '{file_path}' with format '{rdf_format}': {e}")

        results: list[dict] = []
        subject_index = 0

        # Iterate subjects but ensure each subject is processed only once (rdflib.subjects() may yield duplicates)
        seen_subjects = set()
        unique_subjects = []
        for s in graph.subjects():
            if s in seen_subjects:
                continue
            seen_subjects.add(s)
            unique_subjects.append(s)

        for s in unique_subjects:
            po = list(graph.predicate_objects(s))
            if not po:
                continue

            s_label = get_clean_label(graph, s)

            # Build readable predicate/object phrases; deduplicate equivalent p-o pairs
            props = []
            seen_po = set()
            for p, o in po:
                p_label = get_clean_label(graph, p)
                o_label = get_clean_label(graph, o)
                po_key = (p_label, o_label)
                if po_key in seen_po:
                    continue
                seen_po.add(po_key)
                props.append(f"{p_label} is {o_label}")

            if not props:
                continue

            # Compose a single text for the subject
            full_text = f"Subject: {s_label}. " + " ".join(f"{p}." for p in props)
            full_text = normalize_text(full_text)

            chunks = self._chunk_text(full_text, max_chars=_DEFAULT_MAX_CHARS)

            for c_idx, chunk in enumerate(chunks):
                results.append({
                    "id": f"{os.path.basename(file_path)}#subject{subject_index}#chunk{c_idx}",
                    "text": chunk,
                    "metadata": {
                        "source": file_path,
                        "type": "rdf",
                        "rdf_format": rdf_format,
                        "subject": str(s),
                        "subject_label": s_label,
                        "predicate_count": len(props)
                    }
                })

            subject_index += 1

        return results

    def _chunk_text(self, text: str, max_chars: int) -> list[str]:
        if not text:
            return []

        if len(text) <= max_chars:
            return [text]

        chunks = []
        start = 0
        text_len = len(text)
        while start < text_len:
            end = min(start + max_chars, text_len)

            window = text[start:end]
            last_sent = window.rfind('. ')
            if last_sent != -1 and end != text_len and last_sent > 0:
                end = start + last_sent + 2  # include period and space
            # Fallback: avoid infinite loop if end == start
            if end <= start:
                end = min(start + max_chars, text_len)
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            start = end
        return [c for c in chunks if c]
