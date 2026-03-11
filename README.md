# 🦛 hippo

Welcome to **hippo**! This project is a Python-based LangChain application, using `uv` for package management, designed to interact with both OpenAI and Ollama models.

## 🌟 Features

- **Multi-Model Support**: Use either OpenAI's GPT models or local models running on Ollama.
- **Modern Python Environment**: Leveraging Python 3.13 and the high-performance `uv` package manager.
- **Easy Configuration**: Simple setup with environment variable management.

## 🚀 Getting Started

### Prerequisites

- [Python 3.13+](https://www.python.org/downloads/)
- [uv](https://github.com/astral-sh/uv) (Recommended)
- [Ollama](https://ollama.com/) (Optional, for local model interaction)
- OpenAI API Key (Optional, for GPT interaction)

### Setup

1.  **Clone or Open the Repository**
2.  **Initialize Environment**:
    ```bash
    uv sync
    ```
3.  **Configure API Keys**:
    - Copy `.env.example` to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Edit `.env` with your OpenAI API key or other settings.

## 🛠️ Usage

Simply run the main script:
```bash
uv run python main.py
```

## 🏗️ Project Structure

- `main.py`: The entry point of the application.
- `pyproject.toml`: Project metadata and dependencies.
- `.python-version`: Specifies the Python version (3.13).
- `.env.example`: Template for environment variables.

## 📝 License

This project is licensed under the MIT License.
