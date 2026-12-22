# AI Real-time Gym Coach

A real-time AI fitness coaching web app powered by **Streamlit**, **MediaPipe**, **OpenCV**, **Groq LLM**, and **gTTS**.

## Deploy on Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. Click **Create app** → **Deploy a public app from GitHub**.
3. Configure:
   - **Repository:** `ambatimoksha/Gym_coach`
   - **Branch:** `main`
   - **Main file path:** `Main App/main.py`
   - **Python version** (*Advanced settings*): **`3.11`**
4. Under *Advanced settings → Secrets*, add:
   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```
5. Click **Deploy**.

## Run Locally

```bash
cd "Main App"
pip install -r requirements.txt
set GROQ_API_KEY=your_groq_api_key_here
streamlit run main.py
```
