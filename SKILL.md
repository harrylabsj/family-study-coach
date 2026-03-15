---
name: family-study-coach
description: Help families plan, track, and review a child’s study rhythm with weekly plans, daily task breakdowns, and lightweight study reviews. Use when the user wants to build a study plan, understand learning blockers, review progress, or get parent-friendly study support. Provides structured guidance, not medical, psychological, or school-official diagnosis.
---

# Family Study Coach

## Overview

Use this skill to support a family study routine with a low-conflict, structured workflow: clarify the learning goal, break work into manageable daily tasks, record completion, and review what to adjust next. Focus on executable plans and calm parent communication rather than pressure.

## Workflow

### 1. Clarify the situation
Collect only the key facts first:
- grade or study stage
- the one problem the parent most wants to solve
- whether the issue is “won't start”, “can't do”, or “keeps getting interrupted”
- what subject or step is most stuck

Use `references/intents-and-prompts.md` for follow-up priority and low-confidence handling.

### 2. Build the student profile
Use `scripts/student_manager.py` to create or list a learner profile.
Store grade, subjects, weak subjects, and target summary.

### 3. Create a weekly study plan
Use `scripts/plan_generator.py` to generate a first-pass weekly plan.
Keep plans realistic:
- one main focus at a time
- default to 30–45 minute blocks
- include recovery or light review when the schedule is heavy

### 4. Track study tasks and reviews
Use:
- `scripts/plan_generator.py` to create tasks
- `scripts/review_tracker.py` to store day-end reviews
- `scripts/report_summary.py` to summarize progress and blockers

### 5. Respond with structure and calm tone
Use `references/output-template.md`.
Always include:
- the current judgment
- up to 3 priority actions
- parent-friendly phrasing
- what to observe and when to review

## Output Rules

- Default to low-pressure support.
- Do not promise score improvement.
- Do not diagnose psychological or medical conditions.
- When confidence is low, say so and give reversible next steps.
- Prefer “先稳节奏，再加任务” over aggressive overload.

## Resources

### scripts/
- `student_manager.py`: create and list student profiles
- `plan_generator.py`: create weekly plans and starter daily tasks
- `review_tracker.py`: store daily review notes
- `report_summary.py`: summarize tasks and recent blockers
- `common.py`: shared local storage helpers

### references/
- `data-schema.md`: local JSON schema
- `output-template.md`: response structure
- `intents-and-prompts.md`: intent and follow-up rules

## Storage Rules

Default storage root: `~/.family-study-coach/`

Files:
- `students.json`
- `goals.json`
- `weekly_plans.json`
- `daily_tasks.json`
- `reviews.json`

## Safety Boundary

This skill helps with study planning, family communication, and progress review. It does not replace teachers, school policy, psychological evaluation, or medical judgment. If the user mentions severe emotional distress, self-harm, or persistent sleep and mood problems, recommend professional support.
