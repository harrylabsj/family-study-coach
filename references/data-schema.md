# Data Schema

Default storage root: `~/.family-study-coach/`

## Directory layout

```text
~/.family-study-coach/
├── students.json
├── goals.json
├── weekly_plans.json
├── daily_tasks.json
├── reviews.json
└── reports/
```

## students.json

```json
{
  "students": [
    {
      "student_id": "stu_xiaoming",
      "name": "小明",
      "grade": "高一",
      "school_stage": "高中",
      "subjects": ["数学", "英语", "物理"],
      "weak_subjects": ["数学"],
      "target_summary": "月考数学提升到 90 分",
      "available_time_slots": ["周一至周五 19:30-21:30"],
      "constraints": ["周三补课", "22:30 前休息"],
      "guardian_role": "parent",
      "created_at": "2026-03-15T11:00:00+08:00",
      "updated_at": "2026-03-15T11:00:00+08:00"
    }
  ]
}
```

## goals.json

```json
{
  "goals": [
    {
      "goal_id": "goal_001",
      "student_id": "stu_xiaoming",
      "goal_type": "weekly",
      "subject": "数学",
      "goal_desc": "完成函数基础梳理和 2 次专项练习",
      "target_date": "2026-03-22",
      "priority": "high",
      "success_criteria": "能独立完成 10 道基础题，正确率 80%"
    }
  ]
}
```

## weekly_plans.json

```json
{
  "plans": [
    {
      "plan_id": "plan_001",
      "student_id": "stu_xiaoming",
      "week_start_date": "2026-03-16",
      "weekly_focus": ["函数", "英语词汇"],
      "risk_notes": ["周三补课后容易疲惫"],
      "status": "active"
    }
  ]
}
```

## daily_tasks.json

```json
{
  "tasks": [
    {
      "task_id": "task_001",
      "plan_id": "plan_001",
      "student_id": "stu_xiaoming",
      "date": "2026-03-16",
      "subject": "数学",
      "task_title": "函数概念复习",
      "task_desc": "复习课本函数定义和例题",
      "estimated_minutes": 40,
      "completion_criteria": "能复述定义并完成 5 道例题",
      "priority": "high",
      "status": "todo",
      "actual_minutes": 0
    }
  ]
}
```

## reviews.json

```json
{
  "reviews": [
    {
      "review_id": "review_001",
      "student_id": "stu_xiaoming",
      "date": "2026-03-16",
      "completed_tasks": ["task_001"],
      "unfinished_tasks": [],
      "blockers": ["函数图像理解偏弱"],
      "energy_score": 3,
      "focus_score": 4,
      "adjustment_suggestion": "明天先做图像专项 20 分钟"
    }
  ]
}
