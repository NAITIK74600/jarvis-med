import sys
import os

# Add parent directory to path to import core modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.ai_engine import MedicalAIEngine
from core.patient_twin import PatientTwin

class BioSimulator:
    def __init__(self):
        self.ai = MedicalAIEngine()

    def run_interaction_simulation(self, twin: PatientTwin, proposed_treatment: str):
        """
        Uses AI to simulate the effect of a treatment on the specific Patient Twin.
        """
        snapshot = twin.get_state_snapshot()
        
        prompt = f"""
        ACT AS A SUPERCOMPUTER MEDICAL SIMULATOR.
        
        I am providing you with a "Digital Twin" of a patient. This includes their genetics, current conditions, and vitals.
        I am proposing a new treatment: {proposed_treatment}.
        
        Run a simulation of this treatment on THIS SPECIFIC PATIENT.
        
        PATIENT TWIN DATA:
        {snapshot}
        
        OUTPUT REQUIREMENT:
        1. PREDICTED OUTCOME: (Success/Failure/Adverse Event)
        2. BIOLOGICAL MECHANISM: Explain WHY based on the genetics/conditions provided.
        3. RISK SCORE: 0-100%
        4. RECOMMENDATION: Proceed or Stop?
        """
        
        # In a real hackathon demo without API key, we might need a fallback, 
        # but let's assume the AI engine handles the call or mocks it.
        try:
            analysis = self.ai.query(prompt)
            
            # Enhance Demo Experience if AI is in Demo Mode
            if "DEMO MODE" in analysis:
                if "Codeine" in proposed_treatment and "Ultra-rapid" in str(twin.profile):
                    return """
                    PREDICTED OUTCOME: ADVERSE EVENT (High Confidence)
                    BIOLOGICAL MECHANISM: Patient is a CYP2D6 Ultra-rapid Metabolizer. Codeine is a prodrug that is converted to Morphine by CYP2D6. This patient will convert it too quickly, leading to potentially fatal opioid toxicity.
                    RISK SCORE: 95%
                    RECOMMENDATION: STOP. Do not prescribe Codeine. Consider non-opioid analgesics.
                    """
                elif "Sepsis" in prompt:
                     return """
                     PREDICTED OUTCOME: SEPSIS RISK DETECTED
                     BIOLOGICAL MECHANISM: Rising Heart Rate (Tachycardia) combined with Fever (Pyrexia) indicates systemic inflammatory response.
                     RISK SCORE: 85%
                     RECOMMENDATION: Initiate Sepsis Protocol (Lactate measurement, Blood Cultures, Antibiotics).
                     """
            
            return analysis
        except Exception as e:
            return f"Simulation Error: {str(e)}. (Ensure API Key is set for AI Simulation)"

    def predict_sepsis_risk(self, twin: PatientTwin):
        """
        Analyzes the real-time vitals stream to predict sepsis before it happens.
        """
        vitals = twin.real_time_stream[-10:] # Last 10 readings
        
        # Mocking complex AI analysis for the demo structure
        # In reality, this would feed the time-series data to the LLM or a regression model
        
        prompt = f"""
        Analyze these vital signs trends for early sepsis detection:
        {vitals}
        
        Patient Baseline: {twin.profile['vitals_baseline']}
        
        Is there a trend indicating deterioration?
        """
        
        try:
            if self.ai.demo_mode:
                 return """
                     PREDICTED OUTCOME: SEPSIS RISK DETECTED
                     BIOLOGICAL MECHANISM: Rising Heart Rate (Tachycardia) combined with Fever (Pyrexia) indicates systemic inflammatory response.
                     RISK SCORE: 85%
                     RECOMMENDATION: Initiate Sepsis Protocol (Lactate measurement, Blood Cultures, Antibiotics).
                     """
            return self.ai.query(prompt)
        except:
            return "AI Offline. Unable to calculate predictive risk."
