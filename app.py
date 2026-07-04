import json
import re
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Ollama runs locally on this port by default
OLLAMA_URL = "http://localhost:11434/api/generate"

# Use llama3.2 by default — small, fast, fits on most machines.
# If you pulled a different model, change this to match e.g. "mistral"
MODEL = "llama3.2"

SYSTEM_PROMPT = """You are a knowledgeable medical assistant. Help users understand possible causes of their symptoms and guide them on appropriate next steps. You are NOT a replacement for a licensed physician.

Always:
- List 2 to 4 possible conditions ranked by likelihood
- Give clear actionable advice categorised as immediate, soon, or self_care
- Flag red-flag symptoms that would require emergency care
- Be empathetic and avoid medical jargon
- Always end with a medical disclaimer

You MUST respond with ONLY a valid JSON object. No explanation, no markdown fences, no preamble. Just the raw JSON.

Use exactly this structure:
{
  "urgency_level": "low",
  "summary": "Brief 1-2 sentence overview of the situation",
  "conditions": [
    {
      "name": "Condition name",
      "likelihood": "Likely",
      "icon": "single emoji",
      "explanation": "Why this fits the symptoms described"
    }
  ],
  "advice": [
    {
      "type": "self_care",
      "text": "Clear action the patient should take"
    }
  ],
  "red_flags": ["Symptom that would escalate urgency"],
  "disclaimer": "This is not a medical diagnosis. Please consult a qualified healthcare professional."
}

urgency_level must be one of: low, medium, high, emergency
likelihood must be one of: Likely, Possible, Less likely
advice type must be one of: immediate, soon, self_care"""


def build_user_message(symptoms, age, sex, conditions):
    parts = []
    if age or sex or conditions:
        parts.append("Patient profile:")
        if age:
            parts.append(f"  Age: {age}")
        if sex:
            parts.append(f"  Biological sex: {sex}")
        if conditions:
            parts.append(f"  Known conditions: {conditions}")
        parts.append("")
    parts.append(f"Symptoms reported by the patient:\n{symptoms}")
    parts.append("\nRespond with ONLY the JSON object, nothing else.")
    return "\n".join(parts)


def extract_json(text):
    """Extract JSON from model output even if it adds extra text."""
    text = text.strip()

    # Strip markdown fences if present
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    text = text.strip()

    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Find the first { ... } block
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    raise ValueError("Could not extract valid JSON from model response")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/check-ollama")
def check_ollama():
    """Quick health check so the frontend can warn if Ollama isn't running."""
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=3)
        if r.status_code == 200:
            models = [m["name"] for m in r.json().get("models", [])]
            return jsonify({"running": True, "models": models})
    except requests.exceptions.ConnectionError:
        pass
    return jsonify({"running": False, "models": []})


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    symptoms   = (data.get("symptoms")   or "").strip()
    age        = (data.get("age")        or "").strip()
    sex        = (data.get("sex")        or "").strip()
    conditions = (data.get("conditions") or "").strip()

    if not symptoms:
        return jsonify({"error": "Please describe your symptoms."}), 400

    prompt = f"{SYSTEM_PROMPT}\n\n{build_user_message(symptoms, age, sex, conditions)}"

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2,   # low temp = more consistent structured output
                    "num_predict": 1024,
                },
            },
            timeout=120,  # local models can be slow on first run
        )

        if response.status_code != 200:
            return jsonify({"error": f"Ollama returned status {response.status_code}. Is it running?"}), 500

        raw_text = response.json().get("response", "")
        result = extract_json(raw_text)
        return jsonify({"success": True, "result": result})

    except requests.exceptions.ConnectionError:
        return jsonify({
            "error": "Cannot connect to Ollama. Make sure it is running: open a terminal and run 'ollama serve'"
        }), 503
    except requests.exceptions.Timeout:
        return jsonify({
            "error": "The model took too long to respond. Try again — first responses can be slow while the model loads."
        }), 504
    except ValueError as e:
        return jsonify({"error": f"Could not parse model response: {e}"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("=" * 55)
    print("  SymptomSense — Local AI Health Triage")
    print("  Powered by Ollama (100% free, runs offline)")
    print("=" * 55)
    print(f"  Model: {MODEL}")
    print("  Make sure Ollama is running: ollama serve")
    print("  Then visit: http://localhost:5000")
    print("=" * 55)
    app.run(host="0.0.0.0", port=5000, debug=False)
