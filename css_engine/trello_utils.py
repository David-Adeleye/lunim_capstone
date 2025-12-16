# css_engine/trello_utils.py

import requests, os
from dotenv import load_dotenv
from typing import List
from css_engine.engine import Signal

load_dotenv()

def trello_card_exists(page_id: str) -> bool:
    r = requests.get(
        f"https://api.trello.com/1/lists/{os.environ['TRELLO_BACKLOG_LIST_ID']}/cards",
        params={
            "key": os.environ["TRELLO_API_KEY"],
            "token": os.environ["TRELLO_TOKEN"],
            "fields": "desc",
        },
    )
    r.raise_for_status()
    return any(page_id in card["desc"] for card in r.json())

def create_card(signal: Signal):
    requests.post(
        "https://api.trello.com/1/cards",
        params={
            "key": os.environ["TRELLO_API_KEY"],
            "token": os.environ["TRELLO_TOKEN"],
            "idList": os.environ["TRELLO_BACKLOG_LIST_ID"],
            "name": f"[{signal.impact_score}] {signal.programme_hint}",
            "desc": (
                f"{signal.signal_text}\n\n"
                f"Notion Page ID: {signal.page_id}"
            ),
        },
    )

def push_tier1(signals: List[Signal]):
    for s in signals:
        if s.tier == "Tier 1 (Act now)" and not trello_card_exists(s.page_id):
            create_card(s)

def reset_trello():
    r = requests.get(
        f"https://api.trello.com/1/lists/{os.environ['TRELLO_BACKLOG_LIST_ID']}/cards",
        params={
            "key": os.environ["TRELLO_API_KEY"],
            "token": os.environ["TRELLO_TOKEN"],
        },
    )
    r.raise_for_status()

    for card in r.json():
        if "Notion Page ID:" in card.get("desc", ""):
            requests.delete(
                f"https://api.trello.com/1/cards/{card['id']}",
                params={
                    "key": os.environ["TRELLO_API_KEY"],
                    "token": os.environ["TRELLO_TOKEN"],
                },
            )
