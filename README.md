# MoveProof Qatar — FastAPI demo (local or Render)

This is a **standalone learning demo**, not a modification to the real MoveProof Qatar website or Android APK. The browser UI sends JSON to a FastAPI backend running either locally or on Render. It checks condition/evidence validation and returns a JSON report. No inspection data is stored by the server.

**For free online hosting, follow `DEPLOY_RENDER.md`.**

## Windows setup

1. Install Python 3.11 or later (check **Add Python to PATH** during installation).
2. Extract this ZIP to any folder on your PC.
3. Double-click **START_WINDOWS.bat**. Internet is required once to install the Python dependencies.
4. Your browser will open **http://127.0.0.1:8000/**. If it opens before Python is ready, refresh the page.
5. Change conditions and checkboxes, then click **Send to FastAPI**.
6. Open **http://127.0.0.1:8000/docs** to try FastAPI's Swagger interactive API documentation.
7. Press **Ctrl+C** in the black command window to stop the local server.

## What is being tested?

- `GET /api/health`: confirm the Python backend is running.
- `GET /api/sample`: get dummy inspection data.
- `POST /api/validate-inspection`: validate each item and return issues.
- `GET /docs`: FastAPI-generated interactive API documentation.

The sample contains a damaged bathroom sink without a photo/video or acknowledgment. The API should report **Needs attention**. Tick **I acknowledge missing photo/video**, send again, and the response should change to **Ready to finish**.

## Run tests

In the project directory (Windows, in Command Prompt):

```bat
.venv\Scripts\python.exe -m pytest -q
```

## Manual commands (if the batch file is unavailable)

```bat
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## Privacy and hosting

- When launched with `START_WINDOWS.bat`, the server listens only on `127.0.0.1` (your PC). On Render, the demo is public.
- Local demo requests stay on your computer. On Render, browser requests travel over HTTPS to the Render server; no database or permanent upload is used.
- Your existing MoveProof records, photos, and browser storage are not read or modified.
- The submitted GitHub Pages website stays untouched.
- **localhost on your PC is not reachable by your professor or your phone.** Access from another device would require configuring network listening, firewall settings, and suitable security measures.
