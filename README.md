ChatGPT Clone – Full Stack AI Chatbot (Flask + OpenAI + Modern UI)

A fully functional ChatGPT-style AI chatbot built using Python (Flask) on the backend and a clean, modern ChatGPT-like frontend UI.
Supports:

✔ Multiple chats
✔ Delete chat
✔ File upload
✔ Enter-to-send
✔ Typing indicators
✔ Chat history
✔ Beautiful ChatGPT-style UI
✔ Secure .env-based API Key handling

Example layout:

/screenshots
 ├── home.png
 ├── chat.png
 └── file_upload.png

✨ Features
Feature	Description
💬 Chat with AI	Uses OpenAI GPT model to generate responses
📝 Multiple Chats	Sidebar showing all conversations
🗑 Delete Chat	Remove any chat and start clean
📎 File Upload	Upload documents — sent to AI context
⌨ Enter-to-Send	Smooth chat experience
🟢 Typing Indicator	Shows AI is generating a response
🎨 ChatGPT-Style UI	Clean, modern, responsive interface
🔐 Secure	API key safely stored in .env
🛠 Tech Stack
Frontend

HTML5
CSS3 (ChatGPT-like styling)
JavaScript (vanilla)

Backend
Python Flask
OpenAI API
python-dotenv for env variables

Other
GitFilterRepo (to clean secrets from history)
GitHub Push Protection (enabled)
JSON API communication

📂 Project Structure
chatgpt_clone/
│
├── app.py                  # Flask backend / API routes
├── requirements.txt        # Python dependencies
├── .env                    # API Key (ignored in git)
├── .gitignore              # Prevents secrets from being pushed
│
├── templates/
│   └── index.html          # UI layout
│
├── static/
│   └── style.css           # ChatGPT-style CSS
│
└── uploads/                # Uploaded user files

🚀 Run Locally
1️⃣ Clone the repository
git clone https://github.com/Ankitbisht17/chatgpt-clone.git
cd chatgpt-clone

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Create a .env file
Inside your project folder:
OPENAI_API_KEY=your_openai_api_key_here

4️⃣ Start the Flask server
python app.py


Server runs on:
http://127.0.0.1:5000

⚙️ Environment Variables
Variable	Description
OPENAI_API_KEY	Your OpenAI GPT model API key
📎 File Upload Support

You can upload documents (text, PDFs, etc.) and the backend will:

Store them in /uploads

Read their contents (if text-based)

Add them to the AI context for better answers

🔐 Security

This project is configured to avoid leaking API keys:

✔ .env file is ignored
✔ Commit history cleaned with git-filter-repo
✔ GitHub push protection enabled
✔ No secrets stored in code

🚀 Future Enhancements (Optional)

Add authentication (Sign in with Google)

Add model selector (GPT-4o, GPT-4o-mini, etc.)

Add dark/light theme toggle

Add streaming responses (real-time typing)

Deploy to Render or Railway

❤️ Contributing

Pull requests are welcome!
Feel free to open issues for improvements or bugs.

📄 License

This project is licensed under the MIT License — free to use and modify.
