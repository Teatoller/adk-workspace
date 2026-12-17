# ADK Workspace

A Google Agent Development Kit (ADK) workspace organized into labs. Each lab
contains an isolated math-tutor example that demonstrates a different way to
build or run an ADK agent.

## Labs

| Lab | Path | Purpose |
| --- | --- | --- |
| Lab 0 | `lab0/my_first_agent/` | Python-based root agent definition |
| Lab 1 | `lab1/` | Programmatic runner using an in-memory session |
| Lab 2 | `lab2/my_config_agent/` | Declarative YAML agent configuration |

## Project Structure

```text
.
├── README.md
├── .gitignore
├── lab0/
│   └── my_first_agent/
│       ├── __init__.py
│       └── agent.py
├── lab1/
│   ├── .env                    # Local credentials; ignored by Git
│   └── programmatic_tutor.py
└── lab2/
    ├── .env                    # Optional Lab 2 credentials
    └── my_config_agent/
        └── root_agent.yaml
```

## Prerequisites

- Python 3.10 or newer
- A Google Gemini API key
- Google ADK
- Python dotenv

## Installation

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install google-adk python-dotenv
```

## Configuration

Create `lab1/.env` for the programmatic example:

```dotenv
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_google_api_key
```

Environment files and local runtime artifacts are ignored by Git. Never
commit API keys or other secrets.

To run the Lab 0 or Lab 2 agents through ADK, configure authentication in the
environment or in an `.env` file accessible to that agent process.

## Lab 0: Python Agent

`lab0/my_first_agent/agent.py` defines a root ADK agent named
`math_tutor_agent`. It uses `gemini-3.5-flash` and teaches math concepts with
clear explanations, step-by-step solutions, and practice problems.

Run it interactively:

```bash
adk run lab0/my_first_agent
```

Send a single prompt:

```bash
adk run lab0/my_first_agent "How do I solve 2x + 5 = 13?"
```

The package entry point is in `lab0/my_first_agent/__init__.py`.

## Lab 1: Programmatic Agent

`lab1/programmatic_tutor.py` creates an `Agent`, an
`InMemorySessionService`, and a `Runner`. It loads `lab1/.env`, creates a
session, sends a fixed algebra question, and prints the final response.

Run it from the repository root:

```bash
python lab1/programmatic_tutor.py
```

The session exists only for the lifetime of the process.

## Lab 2: YAML Agent

`lab2/my_config_agent/root_agent.yaml` declares an agent named
`math_tutor_agent` using ADK's declarative configuration format. It uses
`gemini-3.5-flash` and instructs the tutor to diagnose difficulties, guide one
step at a time, ask exactly one follow-up question, and respond concisely.

Run it through the ADK web interface:

```bash
adk web lab2
```

Or run it as an agent directory:

```bash
adk web lab2/my_config_agent
```

## ADK Web Interface

Start the local UI from the repository root:

```bash
adk web
```

Open the URL printed by ADK, typically <http://127.0.0.1:8000>.

The ADK web server is intended for local development and is unauthenticated.
Do not expose it to an untrusted network.

## Development Notes

- Update the model consistently in `lab0/my_first_agent/agent.py`,
  `lab1/programmatic_tutor.py`, and
  `lab2/my_config_agent/root_agent.yaml` when changing models.
- Keep secrets in ignored `.env` files rather than source code.
- Virtual environments, caches, ADK runtime state, and session databases are
  local artifacts and should not be committed.

## Troubleshooting

### Authentication errors

Verify that valid credentials are available and restart the ADK process after
changing environment variables.

### Module or command not found

Activate the virtual environment and verify the installation:

```bash
source .venv/bin/activate
python -c "import google.adk; print('Google ADK is installed')"
adk --version
```

# Environment Setup
python3 -m venv adk-env               # Create virtual environment
source adk-env/bin/activate           # Activate (macOS/Linux)
adk-env\Scripts\activate              # Activate (Windows)
pip install google-adk                # Install ADK

# Create Agents
adk create my_agent                   # Create Python-based agent
adk create --type=config my_agent     # Create YAML-based agent

# Run Agents
adk web                               # Web interface (from agent dir)
adk web my_agent                      # Web interface (from parent dir)
adk run                               # Terminal execution
adk api_server                        # REST API server
