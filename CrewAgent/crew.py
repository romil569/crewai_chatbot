from agents import news_researcher, news_writer

class SimpleCrew:
    def __init__(self, agents, tasks):
        self.agents = agents
        self.tasks = tasks

    def run(self, topic):
        print(f"[AI] Starting Crew Execution for topic: {topic}")
        print("=" * 60)

        results = []

        # Execute research task
        print("\n[SEARCH] Executing Research Task...")
        research_result = self.agents[0].execute_task(f"Research the latest trends in {topic}")
        results.append(("Research", research_result))
        print("[SUCCESS] Research task completed.")

        # Execute writing task
        print("\n[WRITE] Executing Writing Task...")
        write_result = self.agents[1].execute_task(f"Write an article about {topic} based on this research: {research_result[:500]}...")
        results.append(("Writing", write_result))
        print("[SUCCESS] Writing task completed.")

        print("\n" + "=" * 60)
        print("[COMPLETE] Crew execution completed successfully!")
        print("=" * 60)

        return results

if __name__ == "__main__":
    # Create simple crew with our custom agents
    agents = [news_researcher, news_writer]
    tasks = ["research", "write"]  # Simplified task descriptions

    crew = SimpleCrew(agents=agents, tasks=tasks)

    # Run the crew with a topic
    topic = "AI"  # You can change this topic
    results = crew.run(topic)

    # Display results
    print("\n[RESULTS] FINAL RESULTS:")
    print("=" * 60)

    for task_name, result in results:
        print(f"\n[*] {task_name.upper()} OUTPUT:")
        print("-" * 40)
        print(result)
        print()

    print("[SUCCESS] Mission Accomplished! All tasks completed successfully.")
    print("This implementation is completely free and doesn't rely on external APIs.")
