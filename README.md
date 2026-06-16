# ✨ LifeOS AI - Futuristic Multi-Agent Personal Operating System

> *"Imagine Jarvis + Notion + Cursor + Perplexity combined into one collaborative AI operating system."*

A **production-quality MVP** featuring **real multi-agent orchestration**, specialized AI agents, persistent memory, and a stunning neural UI.

## 🎯 Vision

LifeOS AI is a personal AI operating system where multiple specialized agents work together to help you manage studies, productivity, planning, health, routines, and goals.

Think of it as having an intelligent team (Supervisor, Memory Expert, Planner, Study Coach, Health Advisor, Researcher) available instantly, coordinating to solve complex challenges.

### 🤖 The Agent Team

- **🎯 Supervisor** - Orchestration brain, analyzes intent, coordinates team
- **📅 Planner** - Creates schedules, prioritizes tasks, optimizes routines
- **📚 Study Coach** - Exam planning, focus optimization, assignment prioritization
- **💪 Health Advisor** - Sleep optimization, wellness strategies, recovery planning
- **🔬 Researcher** - Information gathering, contextualization, recommendations
- **🧠 Memory Expert** - Remembers your patterns, goals, previous decisions

## 🚀 Tech Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| **Backend** | FastAPI + Python | Fast, async, production-ready |
| **Agents** | CrewAI | Real orchestration, not fake |
| **AI Model** | OpenAI GPT-4 Turbo | Best reasoning, specialized prompts |
| **Database** | SQLite (PostgreSQL ready) | Simple MVP, scalable structure |
| **Frontend** | Vue 3 + Vite | Fast, modern, reactive |
| **UI Framework** | TailwindCSS | Neural/glassmorphism aesthetic |
| **Animations** | VueUse Motion | Smooth, performant |
| **Deployment** | Render + Vercel | Serverless, auto-scaling |

## 📁 Project Structure

```
lifeos-ai/
├── main.py                    # Complete FastAPI backend (all-in-one MVP)
├── requirements.txt           # Python dependencies
├── .env.example              # Environment configuration template
├── App.vue                   # Complete frontend application
│
├── frontend/
│   ├── package.json          # Node.js dependencies
│   ├── vite.config.js        # Vite bundler config
│   ├── tailwind.config.js    # Tailwind design system
│   ├── postcss.config.js     # CSS processing
│   └── index.html            # Entry point
│
├── QUICKSTART.md             # ⭐ Start here (5-minute setup)
├── DEPLOYMENT.md             # Production deployment guide
└── README.md                 # This file
```

## ⚡ Quick Start (5 Minutes)

### 1️⃣ Backend
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env: Add OPENAI_API_KEY=sk-...
python main.py
# ✓ Backend running at http://localhost:8000
```

### 2️⃣ Frontend
```bash
npm install
npm run dev
# ✓ Frontend running at http://localhost:5173
```

### 3️⃣ Try It
Open http://localhost:5173 and type:
> "I have exams next week, poor sleep, gym inconsistency, and too many assignments."

Watch the orchestration flow as all 6 agents collaborate! 🤖

## 🎬 Live Demo Scenario

**Input**: Exam + Sleep + Fitness + Work crisis

**Orchestration Flow**:
```
[Supervisor] Analyzing your situation...
[Memory] Retrieving previous patterns...
[Planner] Building optimized schedule...
[Study] Prioritizing high-impact subjects...
[Health] Recommending sleep recovery...
[Research] Finding best resources...
```

**Output**: Unified strategic response covering:
- Study schedule (6hrs/day on priority subjects)
- Sleep optimization (consistent 10:30 PM bedtime)
- Fitness plan (30min morning workouts)
- Stress management (meditation between blocks)

## 🏗️ Architecture

### Real Orchestration

```
User Query
    ↓
[Supervisor] Analyzes intent, routes to specialists
    ↓
┌─────┬────────┬────────┬──────────┐
│     │        │        │          │
▼     ▼        ▼        ▼          ▼
[Memory] [Planner] [Study] [Health] [Research]
│     │        │        │          │
└─────┴────────┴────────┴──────────┘
    ↓
[Supervisor] Synthesizes responses
    ↓
Unified Intelligent Response
```

### Key Features

✅ **Real Agents** - Not faked prompts, actual orchestration
✅ **Visible Workflows** - See agents thinking in real-time
✅ **Persistent Memory** - SQLite-backed context storage
✅ **Specialized Prompts** - Each agent has unique expertise
✅ **Live UI Updates** - WebSocket-ready architecture
✅ **Production Code** - Error handling, logging, validation
✅ **Deployable** - Ready for Render + Vercel

## 📡 API Endpoints

```bash
# Chat with orchestration
POST /chat
{ "message": "...", "user_id": 1 }

# Memory management
GET /memory/history?user_id=1&limit=20
POST /memory/save?user_id=1&memory_type=goal&content=...

# Status monitoring
GET /agents/status
GET /workflow/state
GET /health
```

## 🎨 UI Features

- **Three-Panel Layout**: Chat | Memory | Context
- **Glassmorphism Design**: Cyan/neon on deep space black
- **Live Agent Feed**: Real-time orchestration visualization
- **Memory Timeline**: Persistent insights and learnings
- **Task Tracking**: Priority-based task management
- **Agent Status**: Real-time agent activity indicators
- **Smooth Animations**: Pulsing, floating, transitioning elements

## 🚀 Deployment

### Render (Backend)
1. Push to GitHub
2. Create Web Service on Render
3. Set `OPENAI_API_KEY` environment variable
4. Deploy (see `DEPLOYMENT.md`)

### Vercel (Frontend)
1. Configure API URL for production
2. Push to GitHub
3. Import project in Vercel
4. Deploy (see `DEPLOYMENT.md`)

See `DEPLOYMENT.md` for detailed instructions.

## 📊 MVP Success Criteria

- ✅ Real multi-agent orchestration visible in UI
- ✅ Memory system stores and retrieves context
- ✅ All 6 agents functional with specialized prompts
- ✅ Futuristic UI with glassmorphism + animations
- ✅ Clean, modular, production-ready code
- ✅ Deployable to production (Render + Vercel)
- ✅ Handles complex multi-domain queries

## 💡 Design Philosophy

**Perceived Intelligence**: The user should feel like an intelligent team is actively helping them.

**Real > Fake**: Actual orchestration, real agent collaboration, visible reasoning.

**Modular**: Each agent is independent, can be developed and tested separately.

**Scalable**: Architecture supports PostgreSQL, async agents, tool calling expansion.

## 🔧 Next Steps

1. **Customize Agent Prompts** - Add domain-specific expertise
2. **Extend Memory System** - Track habits, goals, patterns
3. **Add Tool Calling** - Web search, calendar integration, etc.
4. **Implement Authentication** - User accounts with JWT
5. **WebSocket Support** - Real-time agent reasoning streams
6. **Voice Interface** - Browser speech API integration

## 📚 Documentation

- **QUICKSTART.md** - 5-minute setup guide
- **DEPLOYMENT.md** - Production deployment
- **ARCHITECTURE.md** - Deep dive into agent design
- **API.md** - Complete endpoint documentation

## ❓ FAQ

**Q: Is this real orchestration or fake?**
A: Real! Each agent is a CrewAI-powered specialist that reasons about problems.

**Q: Can I deploy this to production?**
A: Yes! See DEPLOYMENT.md for Render + Vercel setup.

**Q: How do I add new agents?**
A: Create agent class in `main.py`, register in orchestration, add to frontend.

**Q: Will this work with my API key?**
A: Yes! Any OpenAI API key with GPT-4 Turbo access works.

## 📞 Support

Questions? Check:
- Code comments in `main.py`
- `QUICKSTART.md` for setup issues
- `DEPLOYMENT.md` for production questions
- API docs at `http://localhost:8000/docs`

## 📝 License

MIT - Build amazing AI systems! 🚀

---

**Built with ❤️ as a production-quality AI operating system MVP**

*"The future isn't about better algorithms. It's about better orchestration."* - LifeOS Philosophy
