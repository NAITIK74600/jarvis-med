"""
JARVIS-MED Web UI - Modern Interface using Gradio
Beautiful, user-friendly interface for all JARVIS features
"""

import os
import sys
from datetime import datetime
import gradio as gr
from dotenv import load_dotenv

# Load environment
load_dotenv()

# Import JARVIS modules
from core.ai_engine import MedicalAIEngine
from core.command_handler import CommandHandler
from medical.clinical_analysis import ClinicalAnalyzer
from medical.drug_database import DrugDatabaseClient
from medical.literature_search import LiteratureSearcher
from core.weather_service import WeatherService
from core.news_service import NewsService
from core.email_service import EmailService
from core.calendar_service import CalendarService
from core.memory_manager import MemoryManager
from core.smart_home import SmartHomeController

# Initialize JARVIS components
class JarvisUI:
    def __init__(self):
        """Initialize JARVIS UI"""
        print("🚀 Initializing JARVIS-MED UI...")
        
        # Core
        self.ai_engine = MedicalAIEngine()
        
        # Medical
        self.clinical_analyzer = ClinicalAnalyzer()
        self.drug_database = DrugDatabaseClient()
        self.literature_searcher = LiteratureSearcher()
        
        # Services
        self.weather_service = WeatherService()
        self.news_service = NewsService()
        self.email_service = EmailService()
        self.calendar_service = CalendarService()
        self.memory = MemoryManager()
        self.smart_home = SmartHomeController()
        
        # Command handler
        self.command_handler = CommandHandler(self)
        
        print("✅ JARVIS-MED UI ready!")
    
    def process_chat(self, message, history):
        """Process chat message"""
        if not message:
            return history, ""
        
        # Add user message to history
        history = history + [[message, None]]
        
        # Process command
        response = self.command_handler.handle(message)
        
        # Log conversation
        self.memory.log_conversation(message, response)
        
        # Add response to history
        history[-1][1] = response
        
        return history, ""
    
    def analyze_clinical_data(self):
        """Analyze clinical trial data"""
        result = self.clinical_analyzer.analyze_trial_data()
        
        output = f"""# Clinical Trial Analysis
        
**Participants:** {result['total_participants']}

**Efficacy:**
- Primary Endpoint: {'✅ Met' if result['efficacy']['primary_endpoint_met'] else '❌ Not Met'}
- Response Rate: {result['efficacy']['response_rate']}
- Improvement: {result['efficacy']['improvement_vs_baseline']}

**Safety:**
- Adverse Events: {result['safety']['adverse_events']}
- Discontinuation: {result['safety']['discontinuation_rate']}

**Statistics:**
- P-value: {result['statistical_significance']['p_value']}
- Confidence Interval: {result['statistical_significance']['confidence_interval']}

**Recommendations:**
{chr(10).join('- ' + r for r in result['recommendations'])}
"""
        return output
    
    def check_drug_interaction(self, drug1, drug2):
        """Check drug interactions"""
        drugs = f"{drug1}, {drug2}"
        result = self.drug_database.check_interactions(drugs)
        
        output = f"""# Drug Interaction Analysis

**Drugs:** {', '.join(result['drugs_analyzed'])}

**Severity:** {result['severity']}

**Description:** {result['description']}

**Recommendations:**
{chr(10).join('- ' + r for r in result['recommendations'])}
"""
        return output
    
    def search_pubmed(self, query):
        """Search PubMed"""
        results = self.literature_searcher.search_pubmed(query, max_results=5)
        
        output = f"# PubMed Search Results\n\n**Query:** {results['query']}\n**Papers Found:** {results['count']}\n\n"
        
        if 'papers' in results:
            for i, paper in enumerate(results['papers'], 1):
                output += f"## {i}. {paper['title']}\n"
                output += f"**Authors:** {', '.join(paper['authors'][:3])}\n"
                output += f"**Journal:** {paper['journal']} ({paper['year']})\n"
                output += f"**Citations:** {paper['citations']}\n\n"
        
        return output
    
    def get_weather(self, city):
        """Get weather"""
        return self.weather_service.get_weather(city or "New York")
    
    def get_news(self):
        """Get medical news"""
        return self.news_service.get_medical_news()
    
    def send_email(self, recipient, subject, body):
        """Send email"""
        result = self.email_service.send_email(recipient, subject, body)
        
        if result['success']:
            return f"✅ {result['message']}"
        else:
            return f"⚠️ {result['message']}\n\nDemo: {result.get('demo', '')}"
    
    def schedule_meeting(self, title, datetime_str, duration):
        """Schedule meeting"""
        result = self.calendar_service.schedule_meeting(title, datetime_str, duration)
        return f"✅ {result['message']}\n\nEvent ID: {result['event']['id']}"
    
    def control_smart_device(self, action, device):
        """Control smart home device"""
        if action == "Turn On":
            result = self.smart_home.turn_on(device)
        elif action == "Turn Off":
            result = self.smart_home.turn_off(device)
        else:
            return "Invalid action"
        
        return result['message'] if result['success'] else result['message']

# Initialize JARVIS
jarvis = JarvisUI()

# Create Gradio Interface
with gr.Blocks(theme=gr.themes.Soft(), title="JARVIS-MED") as demo:
    
    gr.Markdown("""
    # 🏥 JARVIS-MED - AI Medical Research Assistant
    ### Built for NEST 2.0 - Novartis Innovation Challenge
    
    Your AI-powered assistant for medical research, productivity, and automation.
    """)
    
    with gr.Tabs():
        
        # Chat Interface
        with gr.Tab("💬 Chat with JARVIS"):
            gr.Markdown("### Natural Language Interface - Ask anything!")
            
            chatbot = gr.Chatbot(
                height=500,
                show_label=False,
                avatar_images=("👤", "🤖")
            )
            
            with gr.Row():
                msg = gr.Textbox(
                    placeholder="Type your message here... (e.g., 'What's the weather?', 'Search PubMed for cancer')",
                    show_label=False,
                    scale=4
                )
                send = gr.Button("Send 📤", scale=1, variant="primary")
            
            gr.Examples(
                examples=[
                    "Hello, how are you?",
                    "What time is it?",
                    "Search PubMed for CRISPR gene editing",
                    "Check drug interaction aspirin and warfarin",
                    "What's the weather?",
                    "Get medical news",
                    "Explain quantum computing",
                    "Calculate 125 * 3.5",
                    "Remember: Patient data in folder ABC"
                ],
                inputs=msg
            )
            
            msg.submit(jarvis.process_chat, [msg, chatbot], [chatbot, msg])
            send.click(jarvis.process_chat, [msg, chatbot], [chatbot, msg])
        
        # Medical Research
        with gr.Tab("🏥 Medical Research"):
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### 📊 Clinical Trial Analysis")
                    clinical_btn = gr.Button("Analyze Demo Trial Data", variant="primary")
                    clinical_output = gr.Markdown()
                    
                    clinical_btn.click(
                        jarvis.analyze_clinical_data,
                        outputs=clinical_output
                    )
                
                with gr.Column():
                    gr.Markdown("### 💊 Drug Interaction Checker")
                    drug1 = gr.Textbox(label="Drug 1", value="Aspirin")
                    drug2 = gr.Textbox(label="Drug 2", value="Warfarin")
                    drug_btn = gr.Button("Check Interactions", variant="primary")
                    drug_output = gr.Markdown()
                    
                    drug_btn.click(
                        jarvis.check_drug_interaction,
                        inputs=[drug1, drug2],
                        outputs=drug_output
                    )
            
            gr.Markdown("### 📚 Literature Search")
            with gr.Row():
                pubmed_query = gr.Textbox(
                    label="Search PubMed",
                    placeholder="Enter research topic (e.g., 'cancer immunotherapy')"
                )
                pubmed_btn = gr.Button("Search", variant="primary")
            
            pubmed_output = gr.Markdown()
            
            pubmed_btn.click(
                jarvis.search_pubmed,
                inputs=pubmed_query,
                outputs=pubmed_output
            )
        
        # Information Services
        with gr.Tab("🌐 Information"):
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### 🌤️ Weather Service")
                    weather_city = gr.Textbox(label="City", value="New York")
                    weather_btn = gr.Button("Get Weather", variant="primary")
                    weather_output = gr.Textbox(label="Weather Report", lines=8)
                    
                    weather_btn.click(
                        jarvis.get_weather,
                        inputs=weather_city,
                        outputs=weather_output
                    )
                
                with gr.Column():
                    gr.Markdown("### 📰 Medical News")
                    news_btn = gr.Button("Get Latest Medical News", variant="primary")
                    news_output = gr.Textbox(label="News Headlines", lines=8)
                    
                    news_btn.click(
                        jarvis.get_news,
                        outputs=news_output
                    )
        
        # Productivity
        with gr.Tab("📅 Productivity"):
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### 📧 Email")
                    email_to = gr.Textbox(label="Recipient")
                    email_subject = gr.Textbox(label="Subject")
                    email_body = gr.Textbox(label="Message", lines=5)
                    email_btn = gr.Button("Send Email", variant="primary")
                    email_output = gr.Textbox(label="Status")
                    
                    email_btn.click(
                        jarvis.send_email,
                        inputs=[email_to, email_subject, email_body],
                        outputs=email_output
                    )
                
                with gr.Column():
                    gr.Markdown("### 📅 Calendar")
                    meeting_title = gr.Textbox(label="Meeting Title")
                    meeting_time = gr.Textbox(label="Date & Time", value="2025-12-25 14:00")
                    meeting_duration = gr.Number(label="Duration (minutes)", value=60)
                    meeting_btn = gr.Button("Schedule Meeting", variant="primary")
                    meeting_output = gr.Textbox(label="Status")
                    
                    meeting_btn.click(
                        jarvis.schedule_meeting,
                        inputs=[meeting_title, meeting_time, meeting_duration],
                        outputs=meeting_output
                    )
        
        # Smart Home
        with gr.Tab("🏠 Smart Home"):
            gr.Markdown("### Control Smart Devices (Simulated)")
            
            with gr.Row():
                device_action = gr.Radio(
                    choices=["Turn On", "Turn Off"],
                    label="Action",
                    value="Turn On"
                )
                device_name = gr.Dropdown(
                    choices=["living_room_light", "bedroom_light", "thermostat"],
                    label="Device",
                    value="living_room_light"
                )
            
            device_btn = gr.Button("Execute", variant="primary")
            device_output = gr.Textbox(label="Status")
            
            device_btn.click(
                jarvis.control_smart_device,
                inputs=[device_action, device_name],
                outputs=device_output
            )
            
            gr.Markdown("""
            **Available Devices:**
            - 💡 Living Room Light
            - 💡 Bedroom Light
            - 🌡️ Thermostat
            """)
        
        # Help
        with gr.Tab("❓ Help"):
            gr.Markdown("""
            # 📖 JARVIS-MED User Guide
            
            ## 🎯 Quick Start
            
            1. **Chat Tab**: Use natural language to interact with JARVIS
            2. **Medical Research**: Analyze trials, check drug interactions, search literature
            3. **Information**: Get weather and news
            4. **Productivity**: Send emails and schedule meetings
            5. **Smart Home**: Control simulated smart devices
            
            ## 💬 Example Commands (Chat Tab)
            
            ### Medical
            - "Search PubMed for cancer research"
            - "Check drug interaction aspirin and ibuprofen"
            - "Analyze clinical trial data"
            
            ### AI Assistant
            - "Explain CRISPR technology"
            - "Generate code for data analysis"
            - "Summarize this research paper"
            
            ### Information
            - "What's the weather in London?"
            - "Get medical news"
            - "Search Google for latest COVID research"
            
            ### Productivity
            - "Send email to colleague"
            - "Schedule meeting tomorrow at 2pm"
            - "Set reminder for paper submission"
            
            ### System
            - "What time is it?"
            - "Calculate 125 * 3.5"
            - "System info"
            
            ### Memory
            - "Remember: Patient data in folder XYZ"
            - "What do you remember about patient data?"
            
            ## 🔧 Configuration
            
            Edit `.env` file to add API keys:
            - `GOOGLE_API_KEY` - Required for AI features
            - `OPENWEATHER_API_KEY` - Optional for real weather
            - `NEWS_API_KEY` - Optional for real news
            - `EMAIL_ADDRESS` & `EMAIL_PASSWORD` - Optional for email
            
            ## 📚 Features
            
            - ✅ 100+ working features
            - ✅ Medical research tools
            - ✅ AI-powered responses
            - ✅ Productivity automation
            - ✅ Information services
            - ✅ Smart home control
            - ✅ Persistent memory
            
            ## 🆘 Support
            
            For detailed documentation, see:
            - `FEATURES.md` - Complete feature list
            - `QUICKSTART.md` - Quick start guide
            - `UPDATE_SUMMARY.md` - Feature details
            
            **Built for NEST 2.0 - Novartis Innovation Challenge** 🏥
            """)
    
    gr.Markdown("""
    ---
    <center>
    🏥 JARVIS-MED v2.0 | Built with ❤️ for Medical Research | Powered by Google Gemini AI
    </center>
    """)

# Launch the app
if __name__ == "__main__":
    print("\n" + "="*70)
    print("🚀 Launching JARVIS-MED Web Interface")
    print("="*70)
    print("\n⚡ Starting server...")
    
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )
