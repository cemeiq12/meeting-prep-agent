# Meeting Prep AI Agent

An intelligent meeting preparation system powered by CrewAI that helps you research participants, analyze industry trends, and develop strategic talking points for successful meetings.

## Features

- **Comprehensive Participant Research**: Automatically gathers detailed information about meeting participants and their companies
- **Industry Analysis**: Analyzes current market trends, challenges, and opportunities relevant to your meeting
- **Strategic Planning**: Develops tactical talking points, questions, and meeting strategies
- **Executive Briefing**: Compiles all information into a professional, actionable briefing document

## AI Agents

The system employs four specialized AI agents:

1. **Research Specialist**: Conducts thorough research on participants and companies
2. **Industry Analyst**: Analyzes market trends and competitive landscape
3. **Meeting Strategy Advisor**: Develops tactical approaches and talking points
4. **Briefing Coordinator**: Synthesizes information into executive briefings

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd meeting-prep-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

4. Edit `.env` and add your API keys:
```
OPENAI_API_KEY=your_openai_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

## API Keys Required

- **OpenAI API Key**: For powering the AI agents
- **Serper API Key**: For web search functionality (get free key at [serper.dev](https://serper.dev))

## Usage

Run the meeting preparation agent:

```bash
python main.py
```

You'll be prompted to enter:
- Participant emails (comma-separated)
- Meeting context/topic
- Your meeting objective

The system will then:
1. Research all participants and their companies
2. Analyze relevant industry trends
3. Develop strategic talking points
4. Generate a comprehensive meeting briefing

## Example Output

The system generates a detailed briefing including:

- **Executive Summary**: Key findings and recommendations
- **Participant Intelligence**: Detailed profiles and company backgrounds
- **Strategic Briefing**: Industry context and market dynamics
- **Meeting Playbook**: Talking points, questions, and strategies
- **Action Checklist**: Pre-meeting preparation items

## Project Structure

```
meeting-prep-agent/
├── main.py              # Main application entry point
├── agents.py            # AI agent definitions
├── tasks.py             # Task definitions for each agent
├── tools/
│   ├── __init__.py
│   └── search_tools.py  # Web search tools
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
└── README.md           # This file
```

## Configuration

The system uses environment variables for configuration:

- `OPENAI_API_KEY`: Your OpenAI API key
- `SERPER_API_KEY`: Your Serper API key for web searches

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please open an issue on GitHub or contact the maintainers.

## Acknowledgments

- Built with [CrewAI](https://github.com/joaomdmoura/crewAI)
- Powered by OpenAI's language models
- Web search via Serper API