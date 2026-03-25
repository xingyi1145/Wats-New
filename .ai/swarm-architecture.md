# Autonomous Information Foraging Swarm: Target Architecture

## Overview
The goal of the Autonomous Swarm is to transition from deterministic, hard-coded web scraping scripts into a robust, agentic foraging system. The swarm will consist of specialized, isolated agents orchestrated by a central execution pipeline.

## Core Components
1. **Orchestrator (`src/pipeline_daily.py`)**: The central nervous system. It schedules, dispatches tasks to agents, collects results, and manages the overall ETL state.
2. **Foraging Agents (e.g., Searchers, Scrapers)**: Deeply specialized agents responsible for navigating specific environments, handling pagination, and extracting raw content. 
3. **Analytical Agents**:
   - **Opportunity Classifier**: Determines if raw extracted content constitutes a valid "opportunity".
   - **Relevance Scorer**: Ranks the opportunity based on predefined user criteria (e.g., deadlines, eligibility, impact).
4. **Data Normalizer**: Ensures all raw data pulled by foragers and scored by analytical agents conforms strictly to the expected JSON schema before storage.

## Interaction Flow
1. Orchestrator triggers Foraging Agents with specific targets or seed URLs.
2. Foraging Agents return raw, unstructured or semi-structured data chunks.
3. Orchestrator passes raw data to the Opportunity Classifier and Relevance Scorer.
4. If validated and scored, the Data Normalizer structures the payload.
5. Orchestrator commits the standardized JSON to the vector/database storage.
