import time
from core.llm import get_llm

llm = get_llm()

start = time.perf_counter()

response = llm.invoke(
    "Explain multi-agent AI systems in three short points."
)

end = time.perf_counter()

print("Response:")
print(response.content)

print("\nExecution time:", round(end - start, 2), "seconds")

print("\nMetadata:")
print(response.response_metadata)