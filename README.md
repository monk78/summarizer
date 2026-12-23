# Summarizer

A small command-line tool that summarizes a text file with a large language model running locally through [Ollama](https://ollama.com). It reads `article.txt`, sends it to the `llama3.2` model with a style-specific system prompt, and prints the summary.

No API keys or cloud services are needed: everything runs on your own machine.

## Features

- **Three summary styles**, each driven by its own system prompt:
  - `bullets` (default): exactly 3 short bullet points
  - `tweet`: one tweet under 280 characters
  - `executive`: a 3-sentence executive summary covering the main point, why it matters, and what to do next
- **Low temperature (0.2)** so summaries stay focused and fairly consistent between runs
- **Fully local** inference through the Ollama Python client

## Tech stack

- Python 3.12 or newer
- [`ollama`](https://pypi.org/project/ollama/) Python client (>= 0.6.5)
- [uv](https://docs.astral.sh/uv/) for dependency management (`pyproject.toml` and `uv.lock`)
- Meta's Llama 3.2 model, served by Ollama

## Prerequisites

1. Install [Ollama](https://ollama.com/download) and make sure it is running.
2. Pull the model the script uses:

   ```bash
   ollama pull llama3.2
   ```

3. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended), or use plain `pip`.

## Installation

```bash
git clone https://github.com/monk78/summarizer.git
cd summarizer
uv sync
```

Without uv:

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install "ollama>=0.6.5"
```

## Usage

Put the text you want summarized in `article.txt` (a sample article is included), then run the script from the project folder with an optional style name:

```bash
uv run main.py              # bullets (default)
uv run main.py bullets
uv run main.py tweet
uv run main.py executive
```

If you installed with pip, use `python main.py <style>` instead.

The output starts with a header naming the style, followed by the model's summary:

```
--- tweet summary ---
<summary text from the model>
```

## How it works

`main.py` does four things:

1. Picks the style from the first command-line argument, defaulting to `bullets`.
2. Reads the whole of `article.txt`.
3. Calls `ollama.chat` with the `llama3.2` model, the style's system prompt, the article as the user message, and `temperature: 0.2`.
4. Prints the model's reply.

To add a new style, add an entry to the `STYLES` dictionary in `main.py`: the key is the style name you pass on the command line, and the value is its system prompt.

## Project structure

```
summarizer/
├── main.py           # The summarizer script and its style prompts
├── article.txt       # Sample input text to summarize
├── pyproject.toml    # Project metadata and dependencies
├── uv.lock           # Locked dependency versions for uv
├── .python-version   # Python version used by uv (3.12)
└── README.md
```

## Configuration

There are no environment variables or config files. Settings live directly in `main.py`:

| Setting | Where | Default |
|---|---|---|
| Model | `model=` in the `chat()` call | `llama3.2` |
| Temperature | `options={"temperature": ...}` | `0.2` |
| Input file | `open("article.txt")` | `article.txt` in the current folder |
| Styles | `STYLES` dictionary | `bullets`, `tweet`, `executive` |

The Ollama client connects to a local Ollama server at its default address.

## Limitations

- The input file is fixed to `article.txt`, read relative to the folder you run the script from.
- An unknown style name stops the script with a `KeyError` instead of a friendly message.
- The whole file is sent in one request, so very long texts may not fit in the model's context window.
- Ollama must be running and `llama3.2` must already be pulled, or the call fails.
