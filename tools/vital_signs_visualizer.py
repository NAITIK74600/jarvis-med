"""
📊 Vital Signs Visualization Tool
Real-time visualization and charting of patient vital signs
"""

import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import io
import base64
from typing import List, Dict, Any

class VitalSignsVisualizer:
    """Visualize patient vital signs with charts and graphs"""
    
    def __init__(self):
        self.colors = {
            'heart_rate': '#E74C3C',
            'blood_pressure_sys': '#3498DB',
            'blood_pressure_dia': '#9B59B6',
            'temperature': '#F39C12',
            'oxygen': '#2ECC71',
            'respiratory': '#1ABC9C'
        }
    
    def create_vitals_chart(self, data: List[Dict], title: str = "Patient Vital Signs") -> str:
        """Create comprehensive vital signs chart"""
        
        if not data:
            return None
        
        # Create figure with subplots
        fig, axes = plt.subplots(3, 2, figsize=(15, 12))
        fig.suptitle(title, fontsize=16, fontweight='bold')
        
        # Extract time series data
        timestamps = [d['timestamp'] for d in data]
        heart_rates = [d['heart_rate'] for d in data]
        bp_systolic = [d['blood_pressure']['systolic'] for d in data]
        bp_diastolic = [d['blood_pressure']['diastolic'] for d in data]
        temperatures = [d['temperature'] for d in data]
        oxygen_sats = [d['oxygen_saturation'] for d in data]
        
        # Heart Rate
        axes[0, 0].plot(timestamps, heart_rates, color=self.colors['heart_rate'], linewidth=2, marker='o')
        axes[0, 0].set_title('Heart Rate (bpm)', fontweight='bold')
        axes[0, 0].set_ylabel('BPM')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].axhline(y=60, color='orange', linestyle='--', label='Low threshold')
        axes[0, 0].axhline(y=100, color='red', linestyle='--', label='High threshold')
        axes[0, 0].legend()
        
        # Blood Pressure
        axes[0, 1].plot(timestamps, bp_systolic, color=self.colors['blood_pressure_sys'], 
                       linewidth=2, marker='o', label='Systolic')
        axes[0, 1].plot(timestamps, bp_diastolic, color=self.colors['blood_pressure_dia'], 
                       linewidth=2, marker='s', label='Diastolic')
        axes[0, 1].set_title('Blood Pressure (mmHg)', fontweight='bold')
        axes[0, 1].set_ylabel('mmHg')
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].legend()
        
        # Temperature
        axes[1, 0].plot(timestamps, temperatures, color=self.colors['temperature'], linewidth=2, marker='o')
        axes[1, 0].set_title('Body Temperature (°F)', fontweight='bold')
        axes[1, 0].set_ylabel('°F')
        axes[1, 0].grid(True, alpha=0.3)
        axes[1, 0].axhline(y=98.6, color='green', linestyle='--', label='Normal')
        axes[1, 0].axhline(y=100.4, color='red', linestyle='--', label='Fever')
        axes[1, 0].legend()
        
        # Oxygen Saturation
        axes[1, 1].plot(timestamps, oxygen_sats, color=self.colors['oxygen'], linewidth=2, marker='o')
        axes[1, 1].set_title('Oxygen Saturation (%)', fontweight='bold')
        axes[1, 1].set_ylabel('SpO2 %')
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].axhline(y=95, color='orange', linestyle='--', label='Low threshold')
        axes[1, 1].set_ylim([85, 100])
        axes[1, 1].legend()
        
        # Vital Signs Summary (Statistical)
        axes[2, 0].axis('off')
        summary_text = f"""
        VITAL SIGNS SUMMARY
        {'='*40}
        Heart Rate:
          Average: {sum(heart_rates)/len(heart_rates):.1f} bpm
          Range: {min(heart_rates)} - {max(heart_rates)} bpm
        
        Blood Pressure:
          Avg Systolic: {sum(bp_systolic)/len(bp_systolic):.1f} mmHg
          Avg Diastolic: {sum(bp_diastolic)/len(bp_diastolic):.1f} mmHg
        
        Temperature:
          Average: {sum(temperatures)/len(temperatures):.1f} °F
          Range: {min(temperatures):.1f} - {max(temperatures):.1f} °F
        
        Oxygen Saturation:
          Average: {sum(oxygen_sats)/len(oxygen_sats):.1f} %
          Minimum: {min(oxygen_sats)} %
        """
        axes[2, 0].text(0.1, 0.5, summary_text, fontsize=10, family='monospace',
                       verticalalignment='center')
        
        # Trends Analysis
        axes[2, 1].axis('off')
        
        # Calculate trends
        hr_trend = "↑ Increasing" if heart_rates[-1] > heart_rates[0] else "↓ Decreasing"
        bp_trend = "↑ Increasing" if bp_systolic[-1] > bp_systolic[0] else "↓ Decreasing"
        temp_trend = "↑ Increasing" if temperatures[-1] > temperatures[0] else "↓ Decreasing"
        o2_trend = "↑ Increasing" if oxygen_sats[-1] > oxygen_sats[0] else "↓ Decreasing"
        
        trends_text = f"""
        TRENDS ANALYSIS
        {'='*40}
        Heart Rate: {hr_trend}
        
        Blood Pressure: {bp_trend}
        
        Temperature: {temp_trend}
        
        Oxygen Saturation: {o2_trend}
        
        Status: {'ALERT!' if min(oxygen_sats) < 90 or max(heart_rates) > 120 else 'STABLE'}
        
        Data Points: {len(data)}
        Period: {timestamps[0]} to {timestamps[-1]}
        """
        axes[2, 1].text(0.1, 0.5, trends_text, fontsize=10, family='monospace',
                       verticalalignment='center')
        
        plt.tight_layout()
        
        # Save to base64 string
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        plt.close()
        
        return image_base64
    
    def create_single_vital_chart(self, timestamps: List[str], values: List[float], 
                                  vital_name: str, unit: str, 
                                  normal_range: tuple = None) -> str:
        """Create chart for single vital sign"""
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.plot(timestamps, values, color=self.colors.get(vital_name.lower(), '#3498DB'), 
               linewidth=2, marker='o', markersize=8)
        
        ax.set_title(f'{vital_name} Over Time', fontsize=14, fontweight='bold')
        ax.set_xlabel('Time', fontsize=12)
        ax.set_ylabel(f'{vital_name} ({unit})', fontsize=12)
        ax.grid(True, alpha=0.3)
        
        # Add normal range if provided
        if normal_range:
            ax.axhline(y=normal_range[0], color='orange', linestyle='--', 
                      alpha=0.7, label=f'Low: {normal_range[0]}')
            ax.axhline(y=normal_range[1], color='red', linestyle='--', 
                      alpha=0.7, label=f'High: {normal_range[1]}')
            ax.legend()
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Save to base64
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        plt.close()
        
        return image_base64
    
    def create_comparison_chart(self, patient_data: Dict[str, List[Dict]], 
                               vital_name: str) -> str:
        """Compare vital signs across multiple patients"""
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        for patient_id, data in patient_data.items():
            timestamps = [d['timestamp'] for d in data]
            values = [d[vital_name] for d in data]
            ax.plot(timestamps, values, linewidth=2, marker='o', label=patient_id)
        
        ax.set_title(f'{vital_name} Comparison Across Patients', fontsize=14, fontweight='bold')
        ax.set_xlabel('Time', fontsize=12)
        ax.set_ylabel(vital_name, fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        plt.close()
        
        return image_base64
    
    def generate_dashboard_html(self, image_base64: str, patient_name: str, 
                               vitals_data: Dict) -> str:
        """Generate HTML dashboard with embedded charts"""
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Patient Vitals Dashboard - {patient_name}</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    margin: 0;
                    padding: 20px;
                    background: #f5f5f5;
                }}
                .header {{
                    background: #2C3E50;
                    color: white;
                    padding: 20px;
                    border-radius: 10px;
                    margin-bottom: 20px;
                }}
                .chart-container {{
                    background: white;
                    padding: 20px;
                    border-radius: 10px;
                    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
                    margin-bottom: 20px;
                }}
                .vitals-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                    gap: 15px;
                    margin-bottom: 20px;
                }}
                .vital-card {{
                    background: white;
                    padding: 15px;
                    border-radius: 10px;
                    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
                    text-align: center;
                }}
                .vital-value {{
                    font-size: 32px;
                    font-weight: bold;
                    color: #2C3E50;
                }}
                .vital-label {{
                    color: #7F8C8D;
                    margin-top: 5px;
                }}
                img {{
                    width: 100%;
                    height: auto;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🏥 Patient Vitals Dashboard</h1>
                <h2>{patient_name}</h2>
                <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="vitals-grid">
                <div class="vital-card">
                    <div class="vital-value" style="color: #E74C3C;">{vitals_data.get('heart_rate', 'N/A')}</div>
                    <div class="vital-label">Heart Rate (bpm)</div>
                </div>
                <div class="vital-card">
                    <div class="vital-value" style="color: #3498DB;">
                        {vitals_data.get('blood_pressure', {}).get('systolic', 'N/A')}/
                        {vitals_data.get('blood_pressure', {}).get('diastolic', 'N/A')}
                    </div>
                    <div class="vital-label">Blood Pressure (mmHg)</div>
                </div>
                <div class="vital-card">
                    <div class="vital-value" style="color: #F39C12;">{vitals_data.get('temperature', 'N/A')}</div>
                    <div class="vital-label">Temperature (°F)</div>
                </div>
                <div class="vital-card">
                    <div class="vital-value" style="color: #2ECC71;">{vitals_data.get('oxygen_saturation', 'N/A')}%</div>
                    <div class="vital-label">SpO2</div>
                </div>
            </div>
            
            <div class="chart-container">
                <h3>Vital Signs Trends</h3>
                <img src="data:image/png;base64,{image_base64}" alt="Vital Signs Chart">
            </div>
        </body>
        </html>
        """
        
        return html
