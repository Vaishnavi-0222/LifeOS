<template>
  <div class="flex h-screen bg-gradient-cyber text-white overflow-hidden">
    <div class="w-64 bg-gradient-to-b from-grid-dark to-deep-space border-r border-cyan-500 border-opacity-20 p-6 overflow-y-auto">
      <div class="mb-8">
        <h1 class="text-2xl font-bold neon-text flex items-center gap-2">
          <Zap class="w-6 h-6" />
          LifeOS
        </h1>
        <p class="text-xs text-cyan-300 opacity-70 mt-1">AI Operating System</p>
      </div>

      <nav class="space-y-2 mb-8">
        <button @click="activeTab = 'chat'" :class="['w-full text-left px-4 py-2 rounded transition', activeTab === 'chat' ? 'bg-cyan-500 bg-opacity-20 text-neon-cyan' : 'text-gray-300 hover:bg-opacity-10']" class="bg-opacity-0 hover:bg-white">
          <MessageCircle class="w-4 h-4 inline mr-2" />
          Chat
        </button>
        <button @click="activeTab = 'memory'" :class="['w-full text-left px-4 py-2 rounded transition', activeTab === 'memory' ? 'bg-cyan-500 bg-opacity-20 text-neon-cyan' : 'text-gray-300 hover:bg-opacity-10']" class="bg-opacity-0 hover:bg-white">
          <Brain class="w-4 h-4 inline mr-2" />
          Memory
        </button>
        <button @click="activeTab = 'agents'" :class="['w-full text-left px-4 py-2 rounded transition', activeTab === 'agents' ? 'bg-cyan-500 bg-opacity-20 text-neon-cyan' : 'text-gray-300 hover:bg-opacity-10']" class="bg-opacity-0 hover:bg-white">
          <Cpu class="w-4 h-4 inline mr-2" />
          Agents
        </button>
        <button @click="activeTab = 'tasks'" :class="['w-full text-left px-4 py-2 rounded transition', activeTab === 'tasks' ? 'bg-cyan-500 bg-opacity-20 text-neon-cyan' : 'text-gray-300 hover:bg-opacity-10']" class="bg-opacity-0 hover:bg-white">
          <CheckSquare class="w-4 h-4 inline mr-2" />
          Tasks
        </button>
      </nav>

      <div class="mb-8 p-4 glass">
        <h3 class="text-xs font-semibold text-neon-cyan mb-3 uppercase">Agents</h3>
        <div class="space-y-2">
          <div v-for="agent in activeAgents" :key="agent" class="flex items-center gap-2">
            <div class="w-2 h-2 rounded-full bg-neon-cyan pulse-glow"></div>
            <span class="text-xs text-gray-300 capitalize">{{ agent }}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="flex-1 flex flex-col overflow-hidden">
      <div v-if="activeTab === 'chat'" class="flex-1 flex flex-col overflow-hidden">
        <div class="h-16 border-b border-cyan-500 border-opacity-20 px-8 flex items-center justify-between bg-gradient-to-r from-grid-dark to-transparent">
          <h2 class="text-xl font-bold">Orchestration Console</h2>
          <div class="text-sm text-gray-400">{{ new Date().toLocaleTimeString() }}</div>
        </div>

        <div class="flex-1 overflow-y-auto p-6 space-y-4">
          <div v-for="(msg, i) in messages" :key="i" :class="['p-4 rounded-lg glass animate-in', msg.role === 'user' ? 'ml-12 bg-blue-500 bg-opacity-10' : 'mr-12 bg-purple-500 bg-opacity-10']">
            <div class="flex items-start gap-3">
              <div v-if="msg.role !== 'user'" class="flex-shrink-0">
                <Zap class="w-5 h-5 text-neon-cyan" />
              </div>
              <div class="flex-1">
                <div class="text-xs font-semibold text-cyan-400 mb-2">
                  {{ msg.role === 'user' ? 'You' : 'LifeOS' }}
                </div>
                <div class="text-sm leading-relaxed" v-html="renderMarkdown(msg.content)"></div>
              </div>
            </div>
          </div>

          <div v-if="orchestrationSteps.length > 0" class="mt-8 p-6 glass">
            <h3 class="text-sm font-semibold text-neon-cyan mb-4">Orchestration Flow</h3>
            <div class="space-y-2">
              <div v-for="(step, i) in orchestrationSteps" :key="i" class="flex items-center gap-3 text-xs">
                <div class="w-2 h-2 rounded-full bg-cyber pulse-glow"></div>
                <span class="font-mono text-gray-300">[{{ step.agent.toUpperCase() }}]</span>
                <span class="text-gray-400">{{ step.reasoning }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="h-24 border-t border-cyan-500 border-opacity-20 px-6 py-4 flex gap-3">
          <input
            v-model="inputMessage"
            @keydown.enter="sendMessage"
            type="text"
            placeholder="Describe your situation..."
            class="flex-1 bg-grid-dark border border-cyan-500 border-opacity-30 rounded px-4 py-2 text-sm focus:outline-none focus:border-neon-cyan focus:shadow-glow-cyber"
          />
          <button
            @click="sendMessage"
            class="px-6 py-2 bg-gradient-to-r from-cyber to-neon-cyan text-deep-space font-semibold rounded hover:shadow-glow-cyber transition"
          >
            <Send class="w-4 h-4" />
          </button>
        </div>
      </div>

      <div v-else-if="activeTab === 'memory'" class="flex-1 overflow-y-auto p-8">
        <h2 class="text-2xl font-bold mb-6">Memory Timeline</h2>
        <div class="space-y-4">
          <div v-for="(mem, i) in memories" :key="i" class="p-4 glass">
            <div class="flex items-start justify-between">
              <div>
                <div class="text-xs font-semibold text-neon-cyan uppercase mb-1">{{ mem.memory_type }}</div>
                <p class="text-sm text-gray-300">{{ mem.content }}</p>
              </div>
              <div class="text-xs text-gray-500">{{ new Date(mem.created_at).toLocaleDateString() }}</div>
            </div>
          </div>
        </div>
      </div>

      <div v-else-if="activeTab === 'agents'" class="flex-1 overflow-y-auto p-8">
        <h2 class="text-2xl font-bold mb-6">Agent Status</h2>
        <div class="grid grid-cols-2 gap-4">
          <div v-for="agent in agentList" :key="agent.name" class="p-6 glass glow-cyan">
            <div class="flex items-center justify-between mb-2">
              <h3 class="font-semibold text-neon-cyan capitalize">{{ agent.name }}</h3>
              <div :class="['w-3 h-3 rounded-full', agent.active ? 'bg-neon-cyan pulse-glow' : 'bg-gray-600']"></div>
            </div>
            <p class="text-xs text-gray-400">{{ agent.description }}</p>
          </div>
        </div>
      </div>

      <div v-else-if="activeTab === 'tasks'" class="flex-1 overflow-y-auto p-8">
        <h2 class="text-2xl font-bold mb-6">Active Tasks</h2>
        <div class="space-y-3">
          <div v-for="task in tasks" :key="task.id" class="p-4 glass flex items-center gap-4">
            <div :class="['w-6 h-6 rounded border flex items-center justify-center', task.completed ? 'bg-cyber border-cyber' : 'border-gray-500']">
              <Check v-if="task.completed" class="w-4 h-4 text-deep-space" />
            </div>
            <div class="flex-1">
              <p class="font-medium">{{ task.title }}</p>
              <p class="text-xs text-gray-400">{{ task.due }}</p>
            </div>
            <div class="text-xs px-2 py-1 bg-neural-purple bg-opacity-20 rounded">{{ task.priority }}</div>
          </div>
        </div>
      </div>
    </div>

    <div class="w-80 bg-gradient-to-b from-grid-dark to-deep-space border-l border-cyan-500 border-opacity-20 p-6 overflow-y-auto">
      <h3 class="text-sm font-semibold text-neon-cyan mb-4 uppercase">Active Insights</h3>
      
      <div class="space-y-4">
        <div class="p-4 glass">
          <div class="flex items-center justify-between mb-2">
            <span class="text-xs text-gray-400">Orchestration Progress</span>
            <span class="text-xs font-semibold text-neon-cyan">{{ workflowProgress }}%</span>
          </div>
          <div class="h-2 bg-grid-dark rounded-full overflow-hidden">
            <div :style="{ width: workflowProgress + '%' }" class="h-full bg-gradient-to-r from-cyber to-neon-cyan transition-all duration-500"></div>
          </div>
        </div>

        <div class="p-4 glass">
          <h4 class="text-xs font-semibold text-gray-400 mb-3 uppercase">Active Agents</h4>
          <div class="space-y-2">
            <div v-for="agent in activeAgents" :key="agent" class="flex items-center gap-2">
              <Cpu class="w-3 h-3 text-neon-cyan" />
              <span class="text-xs text-gray-300">{{ agent }}</span>
            </div>
          </div>
        </div>

        <div class="p-4 glass">
          <div class="text-xs text-gray-400 mb-2">Health Context</div>
          <div class="text-sm text-gray-300 leading-relaxed">
            Sleep quality: <span class="text-neon-cyan">Good</span><br>
            Stress level: <span class="text-neural-purple">Moderate</span><br>
            Focus: <span class="text-neon-cyan">High</span>
          </div>
        </div>

        <div class="p-4 glass">
          <div class="text-xs text-gray-400 mb-2">Study Context</div>
          <div class="text-sm text-gray-300 leading-relaxed">
            Exams: <span class="text-neon-cyan">Next week</span><br>
            Priority subjects: <span class="text-neural-purple">ML, DS</span><br>
            Study hours: <span class="text-neon-cyan">6/day</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Zap, MessageCircle, Brain, Cpu, CheckSquare, Send, Check } from 'lucide-vue-next'
import axios from 'axios'

// State declarations
const activeTab = ref('chat')
const inputMessage = ref('')
const messages = ref([])
const memories = ref([])
const tasks = ref([])
const orchestrationSteps = ref([])
const workflowProgress = ref(0)
const activeAgents = ref([])

const agentList = ref([
  { name: 'supervisor', description: 'Orchestration and intent analysis', active: false },
  { name: 'memory', description: 'Long-term context management', active: false },
  { name: 'planner', description: 'Schedule and prioritization', active: false },
  { name: 'study', description: 'Exam and focus optimization', active: false },
  { name: 'health', description: 'Wellness and recovery', active: false },
  { name: 'research', description: 'Information gathering', active: false },
])

// ==========================================
// THE NUCLEAR OPTION: NATIVE REGEX PARSER
// ==========================================
const renderMarkdown = (text) => {
  if (!text) return '';
  let html = text;

  // 1. Convert newlines to breaks to prevent the text from clumping together
  html = html.replace(/\n/g, '<br>');

  // 2. Bold text (e.g., **Title**) -> Turns it Neon Cyan
  html = html.replace(/\*\*(.*?)\*\*/g, '<strong class="text-neon-cyan font-bold">$1</strong>');

  // 3. Headers (e.g., ### Header) -> Gives it spacing and color
  html = html.replace(/(?:^|<br>|--- )### (.*?)(?=<br>|$)/g, '<div class="text-lg text-white font-bold mt-5 mb-2 border-b border-cyan-500/30 pb-1">$1</div>');
  
  // 4. Horizontal rules (e.g., ---)
  html = html.replace(/(?:<br>)?---(?:<br>)?/g, '<div class="w-full h-px bg-cyan-500/20 my-4"></div>');

  // 5. Bullet points (e.g., - Item) -> Adds a custom dot
  html = html.replace(/(?:^|<br>)- (.*?)(?=<br>|$)/g, '<div class="ml-2 flex gap-2 mt-1"><span class="text-cyan-500 font-bold">•</span><span>$1</span></div>');

  return html;
}
// ==========================================

// API client
const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
  withCredentials: false, 
})

// Methods
const sendMessage = async () => {
  if (!inputMessage.value.trim()) return

  // Add user message
  messages.value.push({
    role: 'user',
    agent: 'You',
    content: inputMessage.value,
  })

  const userMessage = inputMessage.value
  inputMessage.value = ''

  try {
    // Send to backend
    const response = await api.post('/chat', {
      message: userMessage,
      user_id: 1,
    })

    // Add assistant response
    messages.value.push({
      role: 'assistant',
      agent: response.data.agent,
      content: response.data.message,
    })

    // Update orchestration
    orchestrationSteps.value = response.data.orchestration
    workflowProgress.value = response.data.workflow_state.progress
    activeAgents.value = response.data.workflow_state.agents_active

    // Fetch memories
    loadMemories()
  } catch (error) {
    console.error('Error:', error)
    messages.value.push({
      role: 'assistant',
      agent: 'system',
      content: 'Error processing request. Please try again.',
    })
  }
}

const loadMemories = async () => {
  try {
    const response = await api.get('/memory/history?limit=10')
    memories.value = response.data.history || []
  } catch (error) {
    console.error('Error loading memories:', error)
  }
}

const loadAgentStatus = async () => {
  try {
    const response = await api.get('/agents/status')
    // Update agent list with status
  } catch (error) {
    console.error('Error loading agent status:', error)
  }
}

// Initialize
onMounted(() => {
  // Sample tasks
  tasks.value = [
    { id: 1, title: 'Complete ML assignment', due: 'Today', priority: 'High', completed: false },
    { id: 2, title: 'Review calculus notes', due: 'Tomorrow', priority: 'Medium', completed: false },
    { id: 3, title: 'Gym session', due: 'Today', priority: 'Medium', completed: true },
  ]

  // Initial message
  messages.value.push({
    role: 'assistant',
    agent: 'Supervisor',
    content: 'Welcome to LifeOS AI. I\'m your personal AI operating system. Describe any challenges you\'re facing - studies, wellness, productivity - and I\'ll orchestrate my team of specialized agents to help.',
  })

  // Load initial data
  loadMemories()
  loadAgentStatus()
})
</script>