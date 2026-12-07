# AI Dockerfile Generators

This repository contains two command-line tools that generate Dockerfile suggestions for a programming language you provide:

- **Hosted LLM** — uses Google's Gemini API.
- **Local LLM** — uses a model served by Ollama on your machine.

Both tools print the generated text to the terminal. Review the result and adapt it to your application before using it.

## Repository layout

```text
.
├── ai-pyhton-hosted-llm-project/
│   ├── generate_dockerfile_gemini.py
│   └── requirements.txt
├── ai-python-local-llm-project/
│   ├── generate_dockerfile.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or later
- For the hosted tool: a Google Gemini API key and internet access
- For the local tool: [Ollama](https://ollama.com/) installed and running

## Hosted Gemini generator

### Configure

Open a terminal in `ai-pyhton-hosted-llm-project`.

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, use:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project's dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in `ai-pyhton-hosted-llm-project`:

```dotenv
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Set `GEMINI_MODEL` to a model available to your API key. Create an API key in [Google AI Studio](https://aistudio.google.com/app/apikey). Keep the key secret: `.env` files are ignored by Git. Both `GOOGLE_API_KEY` and `GEMINI_MODEL` must be set for the hosted generator.

### Run

```bash
python generate_dockerfile_gemini.py
```

Enter a language such as `Python`, `Node.js`, or `Go` when prompted. The script sends the prompt to Gemini and prints the response.

## Local Ollama generator

### Configure

Install and start Ollama, then open a terminal in `ai-python-local-llm-project`.

Create and activate a virtual environment using the commands above, then install dependencies:

```bash
python -m pip install -r requirements.txt
```

The script is configured to use the Ollama model `gemma4:e2b`. Make sure that model is available to Ollama; if needed, download it with:

```bash
ollama pull gemma4:e2b
```

If you use a different model, update `MODEL_NAME` in `generate_dockerfile.py` to its Ollama model name.

### Run

```bash
python generate_dockerfile.py
```

Enter a programming language when prompted. The script sends the request to Ollama and prints the model response.

## Troubleshooting

- **Missing Gemini API key**: Check that the hosted project's `.env` file exists and contains `GOOGLE_API_KEY=...`.
- **Missing Python modules**: Activate the correct virtual environment and install that project's `requirements.txt`.
- **Ollama connection error**: Start Ollama and confirm it is available locally before running the local generator.
- **Ollama model not found**: Pull the configured model or change `MODEL_NAME` to a model available on your machine.
- **Unexpected or incomplete output**: Review the generated Dockerfile; model responses may need adjustment for your application's runtime, ports, files, and dependencies.

## Security and usage notes

- Never commit API keys, `.env` files, or other credentials.
- Model output is a suggestion, not a validated or production-ready Dockerfile. Review commands, base images, dependency installation, exposed ports, and runtime settings before building or deploying an image.
- Hosted API use may be subject to Google's access limits, pricing, and terms. Local generation depends on your machine's resources and the chosen Ollama model.
