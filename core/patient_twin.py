import json
import random
from datetime import datetime
from typing import Dict, List, Optional

class PatientTwin:
    def __init__(self, patient_id: str, name: str, age: int):
        self.patient_id = patient_id
        self.profile = {
            "name": name,
            "age": age,
            "genetics": {},  # DNA markers (e.g., CYP2D6 metabolizer status)
            "conditions": [], # Chronic conditions
            "medications": [], # Current active meds
            "allergies": [],
            "vitals_baseline": {} # Normal resting heart rate, BP, etc.
        }
        self.real_time_stream = [] # Buffer for IoT device data
        self.simulation_state = "STABLE"

    def load_genetic_profile(self, markers: Dict[str, str]):
        """Ingest genetic data to personalize the twin."""
        self.profile["genetics"] = markers

    def update_vitals(self, vital_type: str, value: float):
        """Ingest real-time IoT data."""
        timestamp = datetime.now().isoformat()
        self.real_time_stream.append({
            "timestamp": timestamp,
            "type": vital_type,
            "value": value
        })
        # Keep only last 100 readings
        if len(self.real_time_stream) > 100:
            self.real_time_stream.pop(0)

    def add_condition(self, condition: str, severity: str):
        self.profile["conditions"].append({"name": condition, "severity": severity})

    def get_state_snapshot(self):
        """Returns a JSON snapshot of the twin for AI analysis."""
        return json.dumps(self.profile, indent=2)

    def simulate_metabolism(self, drug_name: str) -> str:
        """
        Simulates how this specific twin metabolizes a drug based on genetics.
        This is the 'Killer Feature' - Personalized Medicine.
        """
        genetics = self.profile.get("genetics", {})
        
        # Simulation Logic (Mocked for Hackathon Demo but structured for AI)
        if drug_name.lower() == "warfarin" and genetics.get("CYP2C9") == "Poor Metabolizer":
            return "CRITICAL WARNING: Patient has CYP2C9 variant. Standard Warfarin dose will cause TOXICITY/BLEEDING."
        
        if drug_name.lower() == "codeine" and genetics.get("CYP2D6") == "Ultra-rapid Metabolizer":
            return "DANGER: Patient converts Codeine to Morphine too rapidly. Risk of RESPIRATORY DEPRESSION."

        return "Metabolism Normal. Standard monitoring protocols apply."
