import os
import uuid
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI

# Load env vars
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")

client = OpenAI(api_key=api_key)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

SYSTEM_PROMPT = """
You are a helpful, friendly AI assistant.
- Answer clearly and politely.
- If you are unsure, say that you are not sure.
- Keep answers concise and easy to understand.
- When the user has uploaded files, try to use their content if it is relevant.
"""

# { session_id: {title: str, messages: [...], files: [{name, content}] } }
sessions = {}


def create_session():
    sid = str(uuid.uuid4())
    sessions[sid] = {
        "title": "New chat",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT}
        ],
        "files": []
    }
    return sid


@app.route("/")
def index():
    sid = create_session()
    return render_template("index.html", session_id=sid)


@app.route("/api/new_session", methods=["POST"])
def new_session():
    sid = create_session()
    return jsonify({"session_id": sid})


@app.route("/api/sessions", methods=["GET"])
def list_sessions():
    data = [
        {"id": sid, "title": s["title"]}
        for sid, s in sessions.items()
    ]
    return jsonify({"sessions": data})


@app.route("/api/history/<session_id>", methods=["GET"])
def history(session_id):
    session = sessions.get(session_id)
    if not session:
        return jsonify({"error": "Session not found"}), 404

    msgs = [m for m in session["messages"]
            if m["role"] in ("user", "assistant")]
    return jsonify({"messages": msgs})


@app.route("/api/delete_session/<session_id>", methods=["DELETE"])
def delete_session(session_id):
    if session_id in sessions:
        del sessions[session_id]
    # create a fresh chat so UI always has one
    new_id = create_session()
    return jsonify({"session_id": new_id})


@app.route("/api/upload_file", methods=["POST"])
def upload_file():
    session_id = request.form.get("session_id")
    if not session_id or session_id not in sessions:
        session_id = create_session()
    session = sessions[session_id]

    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "No file selected"}), 400

    filename = f.filename

    # Save file (optional – for your project folder)
    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    f.save(path)

    # Try to read text content if it's a text file
    file_text = ""
    try:
        with open(path, "r", encoding="utf-8") as fp:
            file_text = fp.read()
    except Exception:
        # Non-text file – we still note that user uploaded it
        file_text = "(Binary file content not read; only filename is available.)"

    # Store info in session
    session["files"].append({"name": filename, "content": file_text})

    # Add a system message so the model knows about the file
    snippet = file_text[:4000] if file_text else ""
    session["messages"].append({
        "role": "system",
        "content": f"User uploaded a file named '{filename}'. "
                   f"Here is its content (may be partial):\n\n{snippet}"
    })

    return jsonify({
        "session_id": session_id,
        "filename": filename
    })


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    session_id = data.get("session_id")
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    if not session_id or session_id not in sessions:
        session_id = create_session()

    session = sessions[session_id]

    session["messages"].append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",        # ✅ valid cheap model
            messages=session["messages"],
            temperature=0.7,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        print("OpenAI API error:", repr(e))
        return jsonify({"error": "AI API error"}), 500

    session["messages"].append(
        {"role": "assistant", "content": reply}
    )

    if session["title"] == "New chat":
        short = user_message[:30]
        if len(user_message) > 30:
            short += "..."
        session["title"] = short

    return jsonify({"reply": reply, "session_id": session_id})


if __name__ == "__main__":
    app.run(debug=True)
