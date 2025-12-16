# CSS — Creator Signal Scoring Engine (Capstone)

A lightweight decision-support engine that ingests qualitative signals from Notion, scores and ranks them using transparent heuristics, and optionally operationalises top-priority items by pushing them into Trello for execution.

Built as a capstone project to demonstrate end-to-end data engineering, decision logic, and workflow integration using Python and Streamlit.

---

## ✨ What this does

The CSS engine helps teams answer a simple but recurring question:

> **“Which signals should we act on now, and why?”**

It provides:
- Deterministic, explainable scoring (no black-box ML)
- Clear Tier 1 / Tier 2 / Tier 3 prioritisation
- One-click demo execution via a Streamlit UI
- Safe reset controls for repeatable demos

---

## 🧠 Scoring Framework (CSS v0)

Each signal is scored on a **1–5 scale** across five dimensions:

| Dimension | Description |
|---------|------------|
| **A** | Strategic Alignment |
| **V** | Value / Upside |
| **F** | Feasibility |
| **R** | Risk (penalty) |
| **T** | Time Sensitivity |

The weighted **Impact Score (0–100)** is computed as:

Impact = (0.28 × A + 0.28 × V + 0.20 × F + 0.14 × T − 0.10 × R) × 20

Confidence acts as a multiplier to down-weight uncertain signals.

### Tiering
- **Tier 1 (Act now)** → score ≥ 75  
- **Tier 2 (Test)** → score ≥ 55  
- **Tier 3 (Defer)** → score < 55  

All scoring logic is deterministic and fully auditable.

---

## 🏗️ Project Structure

lunim_intelligence_engine_with_streamlit/
│
├── app.py # Streamlit UI  
├── css_engine/  
│ ├── __init__.py  
│ ├── engine.py # Scoring logic (pure)  
│ ├── notion_utils.py # Notion I/O  
│ ├── trello_utils.py # Trello I/O  
│
├── ranked_signals.csv # Exported rankings  
├── pyproject.toml  
├── .env # Secrets (not committed)  
└── README.md  

Design principles:
- UI separated from logic
- Pure scoring functions
- Side effects isolated to utilities
- Demo-safe reset controls

---

## 🔌 Integrations

### Notion
- Source of raw qualitative signals
- Destination for computed `impact_score` and `tier`

### Trello
- Tier 1 signals are pushed to a configurable Backlog list
- Cards include full scoring breakdown for explainability
- Reset deletes **only system-created cards**

---

## 🚀 Running the app

### 1️⃣ Install dependencies

uv sync

### 2️⃣ Set environment variables

Create a `.env` file:

NOTION_API_KEY=your_notion_key  
NOTION_DATABASE_ID=your_database_id  

TRELLO_API_KEY=your_trello_key  
TRELLO_TOKEN=your_trello_token  
TRELLO_BACKLOG_LIST_ID=your_backlog_list_id  

### 3️⃣ Launch Streamlit

uv run streamlit run app.py

Open: http://localhost:8501

---

## 🖥️ Streamlit UI actions

### ▶️ Run scoring (dry run)
- Scores signals
- Displays ranked results
- No writes to Notion or Trello

### 🚀 Run scoring + push to Trello
- Scores signals
- Writes results back to Notion
- Pushes Tier 1 signals to Trello Backlog

### 🔁 Reset demo state
- Clears computed fields in Notion
- Deletes Trello cards created by the system
- Leaves source data and manual cards untouched

This makes demos fully repeatable.

---

## 📊 Outputs

- ranked_signals.csv — full scored dataset
- Updated Notion properties (impact_score, tier)
- Trello cards for Tier 1 signals with scoring breakdown

---

## 🛡️ Safety & Demo Controls

- No destructive operations on source text
- Trello resets scoped to system-created cards only
- Dry-run mode available for safe previews
- Designed for internal demos and decision workshops

---

## 🧩 Future extensions (out of scope)

- Interactive weight sliders
- Signal clustering / themes
- LLM-assisted scoring
- Multi-board Trello routing
- Role-based UI controls

---

## 👤 Author

David Adeleye  
MSc Applied Data Science  
Capstone Project
