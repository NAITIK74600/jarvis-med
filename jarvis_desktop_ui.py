"""
JARVIS-MED Desktop UI - Simple Tkinter Interface
No additional dependencies required - uses built-in tkinter
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from datetime import datetime
import sys
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

# Import JARVIS modules
try:
    from core.command_handler import CommandHandler
    from core.ai_engine import MedicalAIEngine
    MODULES_AVAILABLE = True
except Exception as e:
    print(f"Warning: Some modules couldn't load: {e}")
    MODULES_AVAILABLE = False

class JarvisDesktopUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🏥 JARVIS-MED - AI Medical Research Assistant")
        self.root.geometry("1200x800")
        
        # Initialize JARVIS
        if MODULES_AVAILABLE:
            try:
                self.ai_engine = MedicalAIEngine()
                
                class MockJarvis:
                    def __init__(self, ai):
                        self.ai_engine = ai
                
                self.jarvis = MockJarvis(self.ai_engine)
                self.command_handler = CommandHandler(self.jarvis)
                self.jarvis_ready = True
            except Exception as e:
                self.jarvis_ready = False
                print(f"JARVIS initialization warning: {e}")
        else:
            self.jarvis_ready = False
        
        # Setup UI
        self.setup_ui()
        
        # Welcome message
        self.add_message("JARVIS", "Hello! I'm JARVIS-MED, your AI medical research assistant. How can I help you today?")
    
    def setup_ui(self):
        """Setup the user interface"""
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Header
        header = tk.Frame(self.root, bg="#2C3E50", height=80)
        header.pack(fill=tk.X)
        
        title = tk.Label(
            header,
            text="🏥 JARVIS-MED",
            font=("Arial", 24, "bold"),
            bg="#2C3E50",
            fg="white"
        )
        title.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Chat
        left_panel = tk.Frame(main_container)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Chat history
        chat_label = tk.Label(left_panel, text="💬 Conversation", font=("Arial", 12, "bold"))
        chat_label.pack(pady=5)
        
        self.chat_display = scrolledtext.ScrolledText(
            left_panel,
            wrap=tk.WORD,
            font=("Arial", 10),
            bg="#ECF0F1",
            relief=tk.FLAT
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, pady=5)
        self.chat_display.config(state=tk.DISABLED)
        
        # Configure tags for formatting
        self.chat_display.tag_config("user", foreground="#2980B9", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("jarvis", foreground="#27AE60", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("timestamp", foreground="#7F8C8D", font=("Arial", 8))
        
        # Input area
        input_frame = tk.Frame(left_panel)
        input_frame.pack(fill=tk.X, pady=5)
        
        self.input_field = tk.Entry(
            input_frame,
            font=("Arial", 11),
            relief=tk.FLAT,
            bg="white"
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5), ipady=8)
        self.input_field.bind("<Return>", lambda e: self.send_message())
        
        send_btn = tk.Button(
            input_frame,
            text="Send 📤",
            command=self.send_message,
            bg="#3498DB",
            fg="white",
            font=("Arial", 10, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8
        )
        send_btn.pack(side=tk.RIGHT)
        
        # Right panel - Quick Actions
        right_panel = tk.Frame(main_container, width=300)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        
        quick_label = tk.Label(right_panel, text="⚡ Quick Actions", font=("Arial", 12, "bold"))
        quick_label.pack(pady=5)
        
        # Quick action buttons
        actions = [
            ("🏥 Analyze Clinical Data", "analyze clinical trial data"),
            ("💊 Drug Interactions", "check drug interaction aspirin and warfarin"),
            ("📚 Search PubMed", "search pubmed for cancer immunotherapy"),
            ("🌤️ Weather", "what's the weather?"),
            ("📰 Medical News", "get medical news"),
            ("🕐 Current Time", "what time is it?"),
            ("🧮 Calculator", "calculate 125 * 3.5"),
            ("💡 Help", "help"),
        ]
        
        for label, command in actions:
            btn = tk.Button(
                right_panel,
                text=label,
                command=lambda cmd=command: self.quick_action(cmd),
                bg="#ECF0F1",
                relief=tk.FLAT,
                cursor="hand2",
                font=("Arial", 9),
                anchor="w",
                padx=10,
                pady=8
            )
            btn.pack(fill=tk.X, pady=2)
        
        # Status bar
        status_bar = tk.Frame(self.root, bg="#34495E", height=30)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        status_text = "Ready" if self.jarvis_ready else "API Key Required - Add to .env file"
        self.status_label = tk.Label(
            status_bar,
            text=f"Status: {status_text} | Built for NEST 2.0",
            bg="#34495E",
            fg="white",
            font=("Arial", 9)
        )
        self.status_label.pack(pady=5)
    
    def add_message(self, sender, message):
        """Add message to chat display"""
        self.chat_display.config(state=tk.NORMAL)
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Add timestamp
        self.chat_display.insert(tk.END, f"[{timestamp}] ", "timestamp")
        
        # Add sender
        tag = "user" if sender == "You" else "jarvis"
        self.chat_display.insert(tk.END, f"{sender}: ", tag)
        
        # Add message
        self.chat_display.insert(tk.END, f"{message}\n\n")
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def send_message(self):
        """Send user message"""
        message = self.input_field.get().strip()
        
        if not message:
            return
        
        # Clear input
        self.input_field.delete(0, tk.END)
        
        # Add user message
        self.add_message("You", message)
        
        # Process command
        if self.jarvis_ready:
            try:
                response = self.command_handler.handle(message)
            except Exception as e:
                response = f"Error: {str(e)}\n\nTip: Make sure GOOGLE_API_KEY is set in .env file"
        else:
            response = "JARVIS is not fully initialized. Please add GOOGLE_API_KEY to .env file and restart."
        
        # Add JARVIS response
        self.add_message("JARVIS", response)
    
    def quick_action(self, command):
        """Execute quick action"""
        self.input_field.delete(0, tk.END)
        self.input_field.insert(0, command)
        self.send_message()

def main():
    """Launch the desktop UI"""
    print("\n" + "="*70)
    print("🚀 Launching JARVIS-MED Desktop Interface")
    print("="*70)
    print("\n⚡ Starting application...")
    
    root = tk.Tk()
    app = JarvisDesktopUI(root)
    
    print("✅ Desktop UI ready!")
    print("\nWindow opened. Use the interface to interact with JARVIS.\n")
    
    root.mainloop()

if __name__ == "__main__":
    main()
