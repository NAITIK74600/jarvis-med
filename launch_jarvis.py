"""
🏥 JARVIS-MED - Simple Launcher
Quick and reliable way to start JARVIS-MED
"""

import sys
import os

print("\n" + "="*70)
print("🏥 JARVIS-MED v2.0 - Medical AI Assistant")
print("="*70 + "\n")

print("Choose how to launch JARVIS-MED:\n")
print("1. Enhanced UI (Full Featured Interface)")
print("2. Original Desktop UI (Simple Chat)")
print("3. Command Line (Text-based)")
print("4. Run Feature Tests")
print("5. Run Interactive Demo")
print("6. Exit")

choice = input("\nEnter your choice (1-6): ").strip()

if choice == "1":
    print("\n🚀 Launching Enhanced UI...")
    os.system("python jarvis_enhanced_ui.py")
    
elif choice == "2":
    print("\n🚀 Launching Original UI...")
    os.system("python jarvis_desktop_ui.py")
    
elif choice == "3":
    print("\n🚀 Launching Command Line...")
    os.system("python main.py")
    
elif choice == "4":
    print("\n🧪 Running Feature Tests...")
    os.system("python test_new_features.py")
    
elif choice == "5":
    print("\n🎬 Running Interactive Demo...")
    os.system("python demo_new_features.py")
    
elif choice == "6":
    print("\n👋 Goodbye!")
    sys.exit(0)
    
else:
    print("\n❌ Invalid choice. Please run again and select 1-6.")
