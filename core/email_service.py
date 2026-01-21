"""
Email Service - Send and manage emails through JARVIS
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from datetime import datetime

class EmailService:
    """Email management service"""
    
    def __init__(self):
        """Initialize email service"""
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.email_address = os.getenv('EMAIL_ADDRESS', '')
        self.email_password = os.getenv('EMAIL_PASSWORD', '')
        self.configured = bool(self.email_address and self.email_password)
    
    def send_email(self, to_address, subject, body, attachments=None):
        """
        Send an email
        
        Args:
            to_address: Recipient email
            subject: Email subject
            body: Email body text
            attachments: List of file paths to attach
        
        Returns:
            dict: Send status
        """
        if not self.configured:
            return {
                'success': False,
                'message': 'Email not configured. Set EMAIL_ADDRESS and EMAIL_PASSWORD environment variables.',
                'demo': f'Would send email to {to_address} with subject: {subject}'
            }
        
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.email_address
            msg['To'] = to_address
            msg['Subject'] = subject
            msg['Date'] = datetime.now().strftime('%a, %d %b %Y %H:%M:%S %z')
            
            # Add body
            msg.attach(MIMEText(body, 'plain'))
            
            # Add attachments
            if attachments:
                for filepath in attachments:
                    if os.path.exists(filepath):
                        with open(filepath, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            part.add_header('Content-Disposition',
                                          f'attachment; filename={os.path.basename(filepath)}')
                            msg.attach(part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_address, self.email_password)
                server.send_message(msg)
            
            return {
                'success': True,
                'message': f'Email sent successfully to {to_address}',
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to send email: {str(e)}',
                'demo': f'Would send email to {to_address}'
            }
    
    def check_inbox(self, max_messages=10):
        """
        Check inbox for new messages (placeholder)
        
        Args:
            max_messages: Maximum messages to retrieve
        
        Returns:
            list: Email messages
        """
        # This would require IMAP implementation
        demo_messages = [
            {
                'from': 'colleague@example.com',
                'subject': 'Research Update',
                'date': '2024-12-24 10:30',
                'unread': True
            },
            {
                'from': 'journal@medresearch.com',
                'subject': 'Paper Submission Accepted',
                'date': '2024-12-23 15:45',
                'unread': True
            },
            {
                'from': 'admin@hospital.com',
                'subject': 'Meeting Reminder',
                'date': '2024-12-23 09:00',
                'unread': False
            }
        ]
        
        return {
            'total_messages': len(demo_messages),
            'unread_count': sum(1 for m in demo_messages if m.get('unread')),
            'messages': demo_messages[:max_messages],
            'note': 'Using demo data. Implement IMAP for real inbox access.'
        }
    
    def compose_email_from_template(self, template_name, recipient, **kwargs):
        """
        Compose email from template
        
        Args:
            template_name: Name of email template
            recipient: Recipient email
            **kwargs: Template variables
        
        Returns:
            dict: Composed email ready to send
        """
        templates = {
            'meeting_invite': {
                'subject': 'Meeting Invitation: {topic}',
                'body': '''Dear Colleague,

You are invited to a meeting on {topic}.

Time: {time}
Location: {location}
Agenda: {agenda}

Please confirm your attendance.

Best regards,
JARVIS-MED'''
            },
            'research_update': {
                'subject': 'Research Update: {project}',
                'body': '''Research Update

Project: {project}
Progress: {progress}
Next Steps: {next_steps}

Detailed report attached.

Generated by JARVIS-MED'''
            }
        }
        
        template = templates.get(template_name, templates['meeting_invite'])
        
        subject = template['subject'].format(**kwargs)
        body = template['body'].format(**kwargs)
        
        return {
            'to': recipient,
            'subject': subject,
            'body': body,
            'ready_to_send': True
        }
    
    def send_research_summary(self, recipient, research_data):
        """
        Send automated research summary email
        
        Args:
            recipient: Email recipient
            research_data: Research data to summarize
        
        Returns:
            dict: Send status
        """
        subject = f"Research Summary - {datetime.now().strftime('%Y-%m-%d')}"
        
        body = f"""Research Summary Report
Generated by JARVIS-MED on {datetime.now().strftime('%Y-%m-%d %H:%M')}

Key Findings:
{research_data.get('findings', 'No findings available')}

Methodology:
{research_data.get('methodology', 'N/A')}

Conclusions:
{research_data.get('conclusions', 'N/A')}

This is an automated report generated by JARVIS-MED.
"""
        
        return self.send_email(recipient, subject, body)
