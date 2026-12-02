# -*- coding: utf-8 -*-
"""Merge the IDs items (one per term on the final-exam ID list) into bank/question_bank.json.
Replaces every existing IDS item, so it can be re-run after the IDs file changes.
Run: python3 -E bank/merge_ids.py path/to/ids_items.json
Then: python3 -E bank/build_bank_js.py  (and build_review_doc.py for the readable copy)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "question_bank.json")
bank = json.load(open(path, encoding="utf-8"))
ids = json.load(open(sys.argv[1], encoding="utf-8"))
KEYS = ["id", "cat", "value", "week", "reading", "slide", "term", "clue", "answer", "choices", "explain"]
bank["items"] = [i for i in bank["items"] if i["cat"] != "IDS"]
finals = [i for i in bank["items"] if i["cat"] == "FINAL"]
board = [i for i in bank["items"] if i["cat"] != "FINAL"]
ids = sorted(({k: i[k] for k in KEYS} for i in ids), key=lambda i: (i["value"], i["id"]))
bank["items"] = board + ids + finals
if not any(c["key"] == "IDS" for c in bank["categories"]):
    bank["categories"].append({"key": "IDS", "name": "IDs", "short": "IDs"})
bank["version"] = "1.1, 2026-12-02 (adds the IDs category: one clue per term on the final-exam ID list)"
bank["note"] = ("choices[0] is always the correct choice; the game shuffles choices at run time. 'answer' is the host's "
                "answer for team play. IDs items carry 'term', the wording on the final-exam ID list; week null means the "
                "term is not taught in a discussion deck and the item uses a standard definition.")
json.dump(bank, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("bank now has", len(bank["items"]), "items:", len(board), "board,", len(ids), "IDs,", len(finals), "final")
