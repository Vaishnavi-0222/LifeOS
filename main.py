"""
LifeOS AI - Multi-Agent Personal Operating System
Fixed Production-Ready MVP Version
"""

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    DateTime,
    Text,
    Boolean,
)
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from datetime import datetime
from typing import Optional, List
import json
import requests
import uvicorn
import traceback

# =========================================================
# CONFIGURATION
# =========================================================

class Settings(BaseSettings):
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen3:8b"

    database_url: str = "sqlite:///./lifeos.db"
    environment: str = "development"
    debug: bool = True

    # FIXED CORS
    cors_origins: str = (
    "http://localhost:5173,"
    "http://127.0.0.1:5173,"
    "http://172.16.21.68:5173,"
    "http://172.16.21.110:5173,"
    "http://172.16.21.145:5173,"
    "http://localhost:3000"
)

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

# Validate Ollama setup
print(f"🤖 Ollama Configuration:")
print(f"   Base URL: {settings.ollama_base_url}")
print(f"   Model: {settings.ollama_model}")
print(f"   Make sure Ollama is running: ollama serve")

# =========================================================
# DATABASE
# =========================================================

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False}
    if "sqlite" in settings.database_url
    else {},
    echo=settings.debug,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# =========================================================
# DATABASE MODELS
# =========================================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)

    title = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    conversation_id = Column(Integer, index=True)

    role = Column(String)
    content = Column(Text)

    agent_name = Column(String, nullable=True)
    reasoning = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)


class Memory(Base):
    __tablename__ = "memories"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, index=True)

    memory_type = Column(String)
    content = Column(Text)

    context = Column(Text, nullable=True)

    importance = Column(Integer, default=5)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, index=True)

    title = Column(String)
    description = Column(Text, nullable=True)

    status = Column(String, default="pending")
    priority = Column(String, default="medium")

    due_date = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)


class Goal(Base):
    __tablename__ = "goals"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, index=True)

    title = Column(String)
    category = Column(String)

    progress = Column(Integer, default=0)

    active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, unique=True, index=True)

    is_student = Column(Boolean, default=False)
    program = Column(String, nullable=True)
    study_preference = Column(String, nullable=True)
    focus_session_duration = Column(String, nullable=True)
    goals = Column(Text, nullable=True)
    custom_info = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


# Create Tables
Base.metadata.create_all(bind=engine)


# =========================================================
# DATABASE DEPENDENCY
# =========================================================

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# =========================================================
# Pydantic Schemas
# =========================================================

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[int] = None
    user_id: int = 1


class OrchestrationStep(BaseModel):
    agent: str
    status: str
    reasoning: str
    timestamp: str


class ChatResponse(BaseModel):
    id: int
    message: str
    agent: str
    orchestration: List[OrchestrationStep]
    workflow_state: dict
    timestamp: str


class MemoryResponse(BaseModel):
    id: int
    memory_type: str
    content: str
    importance: int
    created_at: str


class UserProfileRequest(BaseModel):
    is_student: bool = False
    program: Optional[str] = None
    study_preference: Optional[str] = None
    focus_session_duration: Optional[str] = None
    goals: Optional[List[str]] = None
    custom_info: Optional[str] = None


class UserProfileResponse(BaseModel):
    id: int
    user_id: int
    is_student: bool
    program: Optional[str]
    study_preference: Optional[str]
    focus_session_duration: Optional[str]
    goals: Optional[List[str]]
    custom_info: Optional[str]
    created_at: str


# =========================================================
# ORCHESTRATION ENGINE
# =========================================================

class OrchestrationEngine:

    def __init__(self):
        self.workflow_state = {
            "current_step": "idle",
            "agents_active": [],
            "progress": 0,
            "steps": [],
        }

        self.agent_reasoning = []

    def start(self):
        self.workflow_state = {
            "current_step": "analyzing",
            "agents_active": [],
            "progress": 0,
            "steps": [],
        }

        self.agent_reasoning = []

    def activate(self, agent_name: str):
        if agent_name not in self.workflow_state["agents_active"]:
            self.workflow_state["agents_active"].append(agent_name)

        self.workflow_state["progress"] = min(
            100,
            len(self.workflow_state["agents_active"]) * 20,
        )

    def add_step(self, agent: str, status: str, reasoning: str):
        step = {
            "agent": agent,
            "status": status,
            "reasoning": reasoning,
            "timestamp": datetime.utcnow().isoformat(),
        }

        self.workflow_state["steps"].append(step)
        self.agent_reasoning.append(step)


orchestration = OrchestrationEngine()


# =========================================================
# LLM HELPER
# =========================================================

def ask_llm(system_prompt: str, user_prompt: str) -> str:

    try:
        response = requests.post(
            f"{settings.ollama_base_url}/api/generate",
            json={
                "model": settings.ollama_model,
                "prompt": f"{system_prompt}\n\n{user_prompt}",
                "stream": False,
                "temperature": 0.7
            },
            timeout=180
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get("response"):
                return result["response"].strip()
            else:
                return "No response generated from Ollama"
        else:
            return f"Ollama error: {response.status_code} - {response.text}"

    except requests.exceptions.Timeout:
        return "ERROR: Ollama took too long to respond. Try again or restart Ollama with: ollama serve"
    except requests.exceptions.ConnectionError:
        return "ERROR: Cannot connect to Ollama. Make sure Ollama is running: ollama serve"
    except Exception as e:
        print("\n\n===== OLLAMA ERROR =====")
        print(type(e))
        print(str(e))
        print("========================\n\n")

        return f"DEBUG ERROR: {str(e)}"


# =========================================================
# AGENTS
# =========================================================

def classify_intents_llm(message: str) -> list:
    """Use LLM to classify message intents for better accuracy"""
    prompt = f"""Classify what this user is asking for. Return only the relevant categories from this list:
- study
- health  
- planning
- research
- general

User Message:
{message}

"""

    result = ask_llm(
        "Classify user intents accurately.",
        prompt
    )
    
    # Parse result
    categories = result.lower().strip().split(',')
    intents = [c.strip() for c in categories if c.strip() in ["study", "health", "planning", "research", "general"]]
    
    return intents if intents else ["general"]


class SupervisorAgent:

    def analyze(self, message: str):

        orchestration.activate("supervisor")

        reasoning = f"Analyzing user request"

        orchestration.add_step(
            "supervisor",
            "analyzing",
            reasoning,
        )

        # Use LLM for better intent detection
        intents = classify_intents_llm(message)
        
        return intents


class StudyAgent:

    def analyze(self, message: str, memory_context: str = ""):

        orchestration.activate("study")

        orchestration.add_step(
            "study",
            "thinking",
            "Creating study strategy"
        )

        prompt = f"""
You are an IIT exam preparation expert.

Student Context:
{memory_context}

Request:
{message}

Return ONLY:

Current Situation:

Top 3 Priority Topics:

Recommended Action:

Exam Risk:

Rules:
- Maximum 120 words
- No markdown
- No headings with ###
- No bold text
- No large study plans
- No long explanations
"""

        return ask_llm(
            "You are an expert study mentor.",
            prompt
        )


class HealthAgent:

    def analyze(self, message: str):

        orchestration.activate("health")

        orchestration.add_step(
            "health",
            "thinking",
            "Generating wellness optimization",
        )

        prompt = f"""
You are a student wellness coach.

User Request:
{message}

Return ONLY:

Health Status:

Most Important Recommendation:

Sleep Advice:

Stress Reduction Tip:

Rules:
- Maximum 80 words
- No markdown
- No bullet lists
- No long explanations
"""

        return ask_llm(
            "You are a wellness expert for students.",
            prompt
        )


class PlannerAgent:

    def analyze(self, message: str):

        orchestration.activate("planner")

        orchestration.add_step(
            "planner",
            "thinking",
            "Building optimized schedule"
        )

        prompt = f"""
You are an elite productivity coach.

User Request:
{message}

Return ONLY:

Priority Level:

Top 3 Actions:

Next Immediate Step:

Biggest Risk:

Rules:
- Maximum 100 words
- No markdown
- No schedules
- No tables
"""

        return ask_llm(
            "You are an expert planner.",
            prompt
        )


class ResearchAgent:

    def analyze(self, message: str):

        orchestration.activate("research")

        orchestration.add_step(
            "research",
            "researching",
            "Researching and gathering insights",
        )

        prompt = f"""
You are a research expert.

User Request:
{message}

Return ONLY:

Key Insight:

Most Useful Resource:

Important Concept:

Recommended Next Action:

Rules:
- Maximum 100 words
- No markdown
- No long explanations
"""

        return ask_llm(
            "You are a learning research expert.",
            prompt
        )


class MemoryAgent:

    def save_memory(self, text: str, user_id: int, db: Session, memory_type: str = "preference", importance: int = 10):
        """Save a memory to the database"""
        memory = Memory(
            user_id=user_id,
            memory_type=memory_type,
            content=text,
            importance=importance
        )
        
        db.add(memory)
        db.commit()
        
        orchestration.add_step(
            "memory",
            "saving",
            f"Stored memory: {text[:50]}..."
        )

    def recall_memories(self, user_id: int, db: Session, limit: int = 20):
        """Recall previous memories for context"""
        orchestration.activate("memory")
        
        orchestration.add_step(
            "memory",
            "recalling",
            f"Retrieving recent memories (limit: {limit})"
        )
        
        return (
            db.query(Memory)
            .filter(Memory.user_id == user_id)
            .order_by(Memory.created_at.desc())
            .limit(limit)
            .all()
        )


supervisor = SupervisorAgent()
study_agent = StudyAgent()
health_agent = HealthAgent()
planner_agent = PlannerAgent()
research_agent = ResearchAgent()
memory_agent = MemoryAgent()


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def get_conversation_history(user_id: int, db: Session, limit: int = 10) -> str:
    """Fetch recent conversation history for context"""
    recent_messages = (
        db.query(Message)
        .filter(Message.conversation_id.isnot(None))
        .order_by(Message.created_at.desc())
        .limit(limit)
        .all()
    )
    
    if not recent_messages:
        return ""
    
    conversation_context = ""
    for msg in reversed(recent_messages):
        role_display = "User" if msg.role == "user" else "LifeOS"
        conversation_context += f"{role_display}: {msg.content}\n"
    
    return conversation_context.strip()


def get_user_profile(user_id: int, db: Session) -> dict:
    """Fetch user profile and format for LLM context"""
    profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
    
    if not profile:
        return {}
    
    profile_info = {}
    if profile.is_student:
        profile_info["student"] = True
    if profile.program:
        profile_info["program"] = profile.program
    if profile.study_preference:
        profile_info["study_preference"] = profile.study_preference
    if profile.focus_session_duration:
        profile_info["focus_session"] = profile.focus_session_duration
    if profile.goals:
        import json as json_lib
        try:
            profile_info["goals"] = json_lib.loads(profile.goals)
        except:
            profile_info["goals"] = [profile.goals]
    
    return profile_info


def format_user_context(profile: dict) -> str:
    """Format user profile for LLM prompt"""
    if not profile:
        return ""
    
    lines = ["Given what I know about you:"]
    if profile.get("student"):
        lines.append("• Student")
    if profile.get("program"):
        lines.append(f"• {profile['program']}")
    if profile.get("study_preference"):
        lines.append(f"• {profile['study_preference']}-study preference")
    if profile.get("focus_session"):
        lines.append(f"• {profile['focus_session']} focus sessions")
    if profile.get("goals"):
        goals = profile["goals"]
        if isinstance(goals, list):
            for goal in goals:
                lines.append(f"• Goal: {goal}")
        else:
            lines.append(f"• Goal: {goals}")
    
    return "\n".join(lines)


def should_save_to_memory(message: str) -> bool:
    """Filter what gets saved to long-term memory"""
    ignore_words = [
        "hi", "hello", "hey", "thanks", "thank you", "yes", "no", 
        "ok", "okay", "sure", "got it", "thanks for the help",
        "good", "nice", "great", "awesome", "huh", "lol"
    ]
    
    msg_lower = message.lower().strip()
    
    # Skip very short messages
    if len(msg_lower) < 10:
        return False
    
    # Skip if message is in ignore list
    if msg_lower in ignore_words:
        return False
    
    # Save if it contains preference/goal indicators
    preference_indicators = [
        "i prefer", "i like", "i study", "i learn", "my goal", "i want",
        "remember", "remember that", "save this", "my", "best time",
        "prefer to", "usually", "always", "typically"
    ]
    
    for indicator in preference_indicators:
        if indicator in msg_lower:
            return True
    
    return False


# =========================================================
# MAIN ORCHESTRATION
# =========================================================

async def orchestrate_response(
    message: str,
    user_id: int,
    db: Session,
    conversation_id: Optional[int] = None,
):

    orchestration.start()

    lower_msg = message.lower()

    # =====================================================
    # FETCH CONTEXT
    # =====================================================

    conversation_history = get_conversation_history(user_id, db, limit=10)
    user_profile = get_user_profile(user_id, db)
    user_context = format_user_context(user_profile)

    # =====================================================
    # SIMPLE MESSAGES - SKIP ORCHESTRATION
    # =====================================================

    simple_messages = [
        "hi",
        "hello",
        "hey",
        "good morning",
        "good evening",
        "how are you"
    ]

    if message.lower().strip() in simple_messages:
        system_prompt = """
You are LifeOS AI.

You are a world-class personal AI assistant.

Behave like ChatGPT or Gemini.

Rules:
- Maintain conversation context.
- Remember what the user said earlier.
- Answer directly.
- Be warm and conversational.
- Don't repeat introductions.
- Don't ask "How can I help?" unless appropriate.
- If the user follows up, continue the conversation naturally.
- Personalize advice using known user information.
"""
        
        user_prompt = message
        if conversation_history:
            user_prompt = f"Conversation History:\n{conversation_history}\n\nUser: {message}"
        
        response = ask_llm(system_prompt, user_prompt)

        return {
            "response": response,
            "orchestration": []
        }

    # =====================================================
    # MEMORY SAVE
    # =====================================================

    if (
        "remember that" in lower_msg
        or "remember:" in lower_msg
        or "save this" in lower_msg
    ):

        memory_agent.save_memory(
            text=message,
            user_id=user_id,
            db=db,
            memory_type="preference",
            importance=10,
        )

        return {
            "response": "✅ Memory stored successfully.",
            "orchestration": orchestration.agent_reasoning,
        }

    # =====================================================
    # MEMORY RECALL
    # =====================================================

    if (
        "what do you remember" in lower_msg
        or "what do you know about me" in lower_msg
        or "my preferences" in lower_msg
    ):

        memories = memory_agent.recall_memories(
            user_id=user_id,
            db=db,
            limit=20
        )

        if not memories:
            return {
                "response": "I don't have any memories stored yet.",
                "orchestration": orchestration.agent_reasoning,
            }

        memory_text = "\n".join(
            [f"• {m.content}" for m in memories]
        )

        return {
            "response": f"I currently remember:\n\n{memory_text}",
            "orchestration": orchestration.agent_reasoning,
        }
    # =====================================================
    # INTENT DETECTION
    # =====================================================

    exam_keywords = [
        "exam",
        "mlp",
        "mlt",
        "quiz",
        "midterm",
        "end term",
        "iitm",
        "assignment",
        "bdm",
        "tds",
    ]

    if any(keyword in lower_msg for keyword in exam_keywords):

        orchestration.add_step(
            "supervisor",
            "routing",
            "Detected academic query"
        )

        intents = ["study", "planning"]

        if "research" in lower_msg:
            intents.append("research")

        if any(
            word in lower_msg
            for word in [
                "stress",
                "sleep",
                "burnout",
                "health",
                "anxiety"
            ]
        ):
            intents.append("health")

    else:

        intents = supervisor.analyze(message)

        if not intents:
            intents = ["general"]

    # =====================================================
    # MEMORY CONTEXT
    # =====================================================

    memories = memory_agent.recall_memories(
        user_id=user_id,
        db=db,
        limit=10,
    )

    memory_context = (
        "\n".join(
            [f"- {m.content[:100]}" for m in memories]
        )
        if memories
        else "No previous memories found."
    )

    outputs = []

    # =====================================================
    # STUDY AGENT
    # =====================================================

    if "study" in intents:

        study_prompt = f"""
User Memories:
{memory_context}

Current Request:
{message}
"""

        study_output = study_agent.analyze(study_prompt)
        outputs.append(study_output)

        orchestration.add_step(
            "study",
            "completed",
            "Study optimization completed"
        )

    # =====================================================
    # HEALTH AGENT
    # =====================================================

    if "health" in intents:

        health_output = health_agent.analyze(message)

        outputs.append(health_output)

        orchestration.add_step(
            "health",
            "completed",
            "Health optimization completed"
        )

    # =====================================================
    # PLANNER AGENT
    # =====================================================

    if "planning" in intents:

        planner_output = planner_agent.analyze(message)

        outputs.append(planner_output)
        orchestration.add_step(
            "planner",
            "completed",
            "Planning completed"
        )

    # =====================================================
    # RESEARCH AGENT
    # =====================================================

    if "research" in intents:

        research_output = research_agent.analyze(message)

        outputs.append(research_output)

        orchestration.add_step(
            "research",
            "completed",
            "Research completed"
        )

    # =====================================================
    # GENERAL AGENT
    # =====================================================

    if "general" in intents:

        general_prompt = f"""
You are LifeOS AI.

You are a world-class personal AI assistant.

Behave like ChatGPT or Gemini.

Rules:
- Maintain conversation context.
- Remember what the user said earlier.
- Answer directly.
- Be warm and conversational.
- Don't repeat introductions.
- Don't ask "How can I help?" unless appropriate.
- If the user follows up, continue the conversation naturally.
- Personalize advice using known user information.
"""
        
        user_prompt = message
        if conversation_history:
            user_prompt = f"Conversation History:\n{conversation_history}\n\nUser: {message}"
        
        if user_context:
            user_prompt = f"{user_context}\n\n{user_prompt}"

        general_output = ask_llm(general_prompt, user_prompt)

        outputs.append(general_output)
    # =====================================================
    # SUPERVISOR SYNTHESIS
    # =====================================================

    combine_all_results = "\n\n".join(outputs)

    orchestration.activate("supervisor")

    orchestration.add_step(
        "supervisor",
        "synthesizing",
        "Combining outputs from all specialist agents"
    )

    synthesis_input = combine_all_results if combine_all_results.strip() else message

    supervisor_prompt = f"""
You are LifeOS AI.

You are a premium AI assistant similar to ChatGPT, Gemini and Claude.

Known User Information:
{user_context}

Recent Conversation:
{conversation_history}
Your job:
- Answer naturally.
- Do NOT mention agents.
- Do NOT mention orchestration.
- Keep response under 150 words.
- No markdown.
- No headings.
- No bullet lists.
- No tables.
- No long schedules.
- Combine findings into one concise answer.
- End with one clear action.

Agent Findings:
{synthesis_input}

Respond directly to the user.
"""

    final_response = ask_llm(supervisor_prompt, synthesis_input)

    # =====================================================
    # SAVE CONVERSATION MEMORY
    # =====================================================

    # Only save meaningful messages to memory (filter out greetings/thanks)
    if should_save_to_memory(message):
        memory = Memory(
            user_id=user_id,
            memory_type="preference",
            content=message,
            importance=8,
        )

        db.add(memory)
        db.commit()

    return {
        "response": final_response,
        "orchestration": orchestration.agent_reasoning,
    }
# =========================================================
# FASTAPI APP
# =========================================================

app = FastAPI(
    title="LifeOS AI",
    version="1.0.0",
)

# FIXED CORS - Handle preflight requests properly
cors_origins_list = [
    origin.strip()
    for origin in settings.cors_origins.split(",")
    if origin.strip()
]

print("Allowed Origins:")
for origin in cors_origins_list:
    print(f"  - {origin}")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins_list,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# ROUTES
# =========================================================

@app.get("/")
async def root():

    return {
        "app": "LifeOS AI",
        "status": "running",
        "version": "1.0.0",
        "agents": [
            "supervisor",
            "study",
            "health",
            "planner",
            "research",
        ],
    }


@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.options("/chat")
async def options_chat():
    """Handle CORS preflight requests"""
    return {}


@app.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    try:
        # Reuse existing conversation or create new one
        if request.conversation_id:
            conversation = db.query(Conversation).filter(
                Conversation.id == request.conversation_id,
                Conversation.user_id == request.user_id
            ).first()
            
            if not conversation:
                conversation = Conversation(
                    user_id=request.user_id,
                    title=request.message[:50],
                )
                db.add(conversation)
                db.commit()
                db.refresh(conversation)
        else:
            conversation = Conversation(
                user_id=request.user_id,
                title=request.message[:50],
            )
            db.add(conversation)
            db.commit()
            db.refresh(conversation)

        # Save user message to database
        user_msg = Message(
            conversation_id=conversation.id,
            role="user",
            content=request.message
        )
        db.add(user_msg)
        db.commit()
         
        # Orchestrate response
        result = await orchestrate_response(
            request.message,
            request.user_id,
            db,
            conversation.id,
        )

        # Save assistant message
        msg = Message(
            conversation_id=conversation.id,
            role="assistant",
            content=result["response"],
            agent_name="supervisor",
            reasoning=json.dumps(result["orchestration"]),
        )

        db.add(msg)
        db.commit()
        db.refresh(msg)

        steps = [
            OrchestrationStep(
                agent=s["agent"],
                status=s["status"],
                reasoning=s["reasoning"],
                timestamp=s["timestamp"],
            )
            for s in result["orchestration"]
        ]

        return ChatResponse(
            id=msg.id,
            message=result["response"],
            agent="supervisor",
            orchestration=steps,
            workflow_state=orchestration.workflow_state,
            timestamp=datetime.utcnow().isoformat(),
        )
    
    except Exception as e:
        print(f"❌ ERROR in /chat endpoint:")
        print(f"   {type(e).__name__}: {str(e)}")
        traceback.print_exc()
        
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )


@app.get("/memory", response_model=List[MemoryResponse])
async def get_memories(
    user_id: int = 1,
    db: Session = Depends(get_db),
):

    memories = (
        db.query(Memory)
        .filter(Memory.user_id == user_id)
        .order_by(Memory.created_at.desc())
        .limit(20)
        .all()
    )

    return [
        MemoryResponse(
            id=m.id,
            memory_type=m.memory_type,
            content=m.content,
            importance=m.importance,
            created_at=m.created_at.isoformat(),
        )
        for m in memories
    ]
@app.get("/memory/history")
async def get_memory_history(
    limit: int = 10,
    user_id: int = 1,
    db: Session = Depends(get_db),
):

    memories = (
        db.query(Memory)
        .filter(Memory.user_id == user_id)
        .order_by(Memory.created_at.desc())
        .limit(limit)
        .all()
    )

    return {
        "history": [
            {
                "id": m.id,
                "type": m.memory_type,
                "content": m.content,
                "importance": m.importance,
                "created_at": m.created_at.isoformat(),
            }
            for m in memories
        ]
    }
@app.get("/agents/status")
async def get_agents_status():

    return {
        "agents": [
            {
                "name": "Supervisor",
                "status": "active",
            },
            {
                "name": "Study",
                "status": "idle",
            },
            {
                "name": "Health",
                "status": "idle",
            },
            {
                "name": "Planner",
                "status": "idle",
            },
            {
                "name": "Research",
                "status": "idle",
            },
        ],
        "workflow": orchestration.workflow_state,
    }


@app.get("/profile")
async def get_user_profile_endpoint(
    user_id: int = 1,
    db: Session = Depends(get_db),
):
    """Get user profile"""
    import json as json_lib
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
    
    if not profile:
        return {
            "user_id": user_id,
            "message": "No profile found. Create one using POST /profile"
        }
    
    goals = []
    if profile.goals:
        try:
            goals = json_lib.loads(profile.goals)
        except:
            goals = [profile.goals]
    
    return UserProfileResponse(
        id=profile.id,
        user_id=profile.user_id,
        is_student=profile.is_student,
        program=profile.program,
        study_preference=profile.study_preference,
        focus_session_duration=profile.focus_session_duration,
        goals=goals,
        custom_info=profile.custom_info,
        created_at=profile.created_at.isoformat(),
    )


@app.post("/profile")
async def create_or_update_profile(
    user_id: int = 1,
    profile_data: UserProfileRequest = None,
    db: Session = Depends(get_db),
):
    """Create or update user profile"""
    import json as json_lib
    
    if not profile_data:
        return {"error": "No profile data provided"}
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
    
    goals_json = None
    if profile_data.goals:
        goals_json = json_lib.dumps(profile_data.goals)
    
    if profile:
        # Update existing
        profile.is_student = profile_data.is_student
        profile.program = profile_data.program
        profile.study_preference = profile_data.study_preference
        profile.focus_session_duration = profile_data.focus_session_duration
        profile.goals = goals_json
        profile.custom_info = profile_data.custom_info
    else:
        # Create new
        profile = UserProfile(
            user_id=user_id,
            is_student=profile_data.is_student,
            program=profile_data.program,
            study_preference=profile_data.study_preference,
            focus_session_duration=profile_data.focus_session_duration,
            goals=goals_json,
            custom_info=profile_data.custom_info,
        )
        db.add(profile)
    
    db.commit()
    db.refresh(profile)
    
    goals = []
    if profile.goals:
        try:
            goals = json_lib.loads(profile.goals)
        except:
            goals = [profile.goals]
    
    return UserProfileResponse(
        id=profile.id,
        user_id=profile.user_id,
        is_student=profile.is_student,
        program=profile.program,
        study_preference=profile.study_preference,
        focus_session_duration=profile.focus_session_duration,
        goals=goals,
        custom_info=profile.custom_info,
        created_at=profile.created_at.isoformat(),
    )


@app.get("/api-status")
async def api_status():
    """Check if Ollama is running and responding"""
    
    try:
        response = requests.get(
            f"{settings.ollama_base_url}/api/tags",
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            return {
                "configured": True,
                "status": "working",
                "ollama_url": settings.ollama_base_url,
                "model": settings.ollama_model,
                "available_models": [m.get("name") for m in data.get("models", [])]
            }
        else:
            return {
                "configured": False,
                "status": "error",
                "message": "Ollama is not responding"
            }
    except requests.exceptions.ConnectionError:
        return {
            "configured": False,
            "status": "not_running",
            "message": "Cannot connect to Ollama",
            "help": "Make sure Ollama is running: ollama serve",
            "url": settings.ollama_base_url,
        }
    except Exception as e:
        return {
            "configured": False,
            "status": "error",
            "error": str(e),
        }

# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )