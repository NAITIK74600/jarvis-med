"""
JARVIS Self-Learning & Autonomous Update System
Learns from user interactions and autonomously improves features
"""

import json
import os
import time
import threading
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from collections import defaultdict, Counter
import pickle
import numpy as np
from dataclasses import dataclass, asdict
import requests
import subprocess
from pathlib import Path

@dataclass
class LearningData:
    """Data structure for learning information"""
    timestamp: float
    user_action: str
    context: Dict[str, Any]
    success: bool
    response_time: float
    user_satisfaction: int  # 1-5 scale
    
@dataclass
class FeatureUsage:
    """Track feature usage patterns"""
    feature_name: str
    usage_count: int
    last_used: float
    average_success_rate: float
    user_feedback: List[int]
    common_contexts: List[str]

class SelfLearningEngine:
    """Engine that learns from user interactions and improves JARVIS"""
    
    def __init__(self):
        self.learning_data: List[LearningData] = []
        self.feature_usage: Dict[str, FeatureUsage] = {}
        self.user_patterns = defaultdict(list)
        self.improvement_suggestions = []
        self.is_learning = False
        self.learning_thread = None

    def record_command_pattern(self, command: str, success: bool = True):
        """Records a command usage pattern for learning."""
        timestamp = time.time()
        
        # Update feature usage
        if command not in self.feature_usage:
            self.feature_usage[command] = FeatureUsage(
                feature_name=command,
                usage_count=0,
                last_used=0.0,
                average_success_rate=1.0,
                user_feedback=[],
                common_contexts=[]
            )
            
        usage = self.feature_usage[command]
        usage.usage_count += 1
        usage.last_used = timestamp
        
        # Update success rate (simple moving average)
        current_rate = usage.average_success_rate
        new_rate = (current_rate * (usage.usage_count - 1) + (1.0 if success else 0.0)) / usage.usage_count
        usage.average_success_rate = new_rate
        
        # Log raw data
        self.learning_data.append(LearningData(
            timestamp=timestamp,
            user_action=command,
            context={},
            success=success,
            response_time=0.0,
            user_satisfaction=0
        ))
        
        # Learning parameters
        self.LEARNING_THRESHOLD = 10  # Minimum interactions before learning
        self.PATTERN_CONFIDENCE = 0.7  # Confidence threshold for patterns
        self.AUTO_UPDATE_INTERVAL = 86400  # 24 hours
        
        # Load existing data
        self._load_learning_data()
        
    def _load_learning_data(self):
        """Load existing learning data"""
        try:
            if os.path.exists('learning_data.pkl'):
                with open('learning_data.pkl', 'rb') as f:
                    data = pickle.load(f)
                    self.learning_data = data.get('learning_data', [])
                    self.feature_usage = data.get('feature_usage', {})
                    # Convert loaded dict back to defaultdict
                    loaded_patterns = data.get('user_patterns', {})
                    self.user_patterns = defaultdict(list, loaded_patterns)
                    
            print(f"[LEARNING] Loaded {len(self.learning_data)} learning records")
        except Exception as e:
            print(f"[LEARNING] Error loading data: {e}")
            
    def _save_learning_data(self):
        """Save learning data"""
        try:
            data = {
                'learning_data': self.learning_data[-1000:],  # Keep last 1000 records
                'feature_usage': self.feature_usage,
                'user_patterns': dict(self.user_patterns)
            }
            
            with open('learning_data.pkl', 'wb') as f:
                pickle.dump(data, f)
                
        except Exception as e:
            print(f"[LEARNING] Error saving data: {e}")
            
    def start_learning(self):
        """Start autonomous learning"""
        if self.is_learning:
            return "Already learning"
            
        self.is_learning = True
        self.learning_thread = threading.Thread(target=self._learning_loop, daemon=True)
        self.learning_thread.start()
        
        print("[LEARNING] 🧠 Self-learning engine started")
        return "Learning activated"
        
    def stop_learning(self):
        """Stop learning"""
        self.is_learning = False
        self._save_learning_data()
        print("[LEARNING] Learning stopped and data saved")
        
    def record_interaction(self, action: str, context: Dict[str, Any], 
                         success: bool, response_time: float, satisfaction: int = 3):
        """Record a user interaction for learning"""
        interaction = LearningData(
            timestamp=time.time(),
            user_action=action,
            context=context,
            success=success,
            response_time=response_time,
            user_satisfaction=satisfaction
        )
        
        self.learning_data.append(interaction)
        self._update_feature_usage(action, success, satisfaction, context)
        self._detect_patterns(action, context)
        
        # Periodic save
        if len(self.learning_data) % 10 == 0:
            self._save_learning_data()
            
    def _update_feature_usage(self, action: str, success: bool, satisfaction: int, context: Dict):
        """Update feature usage statistics"""
        if action not in self.feature_usage:
            self.feature_usage[action] = FeatureUsage(
                feature_name=action,
                usage_count=0,
                last_used=time.time(),
                average_success_rate=0.0,
                user_feedback=[],
                common_contexts=[]
            )
            
        feature = self.feature_usage[action]
        feature.usage_count += 1
        feature.last_used = time.time()
        feature.user_feedback.append(satisfaction)
        
        # Update success rate
        recent_interactions = [ld for ld in self.learning_data[-50:] if ld.user_action == action]
        if recent_interactions:
            feature.average_success_rate = sum(1 for ld in recent_interactions if ld.success) / len(recent_interactions)
            
        # Track common contexts
        context_str = str(sorted(context.items()))
        feature.common_contexts.append(context_str)
        
        # Keep only recent contexts
        feature.common_contexts = feature.common_contexts[-20:]
        
    def _detect_patterns(self, action: str, context: Dict):
        """Detect user behavior patterns"""
        # Pattern 1: Time-based usage
        current_hour = datetime.now().hour
        self.user_patterns[f"time_{current_hour}"].append(action)
        
        # Pattern 2: Context-based usage
        for key, value in context.items():
            self.user_patterns[f"context_{key}_{value}"].append(action)
            
        # Pattern 3: Sequential actions
        if len(self.learning_data) > 1:
            prev_action = self.learning_data[-2].user_action
            self.user_patterns[f"sequence_{prev_action}"].append(action)
            
    def _learning_loop(self):
        """Main learning loop"""
        while self.is_learning:
            try:
                # Analyze patterns and generate improvements
                self._analyze_usage_patterns()
                self._generate_improvements()
                self._check_for_updates()
                
                # Sleep for 1 hour between analysis cycles
                time.sleep(3600)
                
            except Exception as e:
                print(f"[LEARNING] Error in learning loop: {e}")
                time.sleep(300)  # Sleep 5 minutes on error
                
    def _analyze_usage_patterns(self):
        """Analyze usage patterns and identify optimization opportunities"""
        if len(self.learning_data) < self.LEARNING_THRESHOLD:
            return
            
        # Find most used features
        feature_counts = Counter(ld.user_action for ld in self.learning_data[-100:])
        top_features = feature_counts.most_common(5)
        
        # Find problematic features (low success rate)
        problematic_features = []
        for feature_name, usage in self.feature_usage.items():
            if usage.usage_count > 5 and usage.average_success_rate < 0.6:
                problematic_features.append((feature_name, usage.average_success_rate))
                
        # Find time-based patterns
        hourly_usage = defaultdict(int)
        for ld in self.learning_data[-200:]:
            hour = datetime.fromtimestamp(ld.timestamp).hour
            hourly_usage[hour] += 1
            
        # Log insights
        self._log_insight("top_features", top_features)
        self._log_insight("problematic_features", problematic_features)
        self._log_insight("peak_hours", dict(hourly_usage))
        
    def _generate_improvements(self):
        """Generate improvement suggestions based on analysis"""
        improvements = []
        
        # Improvement 1: Optimize frequently used features
        feature_counts = Counter(ld.user_action for ld in self.learning_data[-100:])
        for action, count in feature_counts.most_common(3):
            if action in self.feature_usage:
                feature = self.feature_usage[action]
                if feature.average_success_rate < 0.8:
                    improvements.append({
                        'type': 'optimization',
                        'feature': action,
                        'suggestion': f"Optimize {action} - success rate only {feature.average_success_rate:.2f}",
                        'priority': 'high',
                        'usage_count': count
                    })
                    
        # Improvement 2: Add shortcuts for common sequences
        for pattern_key, actions in self.user_patterns.items():
            if pattern_key.startswith('sequence_') and len(actions) > 10:
                action_sequence = Counter(actions)
                most_common = action_sequence.most_common(1)[0]
                if most_common[1] > 5:  # Repeated sequence
                    improvements.append({
                        'type': 'shortcut',
                        'suggestion': f"Add shortcut for sequence: {pattern_key} -> {most_common[0]}",
                        'priority': 'medium',
                        'frequency': most_common[1]
                    })
                    
        # Improvement 3: Proactive suggestions based on time patterns
        current_hour = datetime.now().hour
        if f"time_{current_hour}" in self.user_patterns:
            common_actions = Counter(self.user_patterns[f"time_{current_hour}"])
            for action, freq in common_actions.most_common(2):
                if freq > 3:
                    improvements.append({
                        'type': 'proactive',
                        'suggestion': f"At {current_hour}:00, user often uses {action}. Suggest proactively?",
                        'priority': 'low',
                        'frequency': freq
                    })
                    
        self.improvement_suggestions = improvements
        self._save_improvements()
        
    def _save_improvements(self):
        """Save improvement suggestions"""
        try:
            with open('improvement_suggestions.json', 'w') as f:
                json.dump({
                    'timestamp': time.time(),
                    'suggestions': self.improvement_suggestions
                }, f, indent=2)
        except Exception as e:
            print(f"[LEARNING] Error saving improvements: {e}")
            
    def _log_insight(self, insight_type: str, data: Any):
        """Log learning insights"""
        insight = {
            'timestamp': time.time(),
            'type': insight_type,
            'data': data
        }
        
        # Save to insights log
        insights_file = 'learning_insights.json'
        try:
            if os.path.exists(insights_file):
                with open(insights_file, 'r') as f:
                    insights = json.load(f)
            else:
                insights = []
                
            insights.append(insight)
            insights = insights[-50:]  # Keep last 50 insights
            
            with open(insights_file, 'w') as f:
                json.dump(insights, f, indent=2)
                
        except Exception as e:
            print(f"[LEARNING] Error logging insight: {e}")
            
    def _check_for_updates(self):
        """Check for and apply autonomous updates"""
        try:
            # Check if it's time for auto-update
            last_update_file = 'last_auto_update.txt'
            if os.path.exists(last_update_file):
                with open(last_update_file, 'r') as f:
                    last_update = float(f.read().strip())
                    if time.time() - last_update < self.AUTO_UPDATE_INTERVAL:
                        return
                        
            # Perform autonomous updates
            self._perform_auto_updates()
            
            # Update timestamp
            with open(last_update_file, 'w') as f:
                f.write(str(time.time()))
                
        except Exception as e:
            print(f"[LEARNING] Error in auto-update check: {e}")
            
    def _perform_auto_updates(self):
        """Perform autonomous system updates"""
        updates_applied = []
        
        # Update 1: Optimize response times based on learning
        if self._should_optimize_responses():
            self._optimize_response_system()
            updates_applied.append("Response system optimized")
            
        # Update 2: Add new voice commands based on patterns
        new_commands = self._generate_new_voice_commands()
        if new_commands:
            self._add_voice_commands(new_commands)
            updates_applied.append(f"Added {len(new_commands)} new voice commands")
            
        # Update 3: Improve feature defaults
        if self._should_update_defaults():
            self._update_feature_defaults()
            updates_applied.append("Feature defaults updated")
            
        # Log updates
        if updates_applied:
            self._log_auto_updates(updates_applied)
            
    def _should_optimize_responses(self) -> bool:
        """Check if response optimization is needed"""
        recent_interactions = self.learning_data[-50:]
        if not recent_interactions:
            return False
            
        avg_response_time = sum(ld.response_time for ld in recent_interactions) / len(recent_interactions)
        return avg_response_time > 3.0  # If average response time > 3 seconds
        
    def _optimize_response_system(self):
        """Optimize system responses based on learning"""
        # Find slow features
        slow_features = []
        for feature_name, usage in self.feature_usage.items():
            feature_interactions = [ld for ld in self.learning_data[-100:] if ld.user_action == feature_name]
            if feature_interactions:
                avg_time = sum(ld.response_time for ld in feature_interactions) / len(feature_interactions)
                if avg_time > 2.0:
                    slow_features.append(feature_name)
                    
        # Create optimization config
        optimization_config = {
            'timestamp': time.time(),
            'slow_features': slow_features,
            'optimization_rules': {
                'cache_responses': True,
                'preload_common_features': True,
                'async_processing': True
            }
        }
        
        with open('auto_optimization.json', 'w') as f:
            json.dump(optimization_config, f, indent=2)
            
    def _generate_new_voice_commands(self) -> List[str]:
        """Generate new voice commands based on usage patterns"""
        new_commands = []
        
        # Find common action sequences
        for pattern_key, actions in self.user_patterns.items():
            if pattern_key.startswith('sequence_') and len(actions) > 8:
                base_action = pattern_key.replace('sequence_', '')
                common_next = Counter(actions).most_common(1)[0]
                
                if common_next[1] > 5:  # Frequent sequence
                    # Generate shortcut command
                    shortcut = f"{base_action} and {common_next[0]}"
                    new_commands.append(shortcut)
                    
        return new_commands[:5]  # Max 5 new commands at a time
        
    def _add_voice_commands(self, commands: List[str]):
        """Add new voice commands to system"""
        try:
            # Save new commands for integration
            new_commands_file = 'auto_generated_commands.json'
            if os.path.exists(new_commands_file):
                with open(new_commands_file, 'r') as f:
                    existing = json.load(f)
            else:
                existing = []
                
            for command in commands:
                existing.append({
                    'command': command,
                    'generated_at': time.time(),
                    'usage_count': 0,
                    'success_rate': 0.0
                })
                
            with open(new_commands_file, 'w') as f:
                json.dump(existing, f, indent=2)
                
        except Exception as e:
            print(f"[LEARNING] Error adding voice commands: {e}")
            
    def _should_update_defaults(self) -> bool:
        """Check if feature defaults need updating"""
        # Check if user consistently changes default settings
        default_changes = 0
        for ld in self.learning_data[-100:]:
            if 'setting_changed' in ld.context:
                default_changes += 1
                
        return default_changes > 10  # More than 10% of interactions involve setting changes
        
    def _update_feature_defaults(self):
        """Update feature defaults based on user preferences"""
        # Analyze user preferences
        preferences = defaultdict(Counter)
        for ld in self.learning_data[-200:]:
            if 'setting' in ld.context and 'value' in ld.context:
                setting = ld.context['setting']
                value = ld.context['value']
                preferences[setting][value] += 1
                
        # Update defaults
        new_defaults = {}
        for setting, values in preferences.items():
            if values:
                most_common = values.most_common(1)[0]
                if most_common[1] > 5:  # Used more than 5 times
                    new_defaults[setting] = most_common[0]
                    
        # Save new defaults
        if new_defaults:
            with open('auto_updated_defaults.json', 'w') as f:
                json.dump({
                    'timestamp': time.time(),
                    'defaults': new_defaults
                }, f, indent=2)
                
    def _log_auto_updates(self, updates: List[str]):
        """Log autonomous updates"""
        update_log = {
            'timestamp': time.time(),
            'updates': updates,
            'trigger': 'autonomous_learning'
        }
        
        # Save to update log
        log_file = 'autonomous_update_log.json'
        try:
            if os.path.exists(log_file):
                with open(log_file, 'r') as f:
                    logs = json.load(f)
            else:
                logs = []
                
            logs.append(update_log)
            logs = logs[-20:]  # Keep last 20 updates
            
            with open(log_file, 'w') as f:
                json.dump(logs, f, indent=2)
                
            # Queue notification for user
            self._queue_update_notification(updates)
            
        except Exception as e:
            print(f"[LEARNING] Error logging updates: {e}")
            
    def _queue_update_notification(self, updates: List[str]):
        """Queue update notification for user"""
        notification = {
            'timestamp': time.time(),
            'type': 'autonomous_update',
            'message': f"Sir, maine khud se ye updates kiye hain:\n" + "\n".join(f"• {update}" for update in updates),
            'priority': 'medium'
        }
        
        # Save for main JARVIS to announce
        try:
            notification_file = 'proactive_messages.json'
            if os.path.exists(notification_file):
                with open(notification_file, 'r') as f:
                    messages = json.load(f)
            else:
                messages = []
                
            messages.append(notification)
            messages = messages[-10:]
            
            with open(notification_file, 'w') as f:
                json.dump(messages, f, indent=2)
                
        except Exception as e:
            print(f"[LEARNING] Error queuing notification: {e}")
            
    def get_learning_summary(self) -> Dict:
        """Get summary of learning progress"""
        return {
            'total_interactions': len(self.learning_data),
            'features_learned': len(self.feature_usage),
            'patterns_detected': len(self.user_patterns),
            'improvements_suggested': len(self.improvement_suggestions),
            'learning_status': 'active' if self.is_learning else 'inactive',
            'last_learning_cycle': time.time()
        }
        
    def get_intelligence_report(self) -> str:
        """Generate intelligence report for user"""
        summary = self.get_learning_summary()
        
        # Most used features
        feature_counts = Counter(ld.user_action for ld in self.learning_data[-100:])
        top_features = feature_counts.most_common(3)
        
        # Success rates
        success_rate = sum(1 for ld in self.learning_data[-100:] if ld.success) / max(len(self.learning_data[-100:]), 1)
        
        report = f"""
🧠 JARVIS Intelligence Report

📊 Learning Stats:
• Total interactions learned: {summary['total_interactions']}
• Features analyzed: {summary['features_learned']}
• Behavior patterns detected: {summary['patterns_detected']}
• Current success rate: {success_rate:.2%}

🔥 Your Top Features:
"""
        
        for i, (feature, count) in enumerate(top_features, 1):
            report += f"{i}. {feature} ({count} times)\n"
            
        report += f"""
🎯 Recent Improvements:
• {len(self.improvement_suggestions)} optimization suggestions generated
• Autonomous updates applied based on your usage
• Response times optimized for frequently used features

🤖 Main samaj raha hun aapki preferences aur usage patterns!
"""
        
        return report.strip()

# Global learning engine instance
_learning_engine = None

def get_learning_engine() -> SelfLearningEngine:
    """Get global learning engine instance"""
    global _learning_engine
    if _learning_engine is None:
        _learning_engine = SelfLearningEngine()
    return _learning_engine

def start_autonomous_learning():
    """Start autonomous learning system"""
    engine = get_learning_engine()
    return engine.start_learning()

def record_user_interaction(action: str, context: Dict[str, Any], success: bool, 
                          response_time: float, satisfaction: int = 3):
    """Record user interaction for learning"""
    engine = get_learning_engine()
    engine.record_interaction(action, context, success, response_time, satisfaction)

def get_intelligence_report() -> str:
    """Get JARVIS intelligence report"""
    engine = get_learning_engine()
    return engine.get_intelligence_report()

if __name__ == "__main__":
    # Test the learning system
    print("Testing Self-Learning Engine...")
    
    engine = get_learning_engine()
    engine.start_learning()
    
    # Simulate some interactions
    for i in range(20):
        action = f"test_action_{i % 5}"
        context = {'user': 'naitik', 'time_of_day': 'morning'}
        success = i % 4 != 0  # 75% success rate
        response_time = 1.0 + (i % 3)
        satisfaction = 4 if success else 2
        
        engine.record_interaction(action, context, success, response_time, satisfaction)
        
    time.sleep(2)
    
    print("\nIntelligence Report:")
    print(engine.get_intelligence_report())
    
    engine.stop_learning()