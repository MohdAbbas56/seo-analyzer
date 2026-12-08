# SEO Analyzer (Flask)

## Deploy on Render
1. Push this project to a GitHub repository.
2. In Render, choose **New + → Web Service**.
3. Connect the repository.
4. Set **Build Command** to `pip install -r requirements.txt`.
5. Set **Start Command** to `gunicorn app:app`.
6. Select a plan available to your account and deploy.

This is a Flask/Python application. GitHub Pages cannot run `app.py`; use Render or another Python-capable host.

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000
