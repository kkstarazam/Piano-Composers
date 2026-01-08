# Piano Pieces Itinerary Middleware (Reflex + OpenRouter)

Prerequisites:

- Set `OPENROUTER_API_KEY` environment variable to your OpenRouter API key.
- (Optional) Set `OPENROUTER_MODEL` and `OPENROUTER_URL` environment variables.

Install dependencies:

```bash
pip install -r requirements.txt
```

Run (development):

```bash
python app.py
```

Notes:

- The app stores an audit log in `audit.db` (SQLite). Each request logs the prompt version, selected composer, raw LLM response, and a timestamp.
- The system prompt version is stored in `PROMPT_VERSION` inside `backend.py`.
- The Pydantic schema `ComposerOutput` enforces `composer_name`, `piano_pieces` (title + year), and `historical_context`.

Environment variables and `.env`:

- You can set `OPENROUTER_API_KEY` directly in Windows PowerShell:

```powershell
setx OPENROUTER_API_KEY "your_openrouter_api_key_here"
```

- Or in Command Prompt (CMD):

```cmd
setx OPENROUTER_API_KEY "your_openrouter_api_key_here"
```

- Alternatively, create a `.env` file in the project root (see `.env.example`). The app uses `python-dotenv` to load `.env` automatically.

After setting an environment variable, restart your terminal or sign out/in for system variables to take effect.