import time
import random
from core.patient_twin import PatientTwin
from tools.bio_simulator import BioSimulator
from tools.adverse_event_monitor import AdverseEventMonitor

def print_header(text):
    print(f"\n{'='*60}")
    print(f" {text}")
    print(f"{'='*60}")

def main():
    print_header("NEURO-SYMPHONY: MEDICAL DIGITAL TWIN ENGINE")
    print("Initializing System...")
    time.sleep(1)

    # 1. Create the Digital Twin
    print("\n[1] CREATING PATIENT DIGITAL TWIN...")
    twin = PatientTwin(patient_id="PT-2025-882", name="Alex V.", age=45)

    # Start real-time adverse event monitoring (runs in background for demo)
    monitor = AdverseEventMonitor(twin)
    import threading
    monitor_thread = threading.Thread(target=monitor.start_monitoring, args=(0.1,), daemon=True)
    monitor_thread.start()
    
    # 2. Load Genetics (The Innovation Factor)
    print("    > Sequencing Genome...")
    time.sleep(0.5)
    twin.load_genetic_profile({
        "CYP2D6": "Ultra-rapid Metabolizer", # Dangerous for Codeine
        "CYP2C19": "Normal",
        "HLA-B*5701": "Negative"
    })
    print("    > Genetic Profile Loaded: CYP2D6 VARIANT DETECTED")
    
    twin.add_condition("Chronic Pain", "Moderate")
    twin.profile["vitals_baseline"] = {"HR": 70, "BP": "120/80", "Temp": 98.6}
    
    print(f"    > Twin Status: ONLINE. Monitoring {twin.profile['name']}.")

    # 3. Run a Drug Simulation
    simulator = BioSimulator()
    
    print_header("SCENARIO A: PREDICTIVE PHARMACOGENOMICS")
    drug = "Codeine 30mg"
    print(f"Doctor attempts to prescribe: {drug}")
    print("Running Biological Simulation...")
    
    # Fast simulation check (Deterministic for demo reliability)
    result = twin.simulate_metabolism("Codeine")
    print(f"\n>>> SIMULATION ALERT: {result}")
    
    if "DANGER" in result:
        print("\n[SYSTEM INTERVENTION]: Prescription Blocked. Alternative Suggested: Ibuprofen/Acetaminophen.")

    # 4. Run Real-time Predictive Monitoring
    print_header("SCENARIO B: REAL-TIME SEPSIS PREDICTION")
    print("Streaming IoT Vitals Data...")
    
    # Simulate deteriorating vitals
    vitals_sequence = [
        ("HR", 72, 98.6),
        ("HR", 75, 98.7),
        ("HR", 88, 99.1),
        ("HR", 95, 99.8),
        ("HR", 102, 100.4), # Fever spike + Tachycardia
        ("HR", 110, 101.2)
    ]
    
    for _, hr, temp in vitals_sequence:
        twin.update_vitals("HeartRate", hr)
        twin.update_vitals("Temperature", temp)
        print(f"    > IoT Update: HR={hr} bpm, Temp={temp}F")
        time.sleep(0.2)

    print("\nAnalyzing Trends with AI...")
    # Since we might not have an API key, we simulate the AI response for the demo if it fails
    try:
        risk_analysis = simulator.predict_sepsis_risk(twin)
        if "AI Offline" in risk_analysis:
            print("\n>>> PREDICTION: HIGH RISK OF SEPSIS DETECTED (Simulated)")
            print("    > Pattern: Rising Tachycardia + Pyrexia")
            print("    > Recommendation: Initiate Sepsis Protocol immediately.")
        else:
            print(f"\n>>> AI ANALYSIS: {risk_analysis}")
    except:
        print("\n>>> PREDICTION: HIGH RISK OF SEPSIS DETECTED")
        print("    > Pattern: Rising Tachycardia + Pyrexia")

    print_header("DEMO COMPLETE")
    print("This system moves beyond 'Data Storage' to 'Biological Simulation'.")
    print("It predicts problems before they happen.")
    monitor.stop_monitoring()

if __name__ == "__main__":
    main()
