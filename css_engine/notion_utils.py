# css_engine/notion_utils.py

from notion_client import Client
from dotenv import load_dotenv
import os
from typing import List
from css_engine.engine import Signal

load_dotenv()

notion = Client(auth=os.environ["NOTION_API_KEY"])
DATABASE_ID = os.environ["NOTION_DATABASE_ID"]

def fetch_signals() -> List[Signal]:
    signals = []
    cursor = None

    while True:
        resp = notion.databases.query(
            database_id=DATABASE_ID,
            start_cursor=cursor
        )

        for page in resp["results"]:
            props = page["properties"]

            def select_name(prop):
                return prop["select"]["name"] if prop and prop["select"] else None

            signals.append(
                Signal(
                    page_id=page["id"],
                    signal_text="".join(
                        t["plain_text"]
                        for t in props["signal_text"]["rich_text"]
                    ),
                    programme_hint=select_name(props.get("programme_hint")),
                    confidence=select_name(props.get("confidence")),
                    time_sensitivity=select_name(props.get("time_sensitivity")),
                )
            )

        if not resp.get("has_more"):
            break
        cursor = resp.get("next_cursor")

    return signals

def write_back(signals: List[Signal]):
    for s in signals:
        notion.pages.update(
            page_id=s.page_id,
            properties={
                "impact_score": {"number": s.impact_score},
                "tier": {"select": {"name": s.tier}},
            }
        )

def reset_notion(signals: List[Signal]):
    for s in signals:
        notion.pages.update(
            page_id=s.page_id,
            properties={
                "impact_score": {"number": None},
                "tier": {"select": None},
            }
        )
