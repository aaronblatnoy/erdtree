"""finetune/site_values.py - values that differ per installation.

The public defaults are made up. An owner keeps their own values in a private JSON file outside
the repository, read from $ERDTREE_SITE or ~/.config/erdtree/site.json, for example:

    {"user": "someone"}

Keys not present in the file keep their default.
"""
import json
import os

DEFAULTS = {
    "user": "jcarter",  # the interactive login used in sample process tables and crontab listings
}


def _load() -> dict:
    values = dict(DEFAULTS)
    path = os.path.expanduser(os.environ.get("ERDTREE_SITE") or "~/.config/erdtree/site.json")
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (FileNotFoundError, NotADirectoryError):
        return values
    values.update({k: v for k, v in data.items() if k in DEFAULTS and isinstance(v, str) and v})
    return values


SITE = _load()
SITE_USER = SITE["user"]
