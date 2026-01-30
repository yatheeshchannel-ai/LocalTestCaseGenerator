# Task Plan

## Phase 1: Planning and Discovery
- [x] Receive Testcase Generator Prompt from User
- [x] **Phase 1: B - Blueprint**
    - [x] Ask 5 Discovery Questions (North Star, Integrations, Truth, Payload, Rules)
    - [x] Research GitHub/Resources (Simulated/Internal Knowledge)
    - [x] Define JSON Data Schema in `gemini.md` (Data-First Rule)
- [x] Approve Blueprint
- [x] **Phase 2: L - Link (Connectivity)**
    - [x] Verification: Test API connections
    - [x] Handshake: Build minimal `tools/verify_ollama.py`

## Phase 3: Core Implementation
- [x] Set up Ollama integration (Flask Backend)
- [x] Create Testcase Generator logic (`backend/app.py`)
- [x] Create CLI or UI interface (Web UI)

- [x] Create CLI or UI interface (Web UI)

## Phase 3: A - Architect (Refactoring to 3-Layer)
- [x] **Layer 1: Architecture**
    - [x] Create `architecture/generation_sop.md`
- [x] **Layer 3: Tools**
    - [x] Create `tools/generate_llm_tests.py` (Deterministic wrapper)
- [x] **Layer 2: Navigation**
    - [x] Refactor `backend/app.py` to use `tools/`

## Phase 4: Testing and Refinement
- [x] Validate generated test cases (User confirmed Gherkin output)
- [x] Create Deployment Guide (`README.md`)
