"""
🏥 JARVIS-MED - AI Medical Research Assistant
Main Application Entry Point

Built for NEST 2.0 - Novartis Innovation Challenge
"""

import os
import sys
import warnings
from datetime import datetime
from pathlib import Path

# Suppress warnings for clean startup
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

# Professional startup banner
print("\n" + "="*70)
print("🏥 JARVIS-MED - AI Medical Research Assistant")
print("Built for NEST 2.0 - Novartis Innovation Challenge")
print("="*70)
print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("-"*70)

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Verify API key
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
if not GOOGLE_API_KEY:
    print("❌ ERROR: GOOGLE_API_KEY not found!")
    print("Please add your API key to .env file")
    sys.exit(1)

print("✅ Google API Key loaded")

# Core imports
try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    print("✅ LangChain components loaded")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Run: pip install -r requirements.txt")
    sys.exit(1)

# Import core modules
from core.ai_engine import MedicalAIEngine
from core.voice_engine import VoiceEngine
from core.command_handler import CommandHandler

# Import medical modules
from medical.clinical_analysis import ClinicalAnalyzer
from medical.drug_database import DrugDatabaseClient
from medical.literature_search import LiteratureSearcher

class JarvisMed:
    """Main JARVIS-MED Application"""
    
    def __init__(self):
        """Initialize JARVIS-MED"""
        print("\n🚀 Initializing JARVIS-MED...")
        
        # Initialize AI Engine
        print("  ⚙️ Loading AI engine...")
        self.ai_engine = MedicalAIEngine()
        
        # Initialize Voice Engine
        print("  🎤 Loading voice recognition...")
        self.voice_engine = VoiceEngine()
        
        # Initialize Command Handler
        print("  🔧 Loading command handler...")
        self.command_handler = CommandHandler(self)
        
        # Initialize Medical Tools
        print("  🧬 Loading medical analysis tools...")
        self.clinical_analyzer = ClinicalAnalyzer()
        self.drug_database = DrugDatabaseClient()
        self.literature_searcher = LiteratureSearcher()
        
        # State
        self.running = True
        self.listening = False
        
        print("\n✅ JARVIS-MED initialized successfully!")
        print("-"*70)
    
    def speak(self, text):
        """Speak text output"""
        self.voice_engine.speak(text)
    
    def listen(self):
        """Listen for voice command"""
        return self.voice_engine.listen()
    
    def process_command(self, command):
        """Process user command"""
        if not command:
            return
        
        print(f"\n💬 You: {command}")
        
        # Handle command
        response = self.command_handler.handle(command)
        
        if response:
            print(f"🤖 JARVIS: {response}")
            self.speak(response)
    
    def run_voice_mode(self):
        """Run in continuous voice listening mode"""
        print("\n🎤 Voice Mode Active")
        print("Say 'Hey JARVIS' or 'JARVIS' to activate")
        print("Say 'exit', 'quit', or 'goodbye' to stop")
        print("-"*70)
        
        self.speak("JARVIS MED ready for medical research assistance")
        
        while self.running:
            try:
                # Listen for wake word
                command = self.listen()
                
                if command:
                    command_lower = command.lower()
                    
                    # Check for exit commands
                    if any(word in command_lower for word in ['exit', 'quit', 'goodbye', 'stop']):
                        self.speak("Shutting down JARVIS MED. Goodbye!")
                        self.running = False
                        break
                    
                    # Process command
                    self.process_command(command)
                
            except KeyboardInterrupt:
                print("\n\n⚠️ Interrupted by user")
                self.speak("Shutting down")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                self.speak("Sorry, I encountered an error")
    
    def run_text_mode(self):
        """Run in text input mode"""
        print("\n⌨️ Text Mode Active")
        print("Type your commands (or 'exit' to quit)")
        print("-"*70)
        
        while self.running:
            try:
                command = input("\n💬 You: ").strip()
                
                if not command:
                    continue
                
                if command.lower() in ['exit', 'quit', 'goodbye']:
                    print("👋 Goodbye!")
                    break
                
                # Process command
                response = self.command_handler.handle(command)
                
                if response:
                    print(f"🤖 JARVIS: {response}")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
    
    def show_menu(self):
        """Show startup menu"""
        print("\n" + "="*70)
        print("🏥 JARVIS-MED - Medical Research Assistant")
        print("="*70)
        print("\n📋 Select Mode:")
        print("  1. Voice Mode (Recommended)")
        print("  2. Text Mode")
        print("  3. Show Features")
        print("  4. Exit")
        print("-"*70)
        
        choice = input("\nEnter choice (1-4): ").strip()
        return choice
    
    def show_features(self):
        """Display JARVIS-MED features"""
        print("\n" + "="*70)
        print("🌟 JARVIS-MED Features")
        print("="*70)
        
        features = """
🧬 MEDICAL DATA ANALYSIS:
   • Analyze clinical trial datasets
   • Statistical analysis (t-tests, ANOVA, survival curves)
   • Patient stratification
   • Adverse event detection

💊 DRUG DISCOVERY:
   • Molecular property calculations
   • Drug-drug interaction checks
   • QSAR model generation
   • Compound database searches

📚 LITERATURE RESEARCH:
   • PubMed paper search
   • Research summarization
   • Citation analysis
   • Trend identification

🔬 CODE GENERATION:
   • Python scripts for data analysis
   • Statistical test automation
   • Visualization creation
   • Report generation

📊 PRESENTATIONS:
   • Auto-generate research slides
   • Create charts and graphs
   • Export to PowerPoint
   • Professional formatting

🎤 VOICE COMMANDS:
   • "Analyze clinical trial data"
   • "Search PubMed for cancer research"
   • "Generate QSAR model code"
   • "Create presentation on findings"
   • "Check drug interactions for aspirin"
        """
        
        print(features)
        print("="*70)
        input("\nPress Enter to continue...")

def main():
    """Main entry point"""
    try:
        # Create JARVIS-MED instance
        jarvis = JarvisMed()
        
        # Main loop
        while True:
            choice = jarvis.show_menu()
            
            if choice == '1':
                jarvis.run_voice_mode()
                break
            elif choice == '2':
                jarvis.run_text_mode()
                break
            elif choice == '3':
                jarvis.show_features()
            elif choice == '4':
                print("\n👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please select 1-4.")
        
        print("\n" + "="*70)
        print("Thank you for using JARVIS-MED!")
        print("Submission for NEST 2.0 - Novartis Innovation Challenge")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Fatal Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
