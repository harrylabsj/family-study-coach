#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--student-id', required=True); p.add_argument('--date', required=True); p.add_argument('--completed-tasks', nargs='*', default=[]); p.add_argument('--unfinished-tasks', nargs='*', default=[]); p.add_argument('--blockers', nargs='*', default=[]); p.add_argument('--energy-score', type=int, default=3); p.add_argument('--focus-score', type=int, default=3); p.add_argument('--adjustment-suggestion', default=''); args=p.parse_args()
    data=read_json('reviews.json'); rec={'review_id':f'review_{args.student_id}_{args.date}','student_id':args.student_id,'date':args.date,'completed_tasks':args.completed_tasks,'unfinished_tasks':args.unfinished_tasks,'blockers':args.blockers,'energy_score':args.energy_score,'focus_score':args.focus_score,'adjustment_suggestion':args.adjustment_suggestion}; data['reviews'].append(rec); write_json('reviews.json', data); print(json.dumps(rec, ensure_ascii=False, indent=2))
