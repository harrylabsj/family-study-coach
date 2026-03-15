#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--task-id', required=True); p.add_argument('--status', required=True, choices=['todo','doing','done','skipped']); p.add_argument('--actual-minutes', type=int, default=None); args=p.parse_args()
    data=read_json('daily_tasks.json')
    task=next((t for t in data['tasks'] if t['task_id']==args.task_id), None)
    if not task: raise SystemExit('task not found')
    task['status']=args.status
    if args.actual_minutes is not None: task['actual_minutes']=args.actual_minutes
    write_json('daily_tasks.json', data)
    print(json.dumps(task, ensure_ascii=False, indent=2))
