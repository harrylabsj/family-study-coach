#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--student-id', required=True); args=p.parse_args()
    tasks=read_json('daily_tasks.json')['tasks']; reviews=read_json('reviews.json')['reviews']
    ts=[t for t in tasks if t['student_id']==args.student_id]; rs=[r for r in reviews if r['student_id']==args.student_id]
    out={'student_id':args.student_id,'task_count':len(ts),'done_count':sum(1 for t in ts if t['status']=='done'),'review_count':len(rs),'recent_blockers':[b for r in rs[-3:] for b in r['blockers']]}
    print(json.dumps(out, ensure_ascii=False, indent=2))
