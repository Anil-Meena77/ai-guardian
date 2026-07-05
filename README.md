# AI Guardian - Multi-Agent Kids Screen Time Manager

AI Guardian is a modern, production-ready web application that uses a LangGraph Multi-Agent architecture (powered by Google Gemini) to intelligently manage children's screen time, safety, and digital habits.

## 🌟 Key Features
- **LangGraph AI Architecture**: 6 specialized agents working together (Supervisor, Timer, Content Curator, Safety Guardian, Analytics, and Behavior Coach).
- **Smart Adaptive Timer**: Kids can negotiate for extra screen time in exchange for completing educational chores.
- **Parent Dashboard**: Real-time insights, Chart.js visualizations, and AI Behavior Scores.
- **Gamification**: Earn Learning Stars to unlock rewards and build healthy habits.
- **Beautiful UI**: Premium dark theme built with Tailwind CSS, Glassmorphism, and FontAwesome.

## 🚀 Technologies Used
- **Backend**: Python, Flask, SQLAlchemy, SQLite
- **AI/LLM**: LangChain, LangGraph, Google Gemini 1.5 Pro
- **Frontend**: HTML5, Tailwind CSS, Chart.js, Vanilla JS

## 🛠️ Setup Instructions

1. **Install Dependencies**: `pip install -r requirements.txt`
2. **Environment Variables**: Rename `.env.example` to `.env` and add your Gemini API Key.
3. **Run the App**: Execute `python wsgi.py` to initialize the database and start the server.

*Built for the Gemini API Developer Competition / Kaggle Submission.*
