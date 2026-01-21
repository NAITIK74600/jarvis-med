"""
🧠 AI-Powered Diagnosis Assistant
Advanced AI system for medical diagnosis support using symptom analysis
"""

from typing import List, Dict, Any
import json
from datetime import datetime

class DiagnosisAssistant:
    """AI-powered medical diagnosis assistant"""
    
    def __init__(self):
        # Common symptoms database
        self.symptom_database = {
            'fever': ['infection', 'flu', 'covid-19', 'pneumonia', 'urinary_tract_infection'],
            'cough': ['common_cold', 'bronchitis', 'pneumonia', 'asthma', 'covid-19'],
            'headache': ['tension_headache', 'migraine', 'sinusitis', 'hypertension'],
            'chest_pain': ['heart_attack', 'angina', 'pulmonary_embolism', 'pneumonia', 'gerd'],
            'shortness_of_breath': ['asthma', 'pneumonia', 'heart_failure', 'copd', 'covid-19'],
            'fatigue': ['anemia', 'depression', 'hypothyroidism', 'chronic_fatigue_syndrome'],
            'nausea': ['gastroenteritis', 'food_poisoning', 'pregnancy', 'migraine'],
            'abdominal_pain': ['appendicitis', 'gastritis', 'ibs', 'kidney_stones'],
            'dizziness': ['vertigo', 'hypotension', 'dehydration', 'anemia'],
            'rash': ['allergic_reaction', 'eczema', 'psoriasis', 'measles']
        }
        
        # Disease information database
        self.disease_database = {
            'covid-19': {
                'name': 'COVID-19',
                'common_symptoms': ['fever', 'cough', 'fatigue', 'shortness_of_breath', 'loss_of_taste'],
                'severity': 'variable',
                'contagious': True,
                'treatment': 'Rest, fluids, antiviral medications (if severe)',
                'prevention': 'Vaccination, masking, social distancing',
                'specialist': 'Infectious Disease Specialist'
            },
            'pneumonia': {
                'name': 'Pneumonia',
                'common_symptoms': ['fever', 'cough', 'chest_pain', 'shortness_of_breath'],
                'severity': 'moderate to severe',
                'contagious': True,
                'treatment': 'Antibiotics, rest, oxygen therapy if needed',
                'prevention': 'Vaccination, good hygiene',
                'specialist': 'Pulmonologist'
            },
            'heart_attack': {
                'name': 'Myocardial Infarction (Heart Attack)',
                'common_symptoms': ['chest_pain', 'shortness_of_breath', 'nausea', 'cold_sweat'],
                'severity': 'CRITICAL - Emergency',
                'contagious': False,
                'treatment': 'IMMEDIATE emergency care, angioplasty, medications',
                'prevention': 'Healthy lifestyle, blood pressure control, exercise',
                'specialist': 'Cardiologist',
                'emergency': True
            },
            'migraine': {
                'name': 'Migraine Headache',
                'common_symptoms': ['headache', 'nausea', 'sensitivity_to_light', 'visual_disturbances'],
                'severity': 'moderate',
                'contagious': False,
                'treatment': 'Pain relievers, triptans, rest in dark room',
                'prevention': 'Identify triggers, prophylactic medications',
                'specialist': 'Neurologist'
            },
            'asthma': {
                'name': 'Asthma',
                'common_symptoms': ['shortness_of_breath', 'wheezing', 'cough', 'chest_tightness'],
                'severity': 'variable',
                'contagious': False,
                'treatment': 'Inhalers (bronchodilators), corticosteroids',
                'prevention': 'Avoid triggers, maintenance medications',
                'specialist': 'Pulmonologist'
            },
            'appendicitis': {
                'name': 'Appendicitis',
                'common_symptoms': ['abdominal_pain', 'nausea', 'fever', 'loss_of_appetite'],
                'severity': 'serious - requires surgery',
                'contagious': False,
                'treatment': 'Emergency appendectomy',
                'prevention': 'None known',
                'specialist': 'Surgeon',
                'emergency': True
            }
        }
    
    def analyze_symptoms(self, symptoms: List[str], patient_info: Dict = None) -> Dict:
        """Analyze symptoms and provide diagnosis suggestions"""
        
        symptoms_lower = [s.lower().strip() for s in symptoms]
        
        # Find potential diagnoses
        potential_diagnoses = {}
        
        for symptom in symptoms_lower:
            if symptom in self.symptom_database:
                for disease in self.symptom_database[symptom]:
                    if disease not in potential_diagnoses:
                        potential_diagnoses[disease] = 0
                    potential_diagnoses[disease] += 1
        
        # Sort by symptom match count
        sorted_diagnoses = sorted(potential_diagnoses.items(), 
                                 key=lambda x: x[1], reverse=True)
        
        # Get detailed information for top matches
        detailed_diagnoses = []
        for disease, match_count in sorted_diagnoses[:5]:
            if disease in self.disease_database:
                disease_info = self.disease_database[disease].copy()
                disease_info['symptom_match_count'] = match_count
                disease_info['symptom_match_percentage'] = round(
                    (match_count / len(symptoms_lower)) * 100, 1
                )
                detailed_diagnoses.append(disease_info)
        
        # Check for emergency conditions
        emergency_conditions = [d for d in detailed_diagnoses 
                               if d.get('emergency', False)]
        
        # Risk assessment
        risk_level = self._assess_risk(symptoms_lower, emergency_conditions)
        
        return {
            'success': True,
            'symptoms_analyzed': symptoms_lower,
            'number_of_symptoms': len(symptoms_lower),
            'potential_diagnoses': detailed_diagnoses,
            'risk_level': risk_level,
            'emergency_alert': len(emergency_conditions) > 0,
            'emergency_conditions': emergency_conditions,
            'recommendations': self._generate_recommendations(
                detailed_diagnoses, risk_level, emergency_conditions
            ),
            'timestamp': datetime.now().isoformat()
        }
    
    def _assess_risk(self, symptoms: List[str], emergency_conditions: List[Dict]) -> str:
        """Assess overall risk level"""
        
        if emergency_conditions:
            return 'CRITICAL - SEEK IMMEDIATE EMERGENCY CARE'
        
        critical_symptoms = ['chest_pain', 'severe_headache', 'difficulty_breathing', 
                            'loss_of_consciousness', 'severe_bleeding']
        
        has_critical = any(s in critical_symptoms for s in symptoms)
        
        if has_critical:
            return 'HIGH - Seek immediate medical attention'
        elif len(symptoms) >= 4:
            return 'MODERATE - Schedule appointment with doctor soon'
        else:
            return 'LOW - Monitor symptoms, see doctor if worsens'
    
    def _generate_recommendations(self, diagnoses: List[Dict], risk_level: str, 
                                 emergency_conditions: List[Dict]) -> List[str]:
        """Generate medical recommendations"""
        
        recommendations = []
        
        if emergency_conditions:
            recommendations.append('🚨 CALL 911 or go to Emergency Room IMMEDIATELY')
            recommendations.append('Do not drive yourself - get emergency transport')
            return recommendations
        
        if 'CRITICAL' in risk_level or 'HIGH' in risk_level:
            recommendations.append('⚠️ Seek immediate medical attention')
            recommendations.append('Visit urgent care or emergency room')
        else:
            recommendations.append('📞 Schedule appointment with primary care physician')
        
        if diagnoses:
            specialists = set(d.get('specialist', '') for d in diagnoses if d.get('specialist'))
            if specialists:
                recommendations.append(f'Consider consulting: {", ".join(specialists)}')
        
        recommendations.append('💊 Do not self-medicate without professional advice')
        recommendations.append('📝 Keep detailed symptom diary')
        recommendations.append('🌡️ Monitor vital signs (temperature, pulse, blood pressure)')
        
        return recommendations
    
    def differential_diagnosis(self, primary_symptoms: List[str], 
                             additional_info: Dict = None) -> Dict:
        """Perform differential diagnosis analysis"""
        
        result = self.analyze_symptoms(primary_symptoms)
        
        # Create differential diagnosis table
        differential_table = []
        
        for diagnosis in result['potential_diagnoses']:
            entry = {
                'diagnosis': diagnosis['name'],
                'likelihood': self._calculate_likelihood(
                    diagnosis['symptom_match_percentage']
                ),
                'match_percentage': diagnosis['symptom_match_percentage'],
                'severity': diagnosis['severity'],
                'next_steps': self._suggest_next_steps(diagnosis),
                'tests_needed': self._suggest_tests(diagnosis['name'])
            }
            differential_table.append(entry)
        
        return {
            'success': True,
            'differential_diagnoses': differential_table,
            'most_likely': differential_table[0] if differential_table else None,
            'requires_immediate_care': result['emergency_alert'],
            'recommendations': result['recommendations']
        }
    
    def _calculate_likelihood(self, match_percentage: float) -> str:
        """Calculate likelihood based on symptom match"""
        if match_percentage >= 70:
            return 'High'
        elif match_percentage >= 40:
            return 'Moderate'
        else:
            return 'Low'
    
    def _suggest_next_steps(self, diagnosis: Dict) -> List[str]:
        """Suggest next steps for diagnosis"""
        steps = []
        
        if diagnosis.get('emergency'):
            steps.append('Immediate emergency care')
        else:
            steps.append(f'Consult {diagnosis.get("specialist", "physician")}')
            steps.append('Complete diagnostic testing')
            steps.append('Review treatment options')
        
        return steps
    
    def _suggest_tests(self, disease_name: str) -> List[str]:
        """Suggest diagnostic tests"""
        
        test_recommendations = {
            'COVID-19': ['PCR test', 'Rapid antigen test', 'Chest X-ray if severe'],
            'Pneumonia': ['Chest X-ray', 'Blood tests', 'Sputum culture'],
            'Myocardial Infarction (Heart Attack)': ['ECG', 'Troponin blood test', 'Echocardiogram'],
            'Migraine': ['Neurological exam', 'MRI (if needed)', 'CT scan (if needed)'],
            'Asthma': ['Spirometry', 'Peak flow test', 'Allergy testing'],
            'Appendicitis': ['Physical exam', 'Blood tests', 'CT scan', 'Ultrasound']
        }
        
        return test_recommendations.get(disease_name, ['Consult physician for appropriate tests'])
    
    def get_symptom_checker_questions(self, initial_symptoms: List[str]) -> Dict:
        """Generate follow-up questions based on initial symptoms"""
        
        questions = []
        
        # General questions
        questions.append({
            'question': 'When did these symptoms start?',
            'type': 'time_duration',
            'importance': 'high'
        })
        
        questions.append({
            'question': 'Rate symptom severity (1-10)',
            'type': 'scale',
            'importance': 'high'
        })
        
        # Symptom-specific questions
        if 'fever' in initial_symptoms:
            questions.append({
                'question': 'What is your current temperature?',
                'type': 'numeric',
                'importance': 'high'
            })
        
        if any(s in initial_symptoms for s in ['cough', 'shortness_of_breath']):
            questions.append({
                'question': 'Do you have any chest pain or tightness?',
                'type': 'yes_no',
                'importance': 'critical'
            })
        
        if 'chest_pain' in initial_symptoms:
            questions.append({
                'question': 'Is the pain radiating to your arm, jaw, or back?',
                'type': 'yes_no',
                'importance': 'critical'
            })
            questions.append({
                'question': 'Are you experiencing sweating or nausea?',
                'type': 'yes_no',
                'importance': 'critical'
            })
        
        questions.append({
            'question': 'Do you have any chronic medical conditions?',
            'type': 'text',
            'importance': 'medium'
        })
        
        questions.append({
            'question': 'Are you currently taking any medications?',
            'type': 'text',
            'importance': 'medium'
        })
        
        return {
            'success': True,
            'questions': questions,
            'total_questions': len(questions)
        }
    
    def generate_medical_report(self, analysis_result: Dict, patient_info: Dict = None) -> str:
        """Generate formatted medical report"""
        
        report = f"""
╔════════════════════════════════════════════════════════════════╗
║          AI-POWERED DIAGNOSIS ASSISTANT REPORT                 ║
║                    JARVIS-MED SYSTEM                           ║
╚════════════════════════════════════════════════════════════════╝

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'═' * 64}
SYMPTOMS ANALYSIS
{'═' * 64}

Reported Symptoms: {', '.join(analysis_result['symptoms_analyzed'])}
Number of Symptoms: {analysis_result['number_of_symptoms']}

Risk Assessment: {analysis_result['risk_level']}

{'═' * 64}
POTENTIAL DIAGNOSES
{'═' * 64}
"""
        
        for i, diagnosis in enumerate(analysis_result['potential_diagnoses'], 1):
            report += f"""
{i}. {diagnosis['name']}
   Match Rate: {diagnosis['symptom_match_percentage']}%
   Severity: {diagnosis['severity']}
   Contagious: {'Yes' if diagnosis['contagious'] else 'No'}
   
   Treatment: {diagnosis['treatment']}
   
   Recommended Specialist: {diagnosis['specialist']}
   
   {'─' * 60}
"""
        
        report += f"""
{'═' * 64}
RECOMMENDATIONS
{'═' * 64}

"""
        for i, rec in enumerate(analysis_result['recommendations'], 1):
            report += f"{i}. {rec}\n"
        
        if analysis_result['emergency_alert']:
            report += f"""
{'═' * 64}
⚠️  EMERGENCY ALERT  ⚠️
{'═' * 64}

THIS ANALYSIS INDICATES A POTENTIAL EMERGENCY CONDITION
SEEK IMMEDIATE MEDICAL ATTENTION
CALL 911 OR GO TO NEAREST EMERGENCY ROOM

"""
        
        report += f"""
{'═' * 64}
DISCLAIMER
{'═' * 64}

This is an AI-powered diagnostic assistance tool and should NOT replace
professional medical advice, diagnosis, or treatment. Always seek the
advice of qualified health providers with questions about your condition.

In case of emergency, call 911 immediately.

{'═' * 64}
"""
        
        return report
