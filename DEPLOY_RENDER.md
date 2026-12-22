# Deploy MoveProof FastAPI demo to Render for free

This is a **separate demo**. Do not upload to the coursework MoveProof-Qatar repository. Create a new repository instead.

## 1. Upload to GitHub

1. Create a NEW repository on github.com named `moveproof-fastapi-demo`.
2. Open the extracted `MoveProof-FastAPI-Render-Ready` folder and upload its contents **at the repository root**, not under another folder. Your repo must show `main.py`, `requirements.txt`, `render.yaml`, and the `static/` folder at the top level.
3. Commit the files to the new repository. Do not upload local virtual environments, test caches, photos, or records.

## 2. Deploy to Render

1. Open https://dashboard.render.com and sign in with GitHub.
2. Choose **New → Web Service** and connect only the NEW `moveproof-fastapi-demo` repository.
3. Use these settings (or let Render apply `render.yaml` if you choose Blueprint deployment):
   - Name: `moveproof-fastapi-demo` (Render might require a unique name)
   - Language/runtime: Python 3
   - Branch: main
   - Root Directory: leave empty (if `main.py` is at repo root)
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Instance/Plan: **Free**
   - Health check path (optional): `/api/health`
4. Click **Deploy Web Service**. Do not select a paid instance.

## 3. Verify

Your hostname will be assigned by Render, such as `https://your-chosen-name.onrender.com`. Open:

- `/` — browser demo, click **Send to FastAPI**
- `/api/health` — response `{"ok":true,...}`
- `/docs` — Swagger UI, test `POST /api/validate-inspection`

The frontend and backend are on the same HTTPS origin, so **no CORS configuration is needed** for this standalone demo. No database is used.

## Free plan limitations (checked December 2026)

Render Free spins down after 15 minutes of inactivity and may take about one minute to wake. There are 750 free instance-hours per workspace per month; free instances are for demos, not reliable production. Files changed on the server disappear on restart/redeploy. The API does **not** persist inspection requests, so that last limitation does not affect this demo.

## Privacy

The public API is reachable by anyone with the URL and has no authentication. Only use **fictitious example inspections**. Actual MoveProof records from your PC are not sent automatically. This is separate from the previously submitted coursework GitHub Pages site.

Documentation: https://render.com/docs/deploy-fastapi , https://render.com/docs/free
