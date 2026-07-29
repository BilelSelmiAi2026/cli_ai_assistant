# CLI AI Assistant

A production-grade, asynchronous AI assistant originally built as a CLI, now extended with a React web UI.

## Web UI Setup

### 1. Create and activate a virtual environment

```bash
cd /Users/bilelselmi/Desktop/AI-Engineering/Project/cli_ai_assistant
python3 -m venv .venv
. .venv/bin/activate
```

### 2. Configure credentials

Copy the example env file and add your OpenAI key:

```bash
cp .env.example .env
```

Then edit `.env` and add:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 3. Install Python dependencies inside the virtual environment

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -e .
```

### 4. Install frontend dependencies

```bash
cd frontend
npm install
```

### 3. Run the development servers

In one terminal:

```bash
cd frontend
npm run dev
```

In another terminal:

```bash
cd /Users/bilelselmi/Desktop/AI-Engineering/Project/cli_ai_assistant
python3 -m uvicorn cli_assistant.web:app --reload --host 127.0.0.1 --port 8000
```

Then open the Vite frontend URL (typically `http://127.0.0.1:5173`).

## Production build

```bash
cd frontend
npm run build
cd /Users/bilelselmi/Desktop/AI-Engineering/Project/cli_ai_assistant
python3 -m uvicorn cli_assistant.web:app --host 127.0.0.1 --port 8000
```

The backend serves static frontend files from `frontend/dist` when available.

## Existing CLI

The CLI remains available via:

```bash
cli-assistant
```

or

```bash
python3 -m cli_assistant
```

## Notes

- The React frontend sends requests to `/api/chat` and `/api/reset`.
- The backend uses `LiteLLMProvider` by default and reads model settings from `src/cli_assistant/config.py`.
