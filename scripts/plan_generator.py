#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from datetime import date, timedelta
from common import read_json, write_json, now_iso

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--student-id', required=True); p.add_argument('--week-start', required=True); p.add_argument('--focus', nargs='*', default=[]); args=p.parse_args()
    plans=read_json('weekly_plans.json'); tasks=read_json('daily_tasks.json');
    pid=f"plan_{args.student_id}_{args.week_start}"
    plan={'plan_id':pid,'student_id':args.student_id,'week_start_date':args.week_start,'weekly_focus':args.focus,'risk_notes':[],'status':'active'}
    plans['plans'].append(plan)
    base=date.fromisoformat(args.week_start)
    for i, subj in enumerate(args.focus[:5] or ['数学','英语','复盘']):
        d=(base+timedelta(days=i)).isoformat(); tasks['tasks'].append({'task_id':f'{pid}_{i+1}','plan_id':pid,'student_id':args.student_id,'date':d,'subject':subj,'task_title':f'{subj} 学习任务','task_desc':'按计划完成当日任务','estimated_minutes':40,'completion_criteria':'完成并简要复盘','priority':'high' if i<2 else 'medium','status':'todo','actual_minutes':0})
    write_json('weekly_plans.json', plans); write_json('daily_tasks.json', tasks); print(json.dumps({'plan':plan,'tasks_created':len(args.focus[:5] or ['数学','英语','复盘'])}, ensure_ascii=False, indent=2))
