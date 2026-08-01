# SymptomSense 🩺

A web app that takes your symptoms and tells you what might be going on — possible conditions, how urgent it is, and what to actually do about it. Built this as a portfolio project to get hands-on with Flask and local AI models.

> **Disclaimer:** This is not a medical tool. Don't use it instead of seeing a doctor.

---

## What it does

You enter your age, sex, any conditions you already have, and describe your symptoms. The app runs that through a local AI model and gives back:

- An urgency level (low / medium / high / emergency)
- A few possible conditions, ranked by how likely they are
- Concrete steps to take — whether that's rest at home, book a GP appointment, or go to A&E
- Red flag symptoms to watch out for that would make things more serious

Everything runs on your own machine. No data gets sent anywhere, no accounts needed, no ongoing costs.

---

## Tech used

- **Python + Flask** for the backend
- **Ollama** to run the AI locally
- **Llama 3.2** (Meta's open source model) as the brain
- Plain **HTML, CSS and JavaScript** on the frontend — no frameworks

---

## Getting it running

**First time only:**

1. Install Ollama from [ollama.com/download](https://ollama.com/download)
2. Pull the model (downloads ~2 GB, one time only):
   ```
   ollama pull llama3.2
   ```
3. Clone the repo and install dependencies:
   ```
   git clone https://github.com/YOUR_USERNAME/symptomsense.git
   cd symptomsense
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

**Every time after that**, just double-click `start.bat` and go to `http://localhost:5000`.

---

## Project structure

```
symptomsense/
├── templates/
│   └── index.html    # everything UI-related
├── app.py            # Flask routes + Ollama calls
├── requirements.txt
├── start.bat         # one-click launcher for Windows
└── README.md
```

---

## Swapping the model

If you want to try a different model, change this line near the top of `app.py`:

```python
MODEL = "mistral"
```

Then pull it with `ollama pull mistral`. Any model on [ollama.com/library](https://ollama.com/library) should work.
