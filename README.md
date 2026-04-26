# DeepGuard — AI Deepfake Video Reporting Tool

A lightweight Flask web app to help citizens in India identify and report AI-generated deepfake videos safely and calmly.

## Features
- 🚨 Emergency call button for financial fraud (1930 helpline)
- 🛡️ Step-by-step response guide
- 🔍 Interactive Suspicion Score Meter with checklist
- 🏛️ Direct link to the Indian Government Cybercrime portal
- 📱 Fully mobile-responsive
- 🔒 No personal data collected or stored

## Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/deepguard.git
cd deepguard

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Visit `http://localhost:5000` in your browser.

## Deploy to Render (Free)

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set **Build Command**: `pip install -r requirements.txt`
5. Set **Start Command**: `gunicorn app:app`
6. Click **Deploy**

## Deploy to Railway (Free tier)

1. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
2. Select this repo — Railway auto-detects the `Procfile`
3. Done! Your app gets a public URL instantly.

## Tech Stack
- Python 3.x
- Flask
- Gunicorn (production server)
- Pure HTML/CSS/JS (no frontend framework required)

## Contributing
Pull requests are welcome! If you'd like to add more platform report links or language support, feel free to open an issue.

## License
MIT License — free to use, share, and build upon.
