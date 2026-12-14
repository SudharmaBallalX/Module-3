# Sudharma's Agent

A lightweight multi-tool AI agent with a browser-based chat interface and a terminal mode. It uses Google's Gemini API to respond to prompts and can call tools for calculations, current weather, and notes.

## Features

- Stream chat responses and tool activity in the browser.
- Calculate arithmetic expressions.
- Look up current temperature and relative humidity by city using Open-Meteo.
- Save and retrieve notes during the running process.
- Start a fresh browser conversation.

## Requirements

- Python 3.10 or later
- A Google Gemini API key
- Internet access for the Gemini and weather APIs

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root and add your Gemini API key:

   ```dotenv
   GEMINI_API_KEY=your_api_key_here
   ```

   `GEMINI_MODEL` is optional; it defaults to `gemini-2.5-flash`.

## Run the web app

From the project root, start the FastAPI server:

```powershell
python server.py
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser. The server runs with reload enabled on port 8000.

## Run in the terminal

```powershell
python main.py
```

Enter a prompt and type `exit` to stop the agent.

## Tools and notes

- **Calculator:** evaluates arithmetic expressions.
- **Weather:** finds a city with Open-Meteo geocoding and retrieves current temperature and relative humidity.
- **Save and retrieve notes:** notes are stored in memory only. They are shared by the running Python process and are lost when it stops.

Browser conversation history and notes are also kept in server memory, not persisted to disk.

## Project layout

```text
.
├── agent.py           # Gemini tool-calling and conversation sessions
├── main.py            # Terminal interface
├── server.py          # FastAPI web server and chat endpoints
├── requirements.txt   # Python dependencies
├── static/
│   └── index.html     # Browser chat interface
└── tools/
    ├── calculator.py
    ├── notes.py
    └── weather.py
```
