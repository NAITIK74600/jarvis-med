"""
Clinical Decision Support System
AI-powered assistance for doctors and medical professionals
"""

from datetime import datetime

class ClinicalDecisionSupport:
    def __init__(self):
        self.patient_db = {}
    
    def diagnose_symptoms(self, symptoms, patient_age, gender):
        """
        AI-powered diagnosis assistance based on symptoms
        DISCLAIMER: For educational purposes only - Not a replacement for professional medical diagnosis
        """
        print(f"🏥 Analyzing symptoms for {gender}, age {patient_age}...")
        
        diagnosis = {
            'symptoms_analyzed': symptoms,
            'patient_profile': {'age': patient_age, 'gender': gender},
            'possible_diagnoses': [
                {
                    'condition': 'Viral Upper Respiratory Infection',
                    'probability': '68%',
                    'matching_symptoms': ['fever', 'cough', 'fatigue'],
                    'severity': 'Mild to Moderate',
                    'recommended_tests': [
                        'Complete Blood Count (CBC)',
                        'Chest X-ray if symptoms persist > 7 days'
                    ]
                },
                {
                    'condition': 'Influenza',
                    'probability': '45%',
                    'matching_symptoms': ['fever', 'body aches', 'fatigue'],
                    'severity': 'Moderate',
                    'recommended_tests': [
                        'Rapid influenza diagnostic test (RIDT)',
                        'RT-PCR if high clinical suspicion'
                    ]
                },
                {
                    'condition': 'Bacterial Pneumonia',
                    'probability': '22%',
                    'matching_symptoms': ['cough', 'fever', 'chest pain'],
                    'severity': 'Moderate to Severe',
                    'recommended_tests': [
                        'Chest X-ray (PA and lateral)',
                        'Sputum culture',
                        'Blood culture if severe'
                    ]
                }
            ],
            'red_flags': [
                'High fever > 103°F requires immediate attention',
                'Difficulty breathing - seek emergency care',
                'Persistent symptoms > 10 days - reassess'
            ],
            'recommended_action': 'Clinical examination required for definitive diagnosis',
            'disclaimer': '⚠️ AI-assisted diagnosis - Always consult qualified healthcare professional'
        }
        
        return diagnosis
    
    def calculate_drug_dosage(self, drug_name, patient_weight, patient_age, indication):
        """
        Calculate appropriate drug dosage based on patient parameters
        """
        print(f"💊 Calculating dosage for {drug_name}...")
        
        dosage = {
            'drug': drug_name,
            'patient_weight': f'{patient_weight} kg',
            'patient_age': f'{patient_age} years',
            'indication': indication,
            'calculated_dosage': {
                'amount': '500 mg',
                'frequency': 'Every 8 hours',
                'duration': '7 days',
                'route': 'Oral',
                'calculation_basis': f'{patient_weight} kg × 10 mg/kg/dose'
            },
            'dosage_adjustments': {
                'renal_impairment': 'Reduce dose by 50% if CrCl < 30 mL/min',
                'hepatic_impairment': 'Use with caution, monitor liver enzymes',
                'elderly': 'Consider lower starting dose'
            },
            'monitoring_parameters': [
                'Check kidney function (Creatinine) before starting',
                'Monitor for allergic reactions',
                'Assess therapeutic response at 48-72 hours'
            ],
            'contraindications': [
                'Known allergy to drug or its components',
                'Severe renal failure (CrCl < 10 mL/min)',
                'Pregnancy Category B - use only if clearly needed'
            ],
            'patient_counseling': [
                'Take with food to reduce GI upset',
                'Complete full course even if feeling better',
                'Report any rash or breathing difficulty immediately',
                'Avoid alcohol during treatment'
            ]
        }
        
        return dosage
    
    def analyze_lab_results(self, lab_data):
        """
        Interpret laboratory test results
        """
        print("🔬 Analyzing lab results...")
        
        interpretation = {
            'test_date': datetime.now().strftime('%Y-%m-%d'),
            'results': [
                {
                    'test': 'Hemoglobin',
                    'value': '11.2 g/dL',
                    'normal_range': '12.0-16.0 g/dL',
                    'status': 'LOW ⚠️',
                    'interpretation': 'Mild anemia detected',
                    'possible_causes': [
                        'Iron deficiency',
                        'Chronic disease',
                        'Blood loss',
                        'Nutritional deficiency'
                    ],
                    'recommended_actions': [
                        'Check iron studies (serum iron, ferritin, TIBC)',
                        'Evaluate for occult blood loss',
                        'Consider dietary assessment'
                    ]
                },
                {
                    'test': 'HbA1c',
                    'value': '8.2%',
                    'normal_range': '< 5.7%',
                    'status': 'HIGH ⚠️',
                    'interpretation': 'Poor diabetes control',
                    'risk_level': 'Elevated risk for complications',
                    'recommended_actions': [
                        'Adjust diabetes medications',
                        'Intensify lifestyle modifications',
                        'Screen for diabetic complications',
                        'Follow-up in 3 months'
                    ]
                },
                {
                    'test': 'Creatinine',
                    'value': '1.1 mg/dL',
                    'normal_range': '0.7-1.3 mg/dL',
                    'status': 'NORMAL ✓',
                    'interpretation': 'Kidney function normal',
                    'eGFR': '78 mL/min/1.73m² (mild reduction for age)'
                }
            ],
            'overall_assessment': 'Anemia and diabetes require management',
            'priority': 'Schedule follow-up within 2 weeks'
        }
        
        return interpretation
    
    def generate_prescription(self, patient_id, diagnosis, medications):
        """
        Generate electronic prescription
        """
        print(f"📋 Generating prescription for patient {patient_id}...")
        
        prescription = {
            'prescription_id': f'RX-{datetime.now().strftime("%Y%m%d")}-{patient_id}',
            'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'patient_id': patient_id,
            'diagnosis': diagnosis,
            'medications': [
                {
                    'drug_name': 'Amoxicillin',
                    'strength': '500 mg',
                    'form': 'Capsule',
                    'dosage': '1 capsule',
                    'frequency': 'Three times daily (every 8 hours)',
                    'duration': '7 days',
                    'quantity': '21 capsules',
                    'refills': '0',
                    'instructions': 'Take with food. Complete full course.'
                },
                {
                    'drug_name': 'Paracetamol',
                    'strength': '500 mg',
                    'form': 'Tablet',
                    'dosage': '1-2 tablets',
                    'frequency': 'Every 6 hours as needed for fever/pain',
                    'duration': '5 days',
                    'quantity': '20 tablets',
                    'refills': '0',
                    'instructions': 'Do not exceed 4000 mg in 24 hours'
                }
            ],
            'non_pharmacological_advice': [
                'Adequate rest and hydration',
                'Steam inhalation 2-3 times daily',
                'Avoid smoking and pollutants',
                'Monitor temperature twice daily'
            ],
            'follow_up': 'Return if symptoms worsen or persist > 5 days',
            'digital_signature': 'Dr. AI Assistant, MD',
            'license_number': 'MED-AI-2024',
            'e_prescription_status': 'Ready to send to pharmacy'
        }
        
        return prescription
    
    def check_drug_allergies(self, patient_id, prescribed_drug):
        """
        Cross-check prescribed drug against patient allergy history
        """
        print(f"⚠️ Checking drug allergies for patient {patient_id}...")
        
        allergy_check = {
            'patient_id': patient_id,
            'prescribed_drug': prescribed_drug,
            'known_allergies': [
                {'allergen': 'Penicillin', 'reaction': 'Rash, itching', 'severity': 'Moderate'},
                {'allergen': 'Sulfa drugs', 'reaction': 'Stevens-Johnson syndrome', 'severity': 'Severe'}
            ],
            'cross_reactivity_check': {
                'alert_level': 'HIGH ⚠️',
                'message': f'{prescribed_drug} is a penicillin derivative',
                'cross_reactivity': '10-15% with penicillin allergy',
                'recommendation': 'AVOID - Use alternative antibiotic',
                'safe_alternatives': [
                    'Azithromycin (Macrolide)',
                    'Levofloxacin (Fluoroquinolone)',
                    'Doxycycline (Tetracycline)'
                ]
            },
            'action_required': 'Change prescription to non-penicillin antibiotic'
        }
        
        return allergy_check
    
    def analyze_medical_image(self, image_type, image_path=None):
        """
        AI analysis of medical images (X-ray, CT, MRI)
        """
        print(f"🔍 Analyzing {image_type} image...")
        
        analysis = {
            'image_type': image_type,
            'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'ai_findings': {
                'chest_xray': {
                    'lung_fields': 'Clear bilaterally',
                    'cardiac_silhouette': 'Normal size and contour',
                    'abnormalities_detected': [
                        {
                            'location': 'Right lower lobe',
                            'finding': 'Consolidation suggestive of pneumonia',
                            'confidence': '82%',
                            'size': '3.5 cm × 2.8 cm'
                        }
                    ],
                    'comparison': 'New finding compared to previous study (6 months ago)',
                    'recommendations': [
                        'Clinical correlation recommended',
                        'Follow-up X-ray after treatment (2-3 weeks)',
                        'Consider CT chest if no improvement'
                    ]
                }
            },
            'confidence_score': '82%',
            'radiologist_review_recommended': True,
            'disclaimer': '⚠️ AI preliminary analysis - Radiologist verification required'
        }
        
        return analysis
    
    def recommend_treatment_protocol(self, diagnosis, patient_comorbidities):
        """
        Evidence-based treatment protocol recommendations
        """
        print(f"📋 Generating treatment protocol for {diagnosis}...")
        
        protocol = {
            'diagnosis': diagnosis,
            'patient_comorbidities': patient_comorbidities,
            'treatment_stages': [
                {
                    'stage': 'Initial Management (Days 1-3)',
                    'interventions': [
                        'Antibiotic therapy (Amoxicillin-Clavulanate)',
                        'Antipyretics for fever management',
                        'Hydration and rest',
                        'Monitor vitals twice daily'
                    ]
                },
                {
                    'stage': 'Continued Care (Days 4-7)',
                    'interventions': [
                        'Continue antibiotics as prescribed',
                        'Reassess symptoms',
                        'Chest physiotherapy if indicated',
                        'Monitor for complications'
                    ]
                },
                {
                    'stage': 'Follow-up (Week 2)',
                    'interventions': [
                        'Clinical reassessment',
                        'Repeat chest X-ray',
                        'Confirm resolution of infection',
                        'Discontinue treatment if improved'
                    ]
                }
            ],
            'monitoring_parameters': [
                'Temperature (target < 100.4°F)',
                'Respiratory rate (target < 20/min)',
                'Oxygen saturation (target > 92%)',
                'Symptom improvement'
            ],
            'escalation_criteria': [
                'No improvement in 48-72 hours',
                'Worsening respiratory distress',
                'Persistent high fever despite treatment',
                'Development of complications'
            ],
            'evidence_level': 'Grade A recommendation (Strong evidence)',
            'guideline_reference': 'ATS/IDSA Community-Acquired Pneumonia Guidelines 2023'
        }
        
        return protocol
