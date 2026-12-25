from pydantic import BaseModel, Field


class ResearchTask(BaseModel):

    task_id: int = Field(
        description="Unique identifier of the research task"
    )

    topic: str = Field(
        description="Topic to investigate"
    )

    objective: str = Field(
        description="Specific objective of the research task"
    )

    search_queries: list[str] = Field(
        min_length=1,
        max_length=3,
        description="Search queries for collecting information"
    )


class ResearchPlan(BaseModel):

    research_question: str = Field(
        description="Original research question"
    )

    tasks: list[ResearchTask] = Field(
        min_length=2,
        max_length=3,
        description="Individual research tasks"
    )