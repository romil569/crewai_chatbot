# CrewAI Multi-Agent Chatbot

A simple, free implementation of a multi-agent chatbot using CrewAI framework without external LLM dependencies. This project demonstrates how to create autonomous AI agents that can research topics and generate articles collaboratively.

## Features

- **Multi-Agent System**: Two specialized agents (Researcher and Writer) working together
- **No API Costs**: Completely free implementation without external LLM services
- **Rule-Based Responses**: Intelligent responses based on predefined templates
- **CrewAI Integration**: Built using the CrewAI framework for agent orchestration
- **Easy Configuration**: Simple setup with environment variables

## Project Structure

```
CrewAgent/
├── agents.py      # Custom agent definitions (Researcher and Writer)
├── crew.py        # Main crew execution logic
├── tasks.py       # Task definitions using CrewAI
└── tools.py       # Tool configurations (SerperDevTool for web search)
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/crewai-chatbot.git
cd crewai-chatbot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the root directory with:
```
SERPER_API_KEY=your_serper_api_key_here
```

## Usage

Run the main crew execution:

```bash
python CrewAgent/crew.py
```

The system will:
1. Execute research on the specified topic (default: "AI")
2. Generate a comprehensive article based on the research
3. Display results in the console

## How It Works

### Agents

- **News Researcher**: Analyzes trends, identifies market opportunities, and assesses risks
- **News Writer**: Creates engaging articles from research findings

### Tasks

- **Research Task**: Comprehensive analysis of current trends and market dynamics
- **Writing Task**: Generate readable articles with positive, engaging content

## Customization

### Changing Topics

Modify the `topic` variable in `crew.py`:

```python
topic = "Your Desired Topic"  # e.g., "Machine Learning", "Blockchain", etc.
```

### Adding New Agents

Create new agent instances in `agents.py` following the `SimpleAgent` pattern.

### Modifying Responses

Update the `_research_response()` and `_write_response()` methods in the `SimpleAgent` class to customize output formats.

## Dependencies

Key dependencies include:
- `crewai`: Multi-agent framework
- `crewai-tools`: Additional tools for agents
- `python-dotenv`: Environment variable management
- `requests`: HTTP client for API calls

## Output

The system generates:
- Research reports with trend analysis
- Markdown-formatted articles
- Console output with execution progress
- Optional file output (`new-blog-post.md`)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Disclaimer

This implementation uses rule-based responses and does not require expensive LLM APIs. Results are generated from predefined templates and may not reflect real-time data or complex AI reasoning.