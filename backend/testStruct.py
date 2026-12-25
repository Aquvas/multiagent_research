from core.llm import get_llm
from schemas.research import ResearchPlan

llm = get_llm()

structured_llm = llm.with_structured_output(
    ResearchPlan,
    method="json_schema"
)

response = structured_llm.invoke(
    """
    Create a concise research plan for the following question:

    How will AI impact software engineering jobs?

    Generate 2 to 3 distinct research tasks.
    Keep objectives and search queries short.
    """
)

print(response.model_dump_json(indent=4))

print("\nResponse type:", type(response))