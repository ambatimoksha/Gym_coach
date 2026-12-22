# AI Real-time Gym Coach

A real-time AI fitness coaching project with a static marketing landing page (`LandingPage/`) and a computer-vision + voice coaching web app (`Main App/`).

## Project Structure

- **`LandingPage/`** — Static HTML/CSS landing page with hero, gallery, demo section, and CTA linking to the live Streamlit app.
- **`Main App/`** — Python Streamlit app using:
  - **MediaPipe** (`pose_landmarker_full.task`) & **OpenCV** for real-time pose estimation and rep/form tracking (Squats, Push-ups, Biceps Curls, Lunges, Shoulder Press).
  - **streamlit-webrtc** for live browser webcam streaming.
  - **Groq LLM** + **gTTS** for real-time AI voice coaching feedback.
  - **SQLite** (`Main App/data.db`) for user login and workout persistence.

---

## Deploy Landing Page on Vercel

`vercel.json` is preconfigured at the repository root (`"outputDirectory": "LandingPage"`), so no manual build or root-directory settings are needed.

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fambatimoksha%2FGym_coach)

Or deploy manually:
1. Go to [vercel.com/new](https://vercel.com/new) and import `ambatimoksha/Gym_coach`.
2. Leave all build settings as default (handled by `vercel.json`).
3. Click **Deploy**.

> **Note:** Update the `Try it live` link in `LandingPage/index.html` if you deploy `Main App/` to your own Streamlit URL.

---

## Deploy Main App on Streamlit Community Cloud

Because `Main App/` runs a persistent **Streamlit + WebRTC + MediaPipe** Python server (which exceeds serverless limits on Vercel), host it on **Streamlit Community Cloud**:

1. Go to [share.streamlit.io](https://share.streamlit.io) and connect `ambatimoksha/Gym_coach`.
2. Set **Main file path** to `Main App/main.py`.
3. In **App Settings → Secrets**, add:
   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```
4. Deploy (Streamlit Cloud automatically installs `Main App/requirements.txt` and `Main App/packages.txt`).

---

## Local Preview

### Landing Page
```bash
cd LandingPage
python -m http.server 8080
```
Open `http://localhost:8080`.

### Main App
```bash
cd "Main App"
pip install -r requirements.txt
set GROQ_API_KEY=your_groq_api_key
streamlit run main.py
```
