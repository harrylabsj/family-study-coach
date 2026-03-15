#!/usr/bin/env python3
from __future__ import annotations
import json, os, re
from pathlib import Path
from datetime import datetime, timezone, timedelta

TZ = timezone(timedelta(hours=8))

def now_iso():
    return datetime.now(TZ).replace(microsecond=0).isoformat()

def storage_root() -> Path:
    p = Path(os.environ.get('FAMILY_STUDY_COACH_HOME', '~/.family-study-coach')).expanduser()
    p.mkdir(parents=True, exist_ok=True)
    return p

def ensure_files():
    root = storage_root()
    defaults = {
        'students.json': {'students': []},
        'goals.json': {'goals': []},
        'weekly_plans.json': {'plans': []},
        'daily_tasks.json': {'tasks': []},
        'reviews.json': {'reviews': []},
    }
    for name, data in defaults.items():
        path = root / name
        if not path.exists():
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def read_json(name):
    ensure_files(); path = storage_root()/name
    return json.loads(path.read_text(encoding='utf-8'))

def write_json(name, data):
    ensure_files(); path = storage_root()/name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def slugify(text):
    text = re.sub(r'\s+', '-', text.strip().lower())
    text = re.sub(r'[^a-z0-9\-\u4e00-\u9fff]+', '-', text)
    return re.sub(r'-+', '-', text).strip('-') or 'item'
