# 🩺 SymptomSense — Local AI Health Triage

An AI-powered symptom checker built with **Python + Flask** and **Ollama** (local LLM runner). Runs entirely on your machine — no API keys, no accounts, no internet required after setup, no cost ever.

> ⚠️ **Medical Disclaimer:** This tool is for informational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment.

---

## Why it's free forever

| Component | Cost |
|---|---|
| Python + Flask | Free |
| Ollama | Free and open source |
| Llama 3.2 (Meta) | Free open-weights model |
| No API keys or accounts needed | — |

---

## Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10+, Flask |
| AI | Ollama running Llama 3.2 locally |
| Frontend | HTML + CSS + Vanilla JS |

---

## Setup

### 1. Install Ollama

Go to [ollama.com/download](https://ollama.com/download) and install for your OS (Mac, Windows, Linux all supported).

### 2. Pull the model

```bash
ollama pull llama3.2
```

This downloads the model (~2 GB). Only needed once.

### 3. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/symptomsense.git
cd symptomsense
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Run

In one terminal:
```bash
ollama serve
```

In another terminal (inside the project folder with venv active):
```bash
python app.py
```

Open [http://localhost:5000](http://localhost:5000).

---

## Project Structure

```
symptomsense/
├── templates/
│   └── index.html    # Full UI — HTML, CSS, JS
├── app.py            # Flask server + Ollama integration
├── requirements.txt  # flask, requests
├── .gitignore
└── README.md
```

---

## Using a different model

Edit the `MODEL` variable at the top of `app.py`:

```python
MODEL = "mistral"      # or "llama3.2", "gemma2", etc.
```

Then pull it: `ollama pull mistral`

---


