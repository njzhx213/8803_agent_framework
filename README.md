# Automating Scientific Discovery Through Multi-Agent Intelligent Graph Reasoning

## Authors: Haoxiong Zhang, Xuanchang Hu, Ze Yang

*Course Project for CS 8803 - Agent Framework*

---

## Overview

This project implements an **automated multi-agent system for scientific discovery** that leverages ontological knowledge graphs and large language models (LLMs) to generate novel research hypotheses in the field of bio-inspired materials. The system is built upon the SciAgents framework, originally developed by Ghafarollahi & Buehler at MIT.

---

## System Architecture

### Multi-Agent Framework

The system employs **12 specialized AI agents** organized in a collaborative hierarchy:

| Agent | Role |
|-------|------|
| **Planner** | Develops step-by-step plans to solve research tasks |
| **Assistant** | Executes tool calls (path generation, novelty rating) |
| **Ontologist** | Defines terms and relationships from the knowledge graph |
| **Scientist** | Synthesizes research proposals with 7 key components |
| **Hypothesis Agent** | Expands and refines the research hypothesis |
| **Outcome Agent** | Details expected findings with quantitative metrics |
| **Mechanism Agent** | Explains chemical, biological, and physical mechanisms |
| **Design Principles Agent** | Elaborates fabrication guidelines and parameters |
| **Unexpected Properties Agent** | Predicts emergent behaviors and side-effects |
| **Comparison Agent** | Benchmarks against existing technologies |
| **Novelty Agent** | Highlights advances over current knowledge |
| **Critic Agent** | Provides peer-review critique and improvement suggestions |

### Core Components

- **Knowledge Graph**: A large-scale ontological graph (`large_graph_simple_giant.graphml`) containing bio-inspired material concepts and their relationships
- **Node Embeddings**: Pre-computed embeddings (`BAAI/bge-large-en-v1.5`) for semantic similarity search
- **Path Sampling**: Random walks or shortest paths between concepts to discover interdisciplinary connections
- **Literature Validation**: Semantic Scholar API integration for novelty assessment

### Research Generation Pipeline

```
Knowledge Graph → Path Sampling → Ontologist Analysis → Scientist Proposal
                                                              ↓
PDF/Audio Output ← Critic Review ← 7 Expansion Agents ← 7-Component Draft
                                                              ↓
                                          Novelty & Feasibility Rating
```

---

## Key Features

### 1. Automated Hypothesis Generation
- Generates structured research proposals with: hypothesis, outcome, mechanisms, design principles, unexpected properties, comparison, and novelty sections
- Each section is expanded by specialized agents with quantitative details

### 2. Knowledge Graph Reasoning
- Discovers hidden connections between seemingly unrelated scientific concepts
- Supports both random exploration and targeted keyword-based path generation

### 3. Interactive Sidebar (Bilingual)
- Real-time review interface for each research section
- Accept/Reject/Rewrite actions with automatic regeneration
- Chinese/English labels for accessibility

### 4. Multi-Modal Output
- **PDF Reports**: Comprehensive research dossiers with markdown formatting
- **Audio Summaries**: Podcast-style narration via OpenAI TTS

### 5. Evaluation & Tracking
- Logs concept path coverage and edge novelty metrics
- Computes semantic similarity against existing literature
- Tracks unique edges explored across sessions

---

## Project Structure

```
SciAgentsDiscovery/
├── ScienceDiscovery/           # Core Python package
│   ├── __init__.py
│   ├── agents.py               # 12 specialized AI agents
│   ├── graph.py                # Knowledge graph loading
│   ├── llm_config.py           # LLM configurations
│   └── utils.py                # Utility functions
├── Notebooks/
│   ├── SciAgents_..._automated.ipynb      # Automated multi-agent framework
│   ├── SciAgents_..._non-automated.ipynb  # Pre-programmed sequence framework
│   └── graph_giant_component_LLMdiscovery_example/
│       ├── output_research_*.md           # Generated research outputs
│       ├── audio_scripts/                 # TTS audio summaries
│       └── evaluation/                    # Tracking metrics
├── README.md
├── setup.py
└── LICENSE.txt
```

---

## Requirements

### APIs
- **OpenAI API Key**: For GPT-4o/GPT-4 Turbo agents and TTS
- **Semantic Scholar API Key**: For literature search and novelty validation

### Python Packages
```bash
pip install -e .  # Install ScienceDiscovery package

# Additional dependencies
pip install git+https://github.com/lamm-mit/GraphReasoning
pip install autogen sentence-transformers transformers networkx weasyprint
```

### Data Assets
Download from Hugging Face (`lamm-mit/bio-graph-1K`):
```python
from huggingface_hub import hf_hub_download

# Knowledge Graph
hf_hub_download(
    repo_id='lamm-mit/bio-graph-1K', 
    filename='large_graph_simple_giant.graphml',
    local_dir='./graph_giant_component'
)

# Node Embeddings
hf_hub_download(
    repo_id='lamm-mit/bio-graph-1K',
    filename='embeddings_simple_giant_ge-large-en-v1.5.pkl',
    local_dir='./graph_giant_component'
)
```

---

## Usage

### 1. Configure API Keys
Set environment variables before running:
```bash
export OPENAI_API_KEY="your-openai-api-key"
export SEMANTIC_SCHOLAR_API_KEY="your-semantic-scholar-api-key"
```

### 2. Run the Notebooks
```bash
cd Notebooks
jupyter notebook SciAgents_ScienceDiscovery_GraphReasoning_automated.ipynb
```

### 3. Generate Research
Execute cells sequentially:
1. Load knowledge graph and initialize agents
2. Run `user.initiate_chat()` with your research prompt
3. Review outputs in the sidebar
4. Save PDF and audio artifacts

### 4. Track Metrics
Check evaluation logs for:
- Novelty scores against existing literature
- Concept path coverage statistics

---

## Example Output

The system generates comprehensive research dossiers including:
- **Knowledge Graph Path**: Conceptual connections between topics
- **Research Proposal**: 7-component structured hypothesis
- **Expanded Sections**: Detailed scientific analysis
- **Critical Review**: Strengths, weaknesses, and improvements
- **Audio Summary**: Podcast-style narration

---

## References

This work builds upon:

```bibtex
@article{ghafarollahi2024sciagents,
  title={SciAgents: Automating Scientific Discovery Through Bioinspired Multi-Agent Intelligent Graph Reasoning},
  author={Ghafarollahi, Alireza and Buehler, Markus J},
  journal={Advanced Materials},
  pages={2413523},
  year={2024},
  publisher={Wiley Online Library}
}

@article{buehler2024graphreasoning,
  author={Markus J. Buehler},
  title={Accelerating Scientific Discovery with Generative Knowledge Extraction, Graph-Based Representation, and Multimodal Intelligent Graph Reasoning},
  journal={Machine Learning: Science and Technology},
  year={2024},
  url={http://iopscience.iop.org/article/10.1088/2632-2153/ad7228},
}
```

---

## License

MIT License - See [LICENSE.txt](LICENSE.txt) for details.
