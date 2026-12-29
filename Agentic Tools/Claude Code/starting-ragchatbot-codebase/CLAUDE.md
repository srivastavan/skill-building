# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

A RAG chatbot that answers questions about course transcripts: FastAPI backend, ChromaDB, OpenAI Responses API, and a static HTML/JS frontend with no build step.

## Commands

Requires Python 3.13+, `uv`, and `OPENAI_API_KEY` in a root `.env` file.

Always use `uv` to run the server and manage dependencies (`uv add`, `uv remove`, `uv sync`). Never use `pip` directly.

```bash
uv sync                                                      # install dependencies
./run.sh                                                     # run the app with auto-reload on port 8000
cd backend && uv run uvicorn app:app --reload --port 8000    # same, manually
rm -rf backend/chroma_db                                     # reset the vector DB; rebuilt on next start
```

The UI is at http://localhost:8000 and the API docs at `/docs`. The server must be started from `backend/`: imports are flat (`from config import config`) and `../docs`, `../frontend` and `./chroma_db` are relative to it.

There are no tests and no linter configured. The root `main.py` is an unused stub.

## Architecture

`RAGSystem` (`backend/rag_system.py`) wires together all components and is the entry point for both flows below.

**Query flow.** `POST /api/query` → `RAGSystem.query()` → `AIGenerator.generate_response()`. Retrieval is tool-based: the model is given `search_course_content` and decides whether to call it.
- If it does, `_handle_tool_execution()` runs the search and makes a second call with `tool_choice: "none"`, so there is at most one round of tool calls per question. All output items from the first response, including reasoning, must be passed back with the tool results.
- Sources reach the UI through a side channel: the tool stores `last_sources` on itself, and `RAGSystem.query()` reads and resets them through `ToolManager`. This is shared state, and is only safe because queries currently block the event loop and so run one at a time.

**Ingestion flow.** On startup, every file in `docs/` is parsed, and only courses whose title isn't already in ChromaDB are added. Edits to an existing transcript, or changes to chunking, therefore have no effect until `backend/chroma_db` is deleted. Expected file format:

```
Course Title: ...
Course Link: ...
Course Instructor: ...

Lesson 0: Introduction
Lesson Link: ...
<transcript text>
```

`.pdf` and `.docx` files pass the extension filter but are read as plain text, so only `.txt` works in practice.

**Vector store.** There are two collections, embedded locally with `all-MiniLM-L6-v2`:
- `course_catalog`: one entry per course, with the title as both ID and embedded text. Lessons are stored in metadata as a JSON string (`lessons_json`). It is used to resolve partial course names, and always returns the nearest course, even for a poor match.
- `course_content`: the transcript chunks, filtered by `course_title` and `lesson_number`.

The course title is the unique key across both collections.

**Sessions.** Conversation history is in memory only, limited to the last `MAX_HISTORY` exchanges, and added to the system instructions as text.

## Adding a tool

Subclass `Tool` in `backend/search_tools.py`, returning a definition in the Responses API's flat format (`type`, `name` and `parameters` at the top level, not nested under `function`), and register it in `RAGSystem.__init__`. Set `last_sources` on the tool if it should show sources in the UI: a list of `{"label": ..., "url": ...}` dicts, where `url` may be `None`; the frontend renders each one with a URL as a link that opens in a new tab. `SYSTEM_PROMPT` in `ai_generator.py` describes only the search tool and limits it to one search per query, so update it as well.
