# css_engine/engine.py

from pydantic import BaseModel
from typing import Optional, List
import pandas as pd

class Signal(BaseModel):
    page_id: str
    signal_text: str
    programme_hint: Optional[str]
    confidence: Optional[str]
    time_sensitivity: Optional[str]

    A_alignment: int = 0
    V_value: int = 0
    F_feasibility: int = 0
    R_risk: int = 0
    T_time: int = 0
    confidence_score: int = 0
    impact_score: int = 0
    tier: str = ""

# ---------- scoring helpers ----------

def map_confidence(conf: Optional[str]) -> int:
    return {"low": 2, "medium": 3, "high": 5}.get(str(conf).lower(), 3)

def map_time(ts: Optional[str]) -> int:
    return {"later": 2, "soon": 4, "now": 5}.get(str(ts).lower(), 3)

def score_alignment(programme: Optional[str]) -> int:
    core = {"studio", "film suite", "tabb", "digital services"}
    return 5 if programme and programme.lower() in core else 3

def score_value(text: str) -> int:
    keywords = ["revenue", "fund", "funding", "growth", "market", "scale"]
    return min(5, 3 + sum(k in text.lower() for k in keywords))

def score_feasibility(text: str) -> int:
    easy = ["pilot", "mvp", "test", "prototype", "experiment"]
    return min(5, 3 + sum(k in text.lower() for k in easy))

def score_risk(text: str) -> int:
    risky = ["legal", "compliance", "privacy", "regulat"]
    return min(5, 2 + sum(k in text.lower() for k in risky))

def impact_score(a, v, f, r, t) -> int:
    weighted = (0.28*a + 0.28*v + 0.20*f + 0.14*t - 0.10*r)
    return int(max(0, min(100, weighted * 20)))

def assign_tier(score: int) -> str:
    if score >= 75:
        return "Tier 1 (Act now)"
    if score >= 55:
        return "Tier 2 (Test)"
    return "Tier 3 (Defer)"

# ---------- main scoring pipeline ----------

def score_signals(signals: List[Signal]) -> pd.DataFrame:
    for s in signals:
        s.A_alignment = score_alignment(s.programme_hint)
        s.V_value = score_value(s.signal_text)
        s.F_feasibility = score_feasibility(s.signal_text)
        s.R_risk = score_risk(s.signal_text)
        s.T_time = map_time(s.time_sensitivity)
        s.confidence_score = map_confidence(s.confidence)

        base = impact_score(
            s.A_alignment, s.V_value, s.F_feasibility, s.R_risk, s.T_time
        )

        s.impact_score = int(base * (s.confidence_score / 5))
        s.tier = assign_tier(s.impact_score)

    df = pd.DataFrame([s.model_dump() for s in signals])
    return df.sort_values("impact_score", ascending=False)
