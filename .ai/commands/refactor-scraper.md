# Command: Refactor Scraper

## Purpose
A step-by-step procedural loop for taking an existing deterministic Python script and converting it into a modular, agentic component of the Autonomous Swarm.

## Procedural Loop

**Step 1: Analyze & Deconstruct**
- Review the legacy script (e.g., `src/scrape_wat2do.py` or similar).
- Identify the target acquisition logic (finding targets), extraction logic (parsing HTML/API), and data storage logic.
- Strip away direct database or file-writing logic to isolate pure extraction.

**Step 2: Define the Agent Interface**
- Create a class or function wrapper representing the Agent.
- Define a strict Pydantic model or TypedDict for the expected return type (the output contract).

**Step 3: Implement Resiliency & Rate-Limiting**
- Wrap target requests in retry blocks with exponential backoff.
- Add randomized jitter to request intervals.
- Ensure comprehensive `try/except` blocks capture specific transient errors (Timeout, ConnectionError) without crashing.

**Step 4: Prompt/Logic integration (For LLM/Agentic extraction)**
- If transitioning to LLM-based extraction (e.g., `agentic_spider.py`), integrate the specific prompt required to parse the unstructured data into the target schema.

**Step 5: STRICT VALIDATION (CRITICAL)**
- Run the newly refactored agent logic in isolation.
- Verify that the agent's output **perfectly** maps to our required JSON data schema.
- Do NOT proceed to Orchestrator integration until the schema validates completely.

**Step 6: Orchestrator Integration**
- Import the new agent into `src/pipeline_daily.py` (or the relevant pipeline).
- Plumb the verified output directly into the ingestion/vectorization queue.
