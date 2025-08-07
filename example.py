#!/usr/bin/env python3
"""
Example usage of the Meeting Prep AI Agent.

This script demonstrates how to use the meeting preparation system
with sample data instead of user input.
"""

import os
from dotenv import load_dotenv
from crewai import Crew
from tasks import MeetingPreparationTasks
from agents import MeetingPreparationAgents

# Load environment variables
load_dotenv()

def run_example():
    """Run the meeting prep agent with example data."""
    
    # Check if API keys are set
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ Error: OPENAI_API_KEY not found in environment variables.")
        print("Please copy .env.example to .env and add your API keys.")
        return
    
    if not os.getenv('SERPER_API_KEY'):
        print("❌ Error: SERPER_API_KEY not found in environment variables.")
        print("Please copy .env.example to .env and add your API keys.")
        return
    
    print("🚀 Meeting Prep AI Agent - Example Run")
    print("=" * 50)
    
    # Example meeting data
    participants = "john.doe@techcorp.com, jane.smith@innovate.io"
    context = "Strategic partnership discussion for AI technology integration"
    objective = "Explore potential collaboration opportunities and establish next steps"
    
    print(f"📧 Participants: {participants}")
    print(f"📋 Context: {context}")
    print(f"🎯 Objective: {objective}")
    print()
    
    # Initialize task and agent classes
    tasks = MeetingPreparationTasks()
    agents = MeetingPreparationAgents()
    
    print("🤖 Initializing AI agents...")
    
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
    print("⏳ This may take a few minutes...")
    
    # Create and execute crew
    crew = Crew(
        agents=[researcher, industry_analyst, strategist, coordinator],
        tasks=[research_task, analysis_task, strategy_task, briefing_task],
        verbose=True
    )
    
    try:
        # Execute the crew
        result = crew.kickoff()
        
        # Display results
        print("\n" + "=" * 60)
        print("🎯 MEETING PREPARATION COMPLETE")
        print("=" * 60)
        print(result)
        print("\n" + "=" * 60)
        
        # Save results to file
        with open("meeting_briefing_example.txt", "w", encoding="utf-8") as f:
            f.write("MEETING PREPARATION BRIEFING\n")
            f.write("=" * 40 + "\n\n")
            f.write(f"Participants: {participants}\n")
            f.write(f"Context: {context}\n")
            f.write(f"Objective: {objective}\n\n")
            f.write("BRIEFING RESULTS:\n")
            f.write("-" * 20 + "\n")
            f.write(str(result))
        
        print("💾 Results saved to 'meeting_briefing_example.txt'")
        
    except Exception as e:
        print(f"❌ Error during execution: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Check your API keys in .env file")
        print("2. Ensure you have internet connectivity")
        print("3. Verify your OpenAI API key has sufficient credits")

def main():
    """Main function."""
    print("Meeting Prep AI Agent - Example")
    print("This example demonstrates the system with sample data.")
    print()
    
    choice = input("Run example? (y/n): ").lower().strip()
    
    if choice in ['y', 'yes']:
        run_example()
    else:
        print("Example cancelled. Run 'python main.py' for interactive mode.")

if __name__ == "__main__":
    main()