from crewai import Agent, Task, Crew

content_writer = Agent(
    role="Content Writer",
    goal="Write a short blog post based on the given topic.",
    backstory="An AI-powered content writer specializing in writing engaging articles."
)

task = Task(
    description="Write a 200-word blog post about the benefits of AI in daily life.",
    agent=content_writer
)

crew = Crew(
    agents=[content_writer],
    tasks=[task]
)

result = crew.kickoff()

print("Generated Blog Post:")
print(result)
