# FulSt_E_Y

A project created with FastAPI CLI.

## Quick Start

### Start the development server

```bash
uv run fastapi dev
```

Visit http://localhost:8000

### Deploy to FastAPI Cloud

> FastAPI Cloud is currently in private beta. Join the waitlist at https://fastapicloud.com

```bash
uv run fastapi login
uv run fastapi deploy
```

## Project Structure

- `main.py` - Your FastAPI application
- `pyproject.toml` - Project dependencies

## Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [FastAPI Cloud](https://fastapicloud.com)

##  Configure the Entrypoint

'''pyproject.toml
[tool.fastapi]
entrypoint = "src.myapp.main:app"
'''

## Freely adapted for educational purposes from:
[Build a Full-Stack Task Manager API in Python! 🚀 (Day 55) EverydayPython](https://www.youtube.com/watch?v=AyhzEBjxfLA)