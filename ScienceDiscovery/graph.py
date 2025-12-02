from ScienceDiscovery.utils import *
import os
from pathlib import Path


def _resolve_graph_data_dir():
    """
    Locate the folder that stores the pre-generated graph assets.

    The notebooks used to expect the interpreter to be launched from the
    repository root so that `./graph_giant_component` worked. In practice the
    working directory is often `Notebooks/` (or anywhere else), which breaks the
    relative path. We now try a series of sensible locations and honour an
    override via environment variable.
    """
    custom_dir = os.getenv("SCI_DISCOVERY_GRAPH_DIR")
    candidates = []

    if custom_dir:
        candidates.append(Path(custom_dir).expanduser())

    module_dir = Path(__file__).resolve().parent
    repo_root = module_dir.parent
    repo_sibling = repo_root.parent

    candidates.extend(
        [
            module_dir / "graph_giant_component",
            repo_root / "graph_giant_component",
            repo_root / "Notebooks" / "graph_giant_component",
            repo_root / "Notebooks" / "SciAgentsDiscovery" / "graph_giant_component",
            repo_sibling / "GraphReasoning" / "graph_giant_component",
            repo_sibling / "GraphReasoning-main" / "graph_giant_component",
            Path.cwd() / "graph_giant_component",
        ]
    )

    seen = set()
    for candidate in candidates:
        if candidate is None:
            continue
        resolved = candidate.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        if resolved.is_dir():
            return str(resolved)

    raise FileNotFoundError(
        "Could not locate the 'graph_giant_component' directory. "
        "Set SCI_DISCOVERY_GRAPH_DIR or copy the data into one of these locations:\n"
        + "\n".join(str(path) for path in seen)
    )


data_dir_source = _resolve_graph_data_dir()

embeddings_name='embeddings_simple_giant_ge-large-en-v1.5.pkl'
graph_name='large_graph_simple_giant.graphml'
tokenizer_model="BAAI/bge-large-en-v1.5"

embedding_tokenizer = AutoTokenizer.from_pretrained(tokenizer_model) 
embedding_model = AutoModel.from_pretrained(tokenizer_model,  ) 

G = load_graph_with_text_as_JSON (data_dir=data_dir_source, graph_name=graph_name)
G = return_giant_component_of_graph  (G)
G = nx.Graph(G)
try:
    node_embeddings = load_embeddings(
        os.path.join(data_dir_source, embeddings_name)
    )
except:
    print ("Node embeddings not loaded, need to regenerate.")
    node_embeddings = generate_node_embeddings(G, embedding_tokenizer, embedding_model, )