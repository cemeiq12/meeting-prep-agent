from textwrap import dedent
from crewai import Task

class MeetingPreparationTasks:
    """
    Meeting Preparation Tasks
    Comprehensive task definitions for meeting preparation workflow
    """

    def research_task(self, agent, participants, context):
        """Research task for gathering participant and company information"""
        return Task(
            description=dedent(f"""\
                Conduct comprehensive research on each meeting participant and their 
                associated companies. Focus on gathering recent, relevant information 
                that could impact the meeting dynamics and outcomes.

                **Research Focus Areas:**
                - Professional backgrounds and current roles
                - Recent company news, announcements, and developments
                - Key achievements, awards, and recognition
                - Business partnerships and strategic alliances
                - Industry involvement and thought leadership
                - Recent interviews, articles, or public statements
                - Company financial performance and market position

                **Participants:** {participants}
                **Meeting Context:** {context}

                **Research Guidelines:**
                - Prioritize information from the last 6 months
                - Focus on business-relevant information
                - Identify potential conversation starters
                - Note any recent challenges or successes
                - Look for mutual connections or shared interests"""),
            expected_output=dedent("""\
                A comprehensive research report containing:
                
                **PARTICIPANT PROFILES:**
                - Detailed background for each participant
                - Current role and responsibilities
                - Recent professional activities
                
                **COMPANY INTELLIGENCE:**
                - Recent company developments
                - Market position and performance
                - Strategic initiatives and partnerships
                
                **KEY INSIGHTS:**
                - Relevant conversation topics
                - Potential areas of mutual interest
                - Recent achievements to acknowledge
                - Any challenges or opportunities to discuss"""),
            agent=agent,
            async_execution=True
        )

    def industry_analysis_task(self, agent, participants, context):
        """Industry analysis task for market trends and opportunities"""
        return Task(
            description=dedent(f"""\
                Analyze the current industry landscape relevant to the meeting context 
                and participants. Identify key trends, challenges, and opportunities 
                that could influence meeting discussions and outcomes.

                **Analysis Focus Areas:**
                - Current market trends and dynamics
                - Industry challenges and pain points
                - Emerging opportunities and growth areas
                - Competitive landscape changes
                - Regulatory or policy developments
                - Technology disruptions and innovations
                - Economic factors affecting the industry

                **Participants:** {participants}
                **Meeting Context:** {context}

                **Analysis Guidelines:**
                - Focus on trends affecting participant companies
                - Identify collaborative opportunities
                - Highlight potential threats or challenges
                - Consider regulatory and compliance impacts
                - Analyze competitive positioning"""),
            expected_output=dedent("""\
                A strategic industry analysis report including:
                
                **MARKET OVERVIEW:**
                - Current industry state and trajectory
                - Key market drivers and influences
                
                **TREND ANALYSIS:**
                - Major trends affecting the industry
                - Emerging opportunities and threats
                - Technology and innovation impacts
                
                **STRATEGIC IMPLICATIONS:**
                - How trends affect participant companies
                - Potential collaboration opportunities
                - Competitive advantages to leverage
                - Risks to address or mitigate"""),
            agent=agent,
            async_execution=True
        )

    def meeting_strategy_task(self, agent, context, objective):
        """Strategy development task for meeting tactics and talking points"""
        return Task(
            description=dedent(f"""\
                Develop a comprehensive meeting strategy based on the research findings 
                and industry analysis. Create tactical approaches, talking points, and 
                strategic questions to achieve the meeting objectives.

                **Strategy Development Areas:**
                - Opening conversation starters and ice breakers
                - Key talking points aligned with objectives
                - Strategic questions to uncover opportunities
                - Negotiation tactics and positioning strategies
                - Relationship-building approaches
                - Potential objection handling
                - Meeting flow and agenda suggestions

                **Meeting Context:** {context}
                **Meeting Objective:** {objective}

                **Strategy Guidelines:**
                - Align all tactics with stated objectives
                - Build on research insights and industry trends
                - Create multiple conversation pathways
                - Prepare for different meeting scenarios
                - Focus on mutual value creation"""),
            expected_output=dedent("""\
                A comprehensive meeting strategy guide containing:
                
                **OPENING STRATEGY:**
                - Conversation starters and ice breakers
                - Relationship-building approaches
                
                **KEY TALKING POINTS:**
                - Primary discussion topics
                - Supporting evidence and examples
                - Value propositions to present
                
                **STRATEGIC QUESTIONS:**
                - Discovery questions to ask
                - Qualifying questions for opportunities
                - Questions to uncover pain points
                
                **TACTICAL APPROACHES:**
                - Negotiation strategies
                - Objection handling techniques
                - Meeting flow recommendations"""),
            agent=agent
        )

    def summary_and_briefing_task(self, agent, context, objective):
        """Final briefing compilation task"""
        return Task(
            description=dedent(f"""\
                Compile all research findings, industry analysis, and strategic 
                recommendations into a comprehensive, executive-level briefing document. 
                The briefing should be clear, actionable, and focused on meeting success.

                **Briefing Components:**
                - Executive summary of key findings
                - Participant profiles and company intelligence
                - Industry context and strategic implications
                - Meeting strategy and tactical recommendations
                - Action items and preparation checklist
                - Risk assessment and mitigation strategies

                **Meeting Context:** {context}
                **Meeting Objective:** {objective}

                **Briefing Guidelines:**
                - Prioritize most critical information
                - Ensure actionable recommendations
                - Include specific examples and talking points
                - Provide clear next steps
                - Format for easy reference during meeting"""),
            expected_output=dedent("""\
                A professional meeting briefing document with:
                
                **EXECUTIVE SUMMARY:**
                - Key findings and recommendations
                - Critical success factors
                - Primary risks and opportunities
                
                **PARTICIPANT INTELLIGENCE:**
                - Detailed participant profiles
                - Company backgrounds and recent developments
                - Relationship mapping and connection points
                
                **STRATEGIC BRIEFING:**
                - Industry context and market dynamics
                - Competitive landscape insights
                - Strategic opportunities and threats
                
                **MEETING PLAYBOOK:**
                - Recommended talking points
                - Strategic questions to ask
                - Conversation flow suggestions
                - Objection handling strategies
                
                **ACTION CHECKLIST:**
                - Pre-meeting preparation items
                - Materials to bring or reference
                - Follow-up actions to plan"""),
            agent=agent
        )