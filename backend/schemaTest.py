from schemas.research import ResearchPlan,ResearchTask

task1 = ResearchTask(
    task_id=1,
    topic="Employment trends",
    objective="Study changes in software engineering jobs",
    search_queries=[
        "AI impact on software engineering employment",
        "Software developer employment trends"
    ]
)

task2 = ResearchTask(
    task_id=2,
    topic="AI automation",
    objective="Identify tasks automated by AI tools",
    search_queries=[
        "AI automation in software development"
    ]
)

plan = ResearchPlan(
    research_question="How will AI impact software engineering jobs?",
    tasks=[task1, task2]
)

print(plan.model_dump_json(indent=4))
# print(ResearchPlan.model_json_schema())