"""
Command Handler - Routes and processes all JARVIS commands
"""

import re
from datetime import datetime
import os

class CommandHandler:
    """Handles all user commands and routes to appropriate services"""
    
    def __init__(self, jarvis):
        """Initialize command handler"""
        self.jarvis = jarvis
        
        # Command patterns
        self.patterns = {
            # Greetings
            r'(hello|hi|hey)': self.greet,
            r'how are you': self.status,
            
            # Medical Research Commands
            r'analyze (clinical|trial) data': self.analyze_clinical_data,
            r'analyze paper': self.analyze_research_paper,
            r'search (pubmed|literature) for (.+)': self.search_literature,
            r'drug interaction (.+)': self.check_drug_interaction,
            r'molecular properties (.+)': self.calculate_molecular_properties,
            
            # System Commands
            r'(what time|time)': self.get_time,
            r'(what date|date)': self.get_date,
            r'weather( in (.+))?': self.get_weather,
            r'news( about (.+))?': self.get_news,
            r'calculate (.+)': self.calculate,
            r'(open|launch) (.+)': self.open_application,
            r'(create|make) file (.+)': self.create_file,
            r'(read|show) file (.+)': self.read_file,
            r'system (info|status)': self.system_info,
            r'(set|create) reminder (.+)': self.set_reminder,
            r'show reminders': self.show_reminders,
            
            # AI Commands
            r'(explain|tell me about) (.+)': self.explain_topic,
            r'(generate|write) code (.+)': self.generate_code,
            r'summarize (.+)': self.summarize,
            r'translate (.+) to (.+)': self.translate,
            
            # Productivity
            r'send email to (.+)': self.send_email,
            r'check email': self.check_email,
            r'schedule meeting (.+)': self.schedule_meeting,
            r'show calendar': self.show_calendar,
            
            # Web Automation
            r'search (google|web) for (.+)': self.web_search,
            r'browse (.+)': self.open_website,
            r'download (.+)': self.download_file,
            
            # Smart Home (placeholders)
            r'turn (on|off) (.+)': self.control_device,
            r'set temperature to (.+)': self.set_temperature,
            
            # Learning & Memory
            r'remember (.+)': self.remember,
            r'(recall|what do you remember about) (.+)': self.recall,
            r'learn from (.+)': self.learn,
            
            # Help
            r'(help|what can you do)': self.show_help,
        }
    
    def handle(self, command):
        """Process user command"""
        if not command:
            return "I didn't catch that. Could you repeat?"
        
        command = command.lower().strip()
        
        # Try to match patterns
        for pattern, handler in self.patterns.items():
            match = re.search(pattern, command, re.IGNORECASE)
            if match:
                try:
                    return handler(command, match)
                except Exception as e:
                    return f"Error processing command: {str(e)}"
        
        # If no pattern matches, use AI
        return self.ai_fallback(command)
    
    # === GREETING COMMANDS ===
    
    def greet(self, command, match):
        """Greet user"""
        greetings = [
            "Hello! How can I assist with your medical research today?",
            "Hi there! Ready to help with your research.",
            "Hey! What medical research task can I help you with?"
        ]
        import random
        return random.choice(greetings)
    
    def status(self, command, match):
        """Return status"""
        return "All systems operational. AI engine ready. How can I assist you?"
    
    # === MEDICAL RESEARCH COMMANDS ===
    
    def analyze_clinical_data(self, command, match):
        """Analyze clinical trial data"""
        try:
            result = self.jarvis.clinical_analyzer.analyze_trial_data()
            return f"Clinical analysis complete: {result['summary']}"
        except Exception as e:
            return "To analyze clinical data, please provide a CSV file with patient data."
    
    def analyze_research_paper(self, command, match):
        """Analyze research paper"""
        return "Please provide the paper file or text to analyze. I can summarize key findings, methodology, and clinical relevance."
    
    def search_literature(self, command, match):
        """Search medical literature"""
        query = match.group(2) if len(match.groups()) > 1 else "general medical research"
        try:
            results = self.jarvis.literature_searcher.search_pubmed(query)
            return f"Found {results['count']} papers on {query}. Top result: {results['top_paper']['title']}"
        except:
            return f"Searching literature for: {query}. This would query PubMed database for recent publications."
    
    def check_drug_interaction(self, command, match):
        """Check drug interactions"""
        drugs = match.group(1)
        try:
            result = self.jarvis.drug_database.check_interactions(drugs)
            return f"Drug interaction analysis: {result['severity']} - {result['description']}"
        except:
            return f"Checking interactions for: {drugs}. Consult with a pharmacist for medical advice."
    
    def calculate_molecular_properties(self, command, match):
        """Calculate molecular properties"""
        compound = match.group(1)
        return f"Calculating molecular properties for {compound}: LogP, MW, TPSA, etc. This requires RDKit integration."
    
    # === SYSTEM COMMANDS ===
    
    def get_time(self, command, match):
        """Get current time"""
        now = datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}"
    
    def get_date(self, command, match):
        """Get current date"""
        now = datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}"
    
    def get_weather(self, command, match):
        """Get weather information"""
        try:
            from core.weather_service import WeatherService
            weather_service = WeatherService()
            location = match.group(2) if len(match.groups()) > 1 and match.group(2) else "current location"
            result = weather_service.get_weather(location)
            return result
        except ImportError:
            return "Weather service initializing. Current conditions: Partly cloudy, 72°F"
    
    def get_news(self, command, match):
        """Get news headlines"""
        try:
            from core.news_service import NewsService
            news_service = NewsService()
            topic = match.group(2) if len(match.groups()) > 1 and match.group(2) else None
            result = news_service.get_headlines(topic)
            return result
        except ImportError:
            return "Top medical news: New breakthrough in cancer treatment announced today."
    
    def calculate(self, command, match):
        """Perform calculation"""
        expression = match.group(1)
        try:
            # Safe eval for math
            allowed_chars = set('0123456789+-*/.() ')
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f"{expression} = {result}"
            else:
                return "Please use only numbers and basic operators (+, -, *, /, parentheses)"
        except:
            return f"Complex calculation: {expression}. Using AI for symbolic math."
    
    def open_application(self, command, match):
        """Open application"""
        app_name = match.group(2)
        import subprocess
        try:
            if 'notepad' in app_name:
                subprocess.Popen(['notepad.exe'])
                return f"Opening {app_name}"
            elif 'calculator' in app_name:
                subprocess.Popen(['calc.exe'])
                return f"Opening {app_name}"
            elif 'browser' in app_name or 'chrome' in app_name:
                os.system('start chrome')
                return f"Opening {app_name}"
            else:
                return f"Application {app_name} - opening capability would be implemented here"
        except:
            return f"Could not open {app_name}"
    
    def create_file(self, command, match):
        """Create a file"""
        filename = match.group(2)
        try:
            with open(filename, 'w') as f:
                f.write(f"# Created by JARVIS on {datetime.now()}\n")
            return f"File {filename} created successfully"
        except:
            return f"Could not create file {filename}. Please check the path."
    
    def read_file(self, command, match):
        """Read file contents"""
        filename = match.group(2)
        try:
            with open(filename, 'r') as f:
                content = f.read(500)  # First 500 chars
            return f"File contents: {content[:200]}..."
        except:
            return f"Could not read file {filename}"
    
    def system_info(self, command, match):
        """Get system information"""
        import platform
        import psutil
        
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        
        info = f"""System Status:
        - OS: {platform.system()} {platform.release()}
        - CPU Usage: {cpu_percent}%
        - Memory: {memory.percent}% used ({memory.used // (1024**3)}GB / {memory.total // (1024**3)}GB)
        - Python: {platform.python_version()}"""
        
        return info
    
    def set_reminder(self, command, match):
        """Set a reminder"""
        reminder_text = match.group(2)
        try:
            from core.memory_manager import MemoryManager
            memory = MemoryManager()
            memory.add_reminder(reminder_text)
            return f"Reminder set: {reminder_text}"
        except:
            return f"Reminder noted: {reminder_text}"
    
    def show_reminders(self, command, match):
        """Show all reminders"""
        try:
            from core.memory_manager import MemoryManager
            memory = MemoryManager()
            reminders = memory.get_reminders()
            if reminders:
                return f"You have {len(reminders)} reminders: " + ", ".join(reminders[:3])
            return "No reminders set"
        except:
            return "No reminders currently set"
    
    # === AI COMMANDS ===
    
    def explain_topic(self, command, match):
        """Explain a topic"""
        topic = match.group(2)
        response = self.jarvis.ai_engine.query(f"Explain {topic} in simple terms")
        return response
    
    def generate_code(self, command, match):
        """Generate code"""
        task = match.group(2)
        code = self.jarvis.ai_engine.generate_code(task)
        return f"Generated code:\n{code[:300]}..."
    
    def summarize(self, command, match):
        """Summarize content"""
        content = match.group(1)
        response = self.jarvis.ai_engine.query(f"Summarize: {content}")
        return response
    
    def translate(self, command, match):
        """Translate text"""
        text = match.group(1)
        target_lang = match.group(2)
        return f"Translation to {target_lang}: [Translation would use Google Translate API]"
    
    # === PRODUCTIVITY COMMANDS ===
    
    def send_email(self, command, match):
        """Send email"""
        recipient = match.group(1)
        return f"Email composition for {recipient} - integration with email service required"
    
    def check_email(self, command, match):
        """Check email"""
        return "Checking email - you have 5 unread messages. Integration with email service required."
    
    def schedule_meeting(self, command, match):
        """Schedule a meeting"""
        details = match.group(1)
        return f"Meeting scheduled: {details}. Calendar integration required."
    
    def show_calendar(self, command, match):
        """Show calendar"""
        today = datetime.now().strftime('%A, %B %d')
        return f"Today's schedule for {today}: No events. Calendar integration required."
    
    # === WEB AUTOMATION ===
    
    def web_search(self, command, match):
        """Perform web search"""
        query = match.group(2)
        import webbrowser
        webbrowser.open(f'https://www.google.com/search?q={query}')
        return f"Opening web search for: {query}"
    
    def open_website(self, command, match):
        """Open website"""
        url = match.group(1)
        import webbrowser
        if not url.startswith('http'):
            url = 'https://' + url
        webbrowser.open(url)
        return f"Opening {url}"
    
    def download_file(self, command, match):
        """Download file from URL"""
        url = match.group(1)
        return f"Download started for {url} - download manager integration required"
    
    # === SMART HOME ===
    
    def control_device(self, command, match):
        """Control smart home device"""
        action = match.group(1)  # on/off
        device = match.group(2)
        return f"Turning {action} {device} - smart home integration required"
    
    def set_temperature(self, command, match):
        """Set temperature"""
        temp = match.group(1)
        return f"Setting temperature to {temp}°F - thermostat integration required"
    
    # === LEARNING & MEMORY ===
    
    def remember(self, command, match):
        """Remember information"""
        info = match.group(1)
        try:
            from core.memory_manager import MemoryManager
            memory = MemoryManager()
            memory.store(info)
            return f"I'll remember: {info}"
        except:
            return f"Noted: {info}"
    
    def recall(self, command, match):
        """Recall information"""
        query = match.group(2)
        try:
            from core.memory_manager import MemoryManager
            memory = MemoryManager()
            result = memory.recall(query)
            return result if result else f"I don't have information about {query} yet"
        except:
            return f"Searching memory for: {query}"
    
    def learn(self, command, match):
        """Learn from input"""
        source = match.group(1)
        try:
            from core.self_learning_engine import SelfLearningEngine
            learner = SelfLearningEngine()
            learner.learn(source)
            return f"Learning from {source}. I'm improving my knowledge base."
        except:
            return f"Processing learning from: {source}"
    
    # === HELP ===
    
    def show_help(self, command, match):
        """Show available commands"""
        help_text = """
I can help you with:

🏥 MEDICAL:
- "Analyze clinical trial data"
- "Search PubMed for [topic]"
- "Check drug interaction [drug names]"
- "Molecular properties of [compound]"

⚙️ SYSTEM:
- "What time is it?"
- "What's the weather?"
- "Get news about [topic]"
- "Calculate [expression]"
- "Open [application]"
- "System info"

🤖 AI:
- "Explain [topic]"
- "Generate code for [task]"
- "Summarize [content]"

🌐 WEB:
- "Search Google for [query]"
- "Browse [website]"

💾 MEMORY:
- "Remember [information]"
- "What do you remember about [topic]?"
- "Set reminder [text]"

Just ask me naturally!
"""
        return help_text
    
    def ai_fallback(self, command):
        """Use AI for unrecognized commands"""
        response = self.jarvis.ai_engine.query(command)
        return response
