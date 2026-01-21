"""
🏥 Patient Monitoring Dashboard
Advanced real-time patient monitoring system with vital signs tracking
"""

import json
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any

class PatientMonitoringDashboard:
    """Advanced patient monitoring dashboard for real-time health tracking"""
    
    def __init__(self):
        self.patients = {}
        self.alerts = []
        
    def add_patient(self, patient_id: str, name: str, age: int, condition: str) -> Dict:
        """Add a new patient to monitoring system"""
        patient = {
            'id': patient_id,
            'name': name,
            'age': age,
            'condition': condition,
            'admitted': datetime.now().isoformat(),
            'vitals': self._initialize_vitals(),
            'medications': [],
            'notes': [],
            'status': 'stable'
        }
        
        self.patients[patient_id] = patient
        return {
            'success': True,
            'message': f'Patient {name} added to monitoring system',
            'patient': patient
        }
    
    def _initialize_vitals(self) -> Dict:
        """Initialize normal vital signs"""
        return {
            'heart_rate': 75,
            'blood_pressure': {'systolic': 120, 'diastolic': 80},
            'temperature': 98.6,
            'respiratory_rate': 16,
            'oxygen_saturation': 98,
            'last_updated': datetime.now().isoformat()
        }
    
    def update_vitals(self, patient_id: str, vitals: Dict) -> Dict:
        """Update patient vital signs"""
        if patient_id not in self.patients:
            return {'success': False, 'message': 'Patient not found'}
        
        patient = self.patients[patient_id]
        patient['vitals'].update(vitals)
        patient['vitals']['last_updated'] = datetime.now().isoformat()
        
        # Check for critical values
        alerts = self._check_vital_alerts(patient_id, vitals)
        
        return {
            'success': True,
            'message': 'Vitals updated successfully',
            'vitals': patient['vitals'],
            'alerts': alerts
        }
    
    def _check_vital_alerts(self, patient_id: str, vitals: Dict) -> List[Dict]:
        """Check for critical vital sign values"""
        alerts = []
        patient = self.patients[patient_id]
        
        # Heart rate alerts
        if 'heart_rate' in vitals:
            hr = vitals['heart_rate']
            if hr < 60:
                alerts.append({
                    'type': 'CRITICAL',
                    'patient': patient['name'],
                    'vital': 'Heart Rate',
                    'value': hr,
                    'message': 'Bradycardia detected - Heart rate below 60 bpm',
                    'timestamp': datetime.now().isoformat()
                })
            elif hr > 100:
                alerts.append({
                    'type': 'WARNING',
                    'patient': patient['name'],
                    'vital': 'Heart Rate',
                    'value': hr,
                    'message': 'Tachycardia detected - Heart rate above 100 bpm',
                    'timestamp': datetime.now().isoformat()
                })
        
        # Oxygen saturation alerts
        if 'oxygen_saturation' in vitals:
            o2 = vitals['oxygen_saturation']
            if o2 < 90:
                alerts.append({
                    'type': 'CRITICAL',
                    'patient': patient['name'],
                    'vital': 'Oxygen Saturation',
                    'value': o2,
                    'message': 'Critical hypoxia - O2 saturation below 90%',
                    'timestamp': datetime.now().isoformat()
                })
            elif o2 < 95:
                alerts.append({
                    'type': 'WARNING',
                    'patient': patient['name'],
                    'vital': 'Oxygen Saturation',
                    'value': o2,
                    'message': 'Low oxygen saturation - Monitor closely',
                    'timestamp': datetime.now().isoformat()
                })
        
        # Blood pressure alerts
        if 'blood_pressure' in vitals:
            bp = vitals['blood_pressure']
            if bp.get('systolic', 0) > 140 or bp.get('diastolic', 0) > 90:
                alerts.append({
                    'type': 'WARNING',
                    'patient': patient['name'],
                    'vital': 'Blood Pressure',
                    'value': f"{bp['systolic']}/{bp['diastolic']}",
                    'message': 'Hypertension detected',
                    'timestamp': datetime.now().isoformat()
                })
        
        self.alerts.extend(alerts)
        return alerts
    
    def get_patient_summary(self, patient_id: str) -> Dict:
        """Get comprehensive patient summary"""
        if patient_id not in self.patients:
            return {'success': False, 'message': 'Patient not found'}
        
        patient = self.patients[patient_id]
        
        return {
            'success': True,
            'patient': {
                'id': patient['id'],
                'name': patient['name'],
                'age': patient['age'],
                'condition': patient['condition'],
                'status': patient['status'],
                'admitted': patient['admitted'],
                'current_vitals': patient['vitals'],
                'medications': patient['medications'],
                'recent_notes': patient['notes'][-5:] if patient['notes'] else []
            }
        }
    
    def generate_vitals_trend(self, patient_id: str, hours: int = 24) -> Dict:
        """Generate simulated vital signs trend data"""
        if patient_id not in self.patients:
            return {'success': False, 'message': 'Patient not found'}
        
        patient = self.patients[patient_id]
        current_vitals = patient['vitals']
        
        # Generate hourly data points
        data_points = []
        base_time = datetime.now() - timedelta(hours=hours)
        
        for i in range(hours):
            timestamp = base_time + timedelta(hours=i)
            
            # Simulate realistic variations
            data_points.append({
                'timestamp': timestamp.strftime('%H:%M'),
                'heart_rate': current_vitals['heart_rate'] + random.randint(-10, 10),
                'blood_pressure': {
                    'systolic': current_vitals['blood_pressure']['systolic'] + random.randint(-5, 5),
                    'diastolic': current_vitals['blood_pressure']['diastolic'] + random.randint(-3, 3)
                },
                'temperature': round(current_vitals['temperature'] + random.uniform(-0.5, 0.5), 1),
                'oxygen_saturation': min(100, current_vitals['oxygen_saturation'] + random.randint(-2, 2))
            })
        
        return {
            'success': True,
            'patient': patient['name'],
            'period': f'Last {hours} hours',
            'data': data_points
        }
    
    def add_medication(self, patient_id: str, medication: str, dosage: str, frequency: str) -> Dict:
        """Add medication to patient record"""
        if patient_id not in self.patients:
            return {'success': False, 'message': 'Patient not found'}
        
        med_record = {
            'medication': medication,
            'dosage': dosage,
            'frequency': frequency,
            'started': datetime.now().isoformat(),
            'status': 'active'
        }
        
        self.patients[patient_id]['medications'].append(med_record)
        
        return {
            'success': True,
            'message': f'Medication {medication} added to patient record',
            'medication': med_record
        }
    
    def add_note(self, patient_id: str, note: str, author: str = 'System') -> Dict:
        """Add clinical note to patient record"""
        if patient_id not in self.patients:
            return {'success': False, 'message': 'Patient not found'}
        
        note_record = {
            'note': note,
            'author': author,
            'timestamp': datetime.now().isoformat()
        }
        
        self.patients[patient_id]['notes'].append(note_record)
        
        return {
            'success': True,
            'message': 'Note added to patient record',
            'note': note_record
        }
    
    def get_all_patients(self) -> Dict:
        """Get list of all monitored patients"""
        patient_list = []
        
        for pid, patient in self.patients.items():
            patient_list.append({
                'id': patient['id'],
                'name': patient['name'],
                'age': patient['age'],
                'condition': patient['condition'],
                'status': patient['status'],
                'heart_rate': patient['vitals']['heart_rate'],
                'oxygen_saturation': patient['vitals']['oxygen_saturation']
            })
        
        return {
            'success': True,
            'total_patients': len(patient_list),
            'patients': patient_list
        }
    
    def get_critical_alerts(self) -> Dict:
        """Get all critical alerts"""
        critical_alerts = [a for a in self.alerts if a['type'] == 'CRITICAL']
        
        return {
            'success': True,
            'total_alerts': len(self.alerts),
            'critical_alerts': len(critical_alerts),
            'alerts': self.alerts[-10:]  # Last 10 alerts
        }
    
    def simulate_emergency(self, patient_id: str, emergency_type: str) -> Dict:
        """Simulate emergency scenario for testing"""
        if patient_id not in self.patients:
            return {'success': False, 'message': 'Patient not found'}
        
        patient = self.patients[patient_id]
        
        emergency_scenarios = {
            'cardiac_arrest': {
                'heart_rate': 0,
                'blood_pressure': {'systolic': 0, 'diastolic': 0},
                'oxygen_saturation': 85
            },
            'respiratory_distress': {
                'respiratory_rate': 35,
                'oxygen_saturation': 88,
                'heart_rate': 120
            },
            'hemorrhage': {
                'blood_pressure': {'systolic': 80, 'diastolic': 50},
                'heart_rate': 130
            }
        }
        
        if emergency_type not in emergency_scenarios:
            return {'success': False, 'message': 'Unknown emergency type'}
        
        # Update vitals to emergency state
        vitals = emergency_scenarios[emergency_type]
        result = self.update_vitals(patient_id, vitals)
        
        patient['status'] = 'CRITICAL'
        
        return {
            'success': True,
            'message': f'Emergency simulation: {emergency_type}',
            'patient': patient['name'],
            'status': 'CRITICAL',
            'vitals': patient['vitals'],
            'alerts': result['alerts']
        }
