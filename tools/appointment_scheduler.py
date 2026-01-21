"""
📅 Medical Appointment Scheduler
Smart appointment management system for medical facilities
"""

from datetime import datetime, timedelta
from typing import Dict, List, Any
import json

class AppointmentScheduler:
    """Manage medical appointments and scheduling"""
    
    def __init__(self):
        self.appointments = {}
        self.doctors = {}
        self.appointment_types = {
            'consultation': {'duration': 30, 'color': '#3498DB'},
            'follow_up': {'duration': 20, 'color': '#2ECC71'},
            'procedure': {'duration': 60, 'color': '#E74C3C'},
            'surgery': {'duration': 120, 'color': '#9B59B6'},
            'lab_work': {'duration': 15, 'color': '#F39C12'},
            'imaging': {'duration': 45, 'color': '#1ABC9C'},
            'therapy': {'duration': 60, 'color': '#E67E22'}
        }
        
        # Initialize sample doctors
        self._initialize_doctors()
    
    def _initialize_doctors(self):
        """Initialize sample doctor schedules"""
        self.doctors = {
            'DR001': {
                'name': 'Dr. Sarah Johnson',
                'specialty': 'Cardiology',
                'available_days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
                'hours': {'start': 9, 'end': 17},
                'consultation_fee': 200
            },
            'DR002': {
                'name': 'Dr. Michael Chen',
                'specialty': 'Neurology',
                'available_days': ['Monday', 'Wednesday', 'Friday'],
                'hours': {'start': 10, 'end': 18},
                'consultation_fee': 250
            },
            'DR003': {
                'name': 'Dr. Emily Roberts',
                'specialty': 'Oncology',
                'available_days': ['Tuesday', 'Thursday', 'Friday'],
                'hours': {'start': 8, 'end': 16},
                'consultation_fee': 300
            },
            'DR004': {
                'name': 'Dr. James Wilson',
                'specialty': 'Orthopedics',
                'available_days': ['Monday', 'Tuesday', 'Thursday'],
                'hours': {'start': 9, 'end': 17},
                'consultation_fee': 220
            }
        }
    
    def book_appointment(self, patient_id: str, patient_name: str, 
                        doctor_id: str, appointment_type: str,
                        date_str: str, time_str: str, notes: str = "") -> Dict:
        """Book a new appointment"""
        
        if doctor_id not in self.doctors:
            return {'success': False, 'message': 'Doctor not found'}
        
        if appointment_type not in self.appointment_types:
            return {'success': False, 'message': 'Invalid appointment type'}
        
        # Parse date and time
        try:
            appointment_datetime = datetime.strptime(
                f"{date_str} {time_str}", "%Y-%m-%d %H:%M"
            )
        except ValueError:
            return {'success': False, 'message': 'Invalid date/time format'}
        
        # Check if time slot is available
        if not self._is_slot_available(doctor_id, appointment_datetime, appointment_type):
            return {'success': False, 'message': 'Time slot not available'}
        
        # Generate appointment ID
        appt_id = f"APT{len(self.appointments) + 1:06d}"
        
        # Create appointment
        appointment = {
            'id': appt_id,
            'patient_id': patient_id,
            'patient_name': patient_name,
            'doctor_id': doctor_id,
            'doctor_name': self.doctors[doctor_id]['name'],
            'specialty': self.doctors[doctor_id]['specialty'],
            'appointment_type': appointment_type,
            'date': date_str,
            'time': time_str,
            'datetime': appointment_datetime.isoformat(),
            'duration': self.appointment_types[appointment_type]['duration'],
            'status': 'scheduled',
            'notes': notes,
            'created_at': datetime.now().isoformat(),
            'reminder_sent': False,
            'fee': self.doctors[doctor_id]['consultation_fee']
        }
        
        self.appointments[appt_id] = appointment
        
        return {
            'success': True,
            'message': 'Appointment booked successfully',
            'appointment': appointment
        }
    
    def _is_slot_available(self, doctor_id: str, appointment_time: datetime, 
                          appointment_type: str) -> bool:
        """Check if time slot is available"""
        
        # Check doctor working hours
        doctor = self.doctors[doctor_id]
        day_name = appointment_time.strftime('%A')
        
        if day_name not in doctor['available_days']:
            return False
        
        hour = appointment_time.hour
        if hour < doctor['hours']['start'] or hour >= doctor['hours']['end']:
            return False
        
        # Check for conflicts with existing appointments
        duration = self.appointment_types[appointment_type]['duration']
        end_time = appointment_time + timedelta(minutes=duration)
        
        for appt in self.appointments.values():
            if appt['doctor_id'] == doctor_id and appt['status'] != 'cancelled':
                existing_start = datetime.fromisoformat(appt['datetime'])
                existing_end = existing_start + timedelta(minutes=appt['duration'])
                
                # Check overlap
                if (appointment_time < existing_end and end_time > existing_start):
                    return False
        
        return True
    
    def get_available_slots(self, doctor_id: str, date_str: str) -> Dict:
        """Get all available time slots for a doctor on a specific date"""
        
        if doctor_id not in self.doctors:
            return {'success': False, 'message': 'Doctor not found'}
        
        try:
            target_date = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            return {'success': False, 'message': 'Invalid date format'}
        
        doctor = self.doctors[doctor_id]
        day_name = target_date.strftime('%A')
        
        if day_name not in doctor['available_days']:
            return {
                'success': True,
                'doctor': doctor['name'],
                'date': date_str,
                'available_slots': [],
                'message': f"Doctor not available on {day_name}"
            }
        
        # Generate time slots
        available_slots = []
        start_hour = doctor['hours']['start']
        end_hour = doctor['hours']['end']
        
        for hour in range(start_hour, end_hour):
            for minute in [0, 30]:  # 30-minute intervals
                slot_time = target_date.replace(hour=hour, minute=minute)
                
                # Check if slot is available (assuming 30-min standard slot)
                if self._is_slot_available(doctor_id, slot_time, 'consultation'):
                    available_slots.append({
                        'time': slot_time.strftime('%H:%M'),
                        'datetime': slot_time.isoformat()
                    })
        
        return {
            'success': True,
            'doctor': doctor['name'],
            'specialty': doctor['specialty'],
            'date': date_str,
            'day': day_name,
            'available_slots': available_slots,
            'total_slots': len(available_slots)
        }
    
    def get_patient_appointments(self, patient_id: str) -> Dict:
        """Get all appointments for a patient"""
        
        patient_appts = [
            appt for appt in self.appointments.values()
            if appt['patient_id'] == patient_id
        ]
        
        # Sort by date/time
        patient_appts.sort(key=lambda x: x['datetime'])
        
        # Separate upcoming and past
        now = datetime.now()
        upcoming = [a for a in patient_appts 
                   if datetime.fromisoformat(a['datetime']) > now 
                   and a['status'] != 'cancelled']
        past = [a for a in patient_appts 
               if datetime.fromisoformat(a['datetime']) <= now 
               or a['status'] == 'cancelled']
        
        return {
            'success': True,
            'patient_id': patient_id,
            'total_appointments': len(patient_appts),
            'upcoming': upcoming,
            'past': past
        }
    
    def get_doctor_schedule(self, doctor_id: str, date_str: str) -> Dict:
        """Get doctor's schedule for a specific date"""
        
        if doctor_id not in self.doctors:
            return {'success': False, 'message': 'Doctor not found'}
        
        doctor = self.doctors[doctor_id]
        
        # Get appointments for this doctor on this date
        date_appointments = [
            appt for appt in self.appointments.values()
            if appt['doctor_id'] == doctor_id 
            and appt['date'] == date_str
            and appt['status'] != 'cancelled'
        ]
        
        # Sort by time
        date_appointments.sort(key=lambda x: x['time'])
        
        return {
            'success': True,
            'doctor': doctor['name'],
            'specialty': doctor['specialty'],
            'date': date_str,
            'total_appointments': len(date_appointments),
            'appointments': date_appointments,
            'working_hours': f"{doctor['hours']['start']}:00 - {doctor['hours']['end']}:00"
        }
    
    def cancel_appointment(self, appointment_id: str, reason: str = "") -> Dict:
        """Cancel an appointment"""
        
        if appointment_id not in self.appointments:
            return {'success': False, 'message': 'Appointment not found'}
        
        appointment = self.appointments[appointment_id]
        
        if appointment['status'] == 'cancelled':
            return {'success': False, 'message': 'Appointment already cancelled'}
        
        if appointment['status'] == 'completed':
            return {'success': False, 'message': 'Cannot cancel completed appointment'}
        
        appointment['status'] = 'cancelled'
        appointment['cancellation_reason'] = reason
        appointment['cancelled_at'] = datetime.now().isoformat()
        
        return {
            'success': True,
            'message': 'Appointment cancelled successfully',
            'appointment': appointment
        }
    
    def reschedule_appointment(self, appointment_id: str, 
                              new_date: str, new_time: str) -> Dict:
        """Reschedule an existing appointment"""
        
        if appointment_id not in self.appointments:
            return {'success': False, 'message': 'Appointment not found'}
        
        appointment = self.appointments[appointment_id]
        
        if appointment['status'] == 'cancelled':
            return {'success': False, 'message': 'Cannot reschedule cancelled appointment'}
        
        # Check new slot availability
        try:
            new_datetime = datetime.strptime(f"{new_date} {new_time}", "%Y-%m-%d %H:%M")
        except ValueError:
            return {'success': False, 'message': 'Invalid date/time format'}
        
        # Temporarily remove current appointment to check availability
        old_status = appointment['status']
        appointment['status'] = 'rescheduling'
        
        is_available = self._is_slot_available(
            appointment['doctor_id'], 
            new_datetime, 
            appointment['appointment_type']
        )
        
        if not is_available:
            appointment['status'] = old_status
            return {'success': False, 'message': 'New time slot not available'}
        
        # Update appointment
        appointment['date'] = new_date
        appointment['time'] = new_time
        appointment['datetime'] = new_datetime.isoformat()
        appointment['status'] = 'scheduled'
        appointment['rescheduled_at'] = datetime.now().isoformat()
        
        return {
            'success': True,
            'message': 'Appointment rescheduled successfully',
            'appointment': appointment
        }
    
    def mark_completed(self, appointment_id: str, notes: str = "") -> Dict:
        """Mark appointment as completed"""
        
        if appointment_id not in self.appointments:
            return {'success': False, 'message': 'Appointment not found'}
        
        appointment = self.appointments[appointment_id]
        
        appointment['status'] = 'completed'
        appointment['completed_at'] = datetime.now().isoformat()
        appointment['completion_notes'] = notes
        
        return {
            'success': True,
            'message': 'Appointment marked as completed',
            'appointment': appointment
        }
    
    def send_reminder(self, appointment_id: str) -> Dict:
        """Send appointment reminder"""
        
        if appointment_id not in self.appointments:
            return {'success': False, 'message': 'Appointment not found'}
        
        appointment = self.appointments[appointment_id]
        
        if appointment['status'] != 'scheduled':
            return {'success': False, 'message': 'Can only send reminders for scheduled appointments'}
        
        appointment['reminder_sent'] = True
        appointment['reminder_sent_at'] = datetime.now().isoformat()
        
        reminder_message = f"""
Appointment Reminder
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Dear {appointment['patient_name']},

This is a reminder for your upcoming appointment:

Doctor: {appointment['doctor_name']}
Specialty: {appointment['specialty']}
Type: {appointment['appointment_type'].replace('_', ' ').title()}
Date: {appointment['date']}
Time: {appointment['time']}
Duration: {appointment['duration']} minutes

Location: Medical Center - {appointment['specialty']} Department

Please arrive 15 minutes early for check-in.

If you need to reschedule or cancel, please contact us at least
24 hours in advance.

Thank you,
Medical Appointment System
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        return {
            'success': True,
            'message': 'Reminder sent successfully',
            'reminder_text': reminder_message
        }
    
    def get_calendar_view(self, date_str: str, view_type: str = 'day') -> Dict:
        """Get calendar view of appointments"""
        
        try:
            target_date = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            return {'success': False, 'message': 'Invalid date format'}
        
        if view_type == 'day':
            appointments = [
                appt for appt in self.appointments.values()
                if appt['date'] == date_str and appt['status'] != 'cancelled'
            ]
        elif view_type == 'week':
            week_start = target_date - timedelta(days=target_date.weekday())
            week_end = week_start + timedelta(days=7)
            
            appointments = [
                appt for appt in self.appointments.values()
                if week_start <= datetime.fromisoformat(appt['datetime']) < week_end
                and appt['status'] != 'cancelled'
            ]
        elif view_type == 'month':
            month_start = target_date.replace(day=1)
            next_month = month_start.replace(day=28) + timedelta(days=4)
            month_end = next_month.replace(day=1)
            
            appointments = [
                appt for appt in self.appointments.values()
                if month_start <= datetime.fromisoformat(appt['datetime']) < month_end
                and appt['status'] != 'cancelled'
            ]
        else:
            return {'success': False, 'message': 'Invalid view type'}
        
        # Sort appointments
        appointments.sort(key=lambda x: x['datetime'])
        
        return {
            'success': True,
            'view_type': view_type,
            'target_date': date_str,
            'total_appointments': len(appointments),
            'appointments': appointments
        }
    
    def get_statistics(self) -> Dict:
        """Get appointment statistics"""
        
        total = len(self.appointments)
        scheduled = sum(1 for a in self.appointments.values() if a['status'] == 'scheduled')
        completed = sum(1 for a in self.appointments.values() if a['status'] == 'completed')
        cancelled = sum(1 for a in self.appointments.values() if a['status'] == 'cancelled')
        
        # Appointments by type
        by_type = {}
        for appt in self.appointments.values():
            appt_type = appt['appointment_type']
            by_type[appt_type] = by_type.get(appt_type, 0) + 1
        
        # Appointments by doctor
        by_doctor = {}
        for appt in self.appointments.values():
            doctor = appt['doctor_name']
            by_doctor[doctor] = by_doctor.get(doctor, 0) + 1
        
        return {
            'success': True,
            'total_appointments': total,
            'scheduled': scheduled,
            'completed': completed,
            'cancelled': cancelled,
            'by_type': by_type,
            'by_doctor': by_doctor,
            'total_doctors': len(self.doctors)
        }
    
    def list_all_doctors(self) -> Dict:
        """List all available doctors"""
        
        doctors_list = []
        for doc_id, doc_info in self.doctors.items():
            doctors_list.append({
                'id': doc_id,
                'name': doc_info['name'],
                'specialty': doc_info['specialty'],
                'available_days': ', '.join(doc_info['available_days']),
                'hours': f"{doc_info['hours']['start']}:00 - {doc_info['hours']['end']}:00",
                'fee': f"${doc_info['consultation_fee']}"
            })
        
        return {
            'success': True,
            'total_doctors': len(doctors_list),
            'doctors': doctors_list
        }
