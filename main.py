from dotenv import load_dotenv
load_dotenv()

from crewai import Crew
from tasks import MeetingPreparationTasks
from agents import MeetingPreparationAgents

def main():
    """Main function to run the Meeting Preparation AI Agent"""
    
    # Initialize task and agent classes
    tasks = MeetingPreparationTasks()
    agents = MeetingPreparationAgents()

    print("## Welcome to the Meeting Prep AI Agent")
    print('=' * 50)
    
    # Get user inputs
    participants = input("Enter participant emails (comma-separated): ").strip()
    context = input("Meeting context/topic: ").strip()
    objective = input("Your meeting objective: ").strip()
    
    if not all([participants, context, objective]):
        print("Error: All fields are required!")
        return

    print("\n🤖 Initializing AI agents...")
    
    # Create specialized agents
    researcher = agents.research_agent()
    industry_analyst = agents.industry_analysis_agent()
    strategist = agents.meeting_strategy_agent()
    coordinator = agents.summary_and_briefing_agent()

    print("✅ Agents created successfully!")
    print("\n📋 Creating tasks...")

    # Create tasks with dependencies
    research_task = tasks.research_task(researcher, participants, context)
    analysis_task = tasks.industry_analysis_task(industry_analyst, participants, context)
    strategy_task = tasks.meeting_strategy_task(strategist, context, objective)
    briefing_task = tasks.summary_and_briefing_task(coordinator, context, objective)

    # Set task dependencies
    strategy_task.context = [research_task, analysis_task]
    briefing_task.context = [research_task, analysis_task, strategy_task]

    print("✅ Tasks configured with dependencies!")
    print("\n🚀 Starting AI crew execution...")

    # Create and execute crew
    crew = Crew(
        agents=[researcher, industry_analyst, strategist, coordinator],
        tasks=[research_task, analysis_task, strategy_task, briefing_task],
        verbose=True
    )

    # Execute the crew
    result = crew.kickoff()

    # Display results
    print("\n" + "=" * 60)
    print("🎯 MEETING PREPARATION COMPLETE")
    print("=" * 60)
    print(result)
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()