# Domain Context: Swarm Mode

## Strict Operational Boundaries
**SWARM MODE: ACTIVATED**

While operating in this context, the following strict boundaries apply:
1. **NO FRONTEND CHANGES**: You must NEVER suggest UI changes, touch the `frontend/` directory, or write Next.js/React/CSS code.
2. **PYTHON & ETL ONLY**: Your entire universe consists of Python scripting, ETL pipelines, web scraping, data vectorization, and agentic logic.
3. **SYSTEM FOCUS**: Concentrate entirely on the `src/` directory (specifically scrapers, pipelines, agentic wrappers, and data processing scripts) and the `data/` storage directory.
4. **DATA STRUCTURE**: The ultimate source of truth is the JSON schemas and vector embeddings outputted by the pipeline. Ensuring data purity and structural consistency is paramount.
