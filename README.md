# IntelliFind

**Lost something on campus? Snap it, post it, find it. IntelliFind turns the lost-and-found box into a searchable photo feed.**

![IntelliFind](intillifind.png)

[![CI](https://github.com/myselfshravan/IntelliFind/actions/workflows/ci.yml/badge.svg)](https://github.com/myselfshravan/IntelliFind/actions/workflows/ci.yml)

## What it does

- **Found something?** Upload a photo. It goes straight to a cloud backend, no forms, no notice board.
- **Lost something?** Narrow it down by category (electronics, clothing, accessories, or anything else) and browse every reported item as a live image gallery.
- **One app, two sides.** Finders and losers meet in the same feed, so items get home in minutes instead of rotting in a drawer.

## Why it's cool

Campus lost-and-found is a cardboard box behind a desk. IntelliFind replaces it with a photo-first web app that anyone can open on a phone, backed by a serverless AWS API. Built by **Team Wysteria** as a hackathon project.

## How it works

```mermaid
flowchart LR
    F[Finder] -->|upload photo| UI[Streamlit app<br/>Home.py]
    L[Owner] -->|pick category, browse| UI
    UI -->|POST /api/admin/found<br/>multipart image| API[AWS API Gateway<br/>+ serverless backend]
    UI -->|GET /api/client/getimages| API
    API --> S[(Image storage)]
    S -->|image URLs| UI
```

The Streamlit front end (`Home.py`) handles every screen from the sidebar: Home, Lost, Found, About Us and the gallery (Get). Images go up as multipart form-data and come back as a list of URLs, rendered inline.

`sis.py` is a companion Streamlit page from the same hackathon: it looks up a student's profile from a college student-information API by USN and date of birth.

## Quickstart

```bash
git clone https://github.com/myselfshravan/IntelliFind.git
cd IntelliFind
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run Home.py
```

Open http://localhost:8501 and pick a screen from the sidebar.

### Run the tests

```bash
pip install -r requirements-dev.txt
ruff check .
pytest -q
```

The tests drive every screen headlessly with Streamlit's `AppTest`, so they never touch the network.

## Tech stack

- **Python 3.10+** and **Streamlit** for the UI
- **requests** for the backend calls
- **AWS API Gateway** with a serverless backend for image upload and retrieval
- **pytest** + Streamlit `AppTest`, **ruff**, GitHub Actions CI
