#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json, now_iso, slugify

if __name__ == '__main__':
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd', required=True)
    a=sub.add_parser('add'); a.add_argument('--name', required=True); a.add_argument('--grade', required=True); a.add_argument('--subjects', nargs='*', default=[]); a.add_argument('--weak-subjects', nargs='*', default=[]); a.add_argument('--target-summary', default='')
    l=sub.add_parser('list')
    args=p.parse_args(); data=read_json('students.json')
    if args.cmd=='add':
        sid='stu_'+slugify(args.name); rec={'student_id':sid,'name':args.name,'grade':args.grade,'school_stage':'高中' if '高' in args.grade else '初中','subjects':args.subjects,'weak_subjects':args.weak_subjects,'target_summary':args.target_summary,'available_time_slots':[],'constraints':[],'guardian_role':'parent','created_at':now_iso(),'updated_at':now_iso()}; data['students'].append(rec); write_json('students.json', data); print(json.dumps(rec, ensure_ascii=False, indent=2))
    else: print(json.dumps(data, ensure_ascii=False, indent=2))
