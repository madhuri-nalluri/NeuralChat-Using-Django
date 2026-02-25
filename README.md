# 🧠 NeuralChat — ChatGPT Clone with Django + Claude AI

A sleek, production-ready ChatGPT-like application built with Django and powered by the Anthropic Claude API.

## ✨ Features

- 💬 Real-time chat interface with Claude AI
- 🗂️ Conversation history (create, load, delete)
- 👤 User authentication (register, login, logout)
- 🎨 Beautiful dark UI inspired by ChatGPT
- 💾 SQLite database (easy to swap to PostgreSQL)
- ⌨️ Shift+Enter for new lines, Enter to send

## 📁 Project Structure

```
chatgpt_clone/
├── chatgpt_clone/          # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── chat/                   # Main app
│   ├── models.py           # Conversation & Message models
│   ├── views.py            # All views + API endpoints
│   ├── urls.py             # URL routing
│   └── admin.py
├── templates/
│   └── chat/
│       ├── home.html       # Main chat UI
│       ├── login.html      # Login page
│       └── register.html   # Register page
├── manage.py
├── requirements.txt
└── README.md
```

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```
Or edit `chatgpt_clone/settings.py` and set `ANTHROPIC_API_KEY` directly.

### 3. Run migrations
```bash
python manage.py migrate
```

### 4. Create a superuser (optional, for admin)
```bash
python manage.py createsuperuser
```

### 5. Start the server
```bash
python manage.py runserver
```

### 6. Open in browser
Go to `http://127.0.0.1:8000` → Register an account → Start chatting!

## 🔑 Getting an Anthropic API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Create an account and generate an API key
3. Set it as `ANTHROPIC_API_KEY` environment variable

## 🛠️ Customization

- **Change AI model**: Edit `views.py`, change `model='claude-opus-4-6'` to any Claude model
- **Change system prompt**: Edit the `system=` parameter in `views.py`
- **Use PostgreSQL**: Update `DATABASES` in `settings.py`
- **Deploy**: Add `gunicorn` and configure `ALLOWED_HOSTS`, `SECRET_KEY`, `DEBUG=False`

## 📸 Pages

- `/` — Main chat interface
- `/login/` — Login page
- `/register/` — Registration page  
- `/chat/<id>/` — Load specific conversation
- `/admin/` — Django admin panel
