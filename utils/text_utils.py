from rdflib import URIRef, Literal, BNode
from rdflib.namespace import RDFS
import re

def normalize_text(text: str) -> str:
    """
    Standardizes text for RAG/Embeddings.
    Removes hyphenation, collapses whitespace, and trims.
    """
    if not text:
        return ""
    
    # Remove hyphenation at end-of-line (e.g., "some-\nthing")
    text = re.sub(r'-\r?\n', '', text)
    
    # Replace any newlines/tabs with spaces
    text = re.sub(r'[\r\n\t]+', ' ', text)
    
    # Collapse multiple spaces into one
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()

def simplify_pdf_text(text: str) -> str:
    return " ".join(text.lower().replace("|", " ").split())

def get_clean_label(graph, node):
        if isinstance(node, Literal): return str(node)
        if isinstance(node, BNode):
            label = graph.value(subject=node, predicate=RDFS.label)
            return f"_:{str(node)}" if label is None else str(label)
        if isinstance(node, URIRef):
            try:
                _, _, local_name = graph.compute_qname(node)
                return local_name.replace('_', ' ')
            except:
                return str(node).split('/')[-1].split('#')[-1]
        return str(node)