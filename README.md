# Simple Sentiment App

A tiny Gradio app that uses a Hugging Face Transformers pipeline for sentiment analysis.

## How to run locally (optional)
1. Install Python 3.10+.
2. Open a terminal in this folder and create a virtual environment:
   - **Windows (PowerShell):**
     ```powershell
     py -m venv .venv
     .venv\Scripts\Activate.ps1
     pip install -r requirements.txt
     python app.py
     ```
   - **Mac/Linux (bash):**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     python app.py
     ```

3. Your app will start locally and print a local URL to open in your browser.

## Files
- `app.py` - the Gradio app
- `requirements.txt` - Python packages
- `.gitignore` - things Git should ignore

## Deploy to Hugging Face Spaces (browser-only path)
1. Create a Hugging Face account.
2. New Space → Name it (e.g., `sentiment-demo`) → SDK: **Gradio** → Visibility: **Public** → Create.
3. In the Space, click **Files** → **Add file** → **Upload**. Upload `app.py` and `requirements.txt`.
4. Once the Space shows status **Running**, click **App** to use it.
