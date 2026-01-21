"""
Smart Home Integration - Control IoT devices through JARVIS
"""

import json
import os
from datetime import datetime
from pathlib import Path

class SmartHomeController:
    """Control smart home devices"""
    
    def __init__(self):
        """Initialize smart home controller"""
        self.devices_dir = Path("data/smarthome")
        self.devices_dir.mkdir(parents=True, exist_ok=True)
        self.devices_file = self.devices_dir / "devices.json"
        
        # Load device states
        self.devices = self._load_devices()
        
        # Initialize default devices if none exist
        if not self.devices:
            self._initialize_default_devices()
    
    def _load_devices(self):
        """Load device states"""
        try:
            if self.devices_file.exists():
                with open(self.devices_file, 'r') as f:
                    return json.load(f)
        except:
            pass
        return {}
    
    def _save_devices(self):
        """Save device states"""
        try:
            with open(self.devices_file, 'w') as f:
                json.dump(self.devices, f, indent=2)
        except Exception as e:
            print(f"Error saving devices: {e}")
    
    def _initialize_default_devices(self):
        """Initialize default smart home devices"""
        self.devices = {
            'living_room_light': {
                'name': 'Living Room Light',
                'type': 'light',
                'state': 'off',
                'brightness': 0,
                'color': 'white'
            },
            'bedroom_light': {
                'name': 'Bedroom Light',
                'type': 'light',
                'state': 'off',
                'brightness': 0
            },
            'thermostat': {
                'name': 'Main Thermostat',
                'type': 'thermostat',
                'state': 'on',
                'temperature': 72,
                'mode': 'auto'
            },
            'front_door_lock': {
                'name': 'Front Door Lock',
                'type': 'lock',
                'state': 'locked'
            },
            'security_camera': {
                'name': 'Front Camera',
                'type': 'camera',
                'state': 'on',
                'recording': True
            }
        }
        self._save_devices()
    
    def turn_on(self, device_id):
        """
        Turn device on
        
        Args:
            device_id: Device identifier
        
        Returns:
            dict: Command result
        """
        if device_id in self.devices:
            self.devices[device_id]['state'] = 'on'
            
            # Set default brightness for lights
            if self.devices[device_id]['type'] == 'light':
                self.devices[device_id]['brightness'] = 100
            
            self.devices[device_id]['last_updated'] = datetime.now().isoformat()
            self._save_devices()
            
            return {
                'success': True,
                'message': f"{self.devices[device_id]['name']} turned on",
                'device': device_id,
                'state': self.devices[device_id]
            }
        else:
            return {
                'success': False,
                'message': f"Device '{device_id}' not found",
                'note': 'This is a simulated smart home system'
            }
    
    def turn_off(self, device_id):
        """
        Turn device off
        
        Args:
            device_id: Device identifier
        
        Returns:
            dict: Command result
        """
        if device_id in self.devices:
            self.devices[device_id]['state'] = 'off'
            
            # Set brightness to 0 for lights
            if self.devices[device_id]['type'] == 'light':
                self.devices[device_id]['brightness'] = 0
            
            self.devices[device_id]['last_updated'] = datetime.now().isoformat()
            self._save_devices()
            
            return {
                'success': True,
                'message': f"{self.devices[device_id]['name']} turned off",
                'device': device_id
            }
        else:
            return {
                'success': False,
                'message': f"Device '{device_id}' not found"
            }
    
    def set_brightness(self, device_id, brightness):
        """
        Set light brightness
        
        Args:
            device_id: Light device identifier
            brightness: Brightness level (0-100)
        
        Returns:
            dict: Command result
        """
        if device_id in self.devices and self.devices[device_id]['type'] == 'light':
            brightness = max(0, min(100, int(brightness)))
            
            self.devices[device_id]['brightness'] = brightness
            self.devices[device_id]['state'] = 'on' if brightness > 0 else 'off'
            self.devices[device_id]['last_updated'] = datetime.now().isoformat()
            self._save_devices()
            
            return {
                'success': True,
                'message': f"{self.devices[device_id]['name']} brightness set to {brightness}%",
                'brightness': brightness
            }
        else:
            return {
                'success': False,
                'message': 'Device not found or not a light'
            }
    
    def set_temperature(self, temperature):
        """
        Set thermostat temperature
        
        Args:
            temperature: Target temperature in Fahrenheit
        
        Returns:
            dict: Command result
        """
        if 'thermostat' in self.devices:
            temp = max(60, min(80, int(temperature)))
            
            self.devices['thermostat']['temperature'] = temp
            self.devices['thermostat']['last_updated'] = datetime.now().isoformat()
            self._save_devices()
            
            return {
                'success': True,
                'message': f"Thermostat set to {temp}°F",
                'temperature': temp,
                'mode': self.devices['thermostat']['mode']
            }
        else:
            return {
                'success': False,
                'message': 'Thermostat not found'
            }
    
    def lock_door(self, device_id='front_door_lock'):
        """
        Lock a smart lock
        
        Args:
            device_id: Lock device identifier
        
        Returns:
            dict: Command result
        """
        if device_id in self.devices and self.devices[device_id]['type'] == 'lock':
            self.devices[device_id]['state'] = 'locked'
            self.devices[device_id]['last_updated'] = datetime.now().isoformat()
            self._save_devices()
            
            return {
                'success': True,
                'message': f"{self.devices[device_id]['name']} locked",
                'secure': True
            }
        else:
            return {
                'success': False,
                'message': 'Lock device not found'
            }
    
    def unlock_door(self, device_id='front_door_lock'):
        """
        Unlock a smart lock
        
        Args:
            device_id: Lock device identifier
        
        Returns:
            dict: Command result
        """
        if device_id in self.devices and self.devices[device_id]['type'] == 'lock':
            self.devices[device_id]['state'] = 'unlocked'
            self.devices[device_id]['last_updated'] = datetime.now().isoformat()
            self._save_devices()
            
            return {
                'success': True,
                'message': f"{self.devices[device_id]['name']} unlocked",
                'secure': False
            }
        else:
            return {
                'success': False,
                'message': 'Lock device not found'
            }
    
    def get_device_status(self, device_id=None):
        """
        Get device status
        
        Args:
            device_id: Device identifier (optional, returns all if None)
        
        Returns:
            dict: Device status
        """
        if device_id:
            if device_id in self.devices:
                return self.devices[device_id]
            else:
                return {'error': 'Device not found'}
        else:
            return self.devices
    
    def create_scene(self, scene_name, device_states):
        """
        Create a scene with multiple device states
        
        Args:
            scene_name: Name of the scene
            device_states: Dict of device IDs and their desired states
        
        Returns:
            dict: Scene creation result
        """
        scene = {
            'name': scene_name,
            'devices': device_states,
            'created': datetime.now().isoformat()
        }
        
        # Save scene
        scenes_file = self.devices_dir / "scenes.json"
        try:
            if scenes_file.exists():
                with open(scenes_file, 'r') as f:
                    scenes = json.load(f)
            else:
                scenes = {}
            
            scenes[scene_name] = scene
            
            with open(scenes_file, 'w') as f:
                json.dump(scenes, f, indent=2)
            
            return {
                'success': True,
                'message': f"Scene '{scene_name}' created",
                'scene': scene
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Failed to create scene: {str(e)}"
            }
    
    def activate_scene(self, scene_name):
        """
        Activate a scene
        
        Args:
            scene_name: Name of scene to activate
        
        Returns:
            dict: Activation result
        """
        scenes_file = self.devices_dir / "scenes.json"
        
        try:
            if scenes_file.exists():
                with open(scenes_file, 'r') as f:
                    scenes = json.load(f)
                
                if scene_name in scenes:
                    scene = scenes[scene_name]
                    
                    # Apply each device state
                    for device_id, state in scene['devices'].items():
                        if device_id in self.devices:
                            self.devices[device_id].update(state)
                    
                    self._save_devices()
                    
                    return {
                        'success': True,
                        'message': f"Scene '{scene_name}' activated",
                        'devices_updated': len(scene['devices'])
                    }
                else:
                    return {
                        'success': False,
                        'message': f"Scene '{scene_name}' not found"
                    }
            else:
                return {
                    'success': False,
                    'message': 'No scenes created yet'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f"Failed to activate scene: {str(e)}"
            }
    
    def get_energy_usage(self):
        """
        Get simulated energy usage data
        
        Returns:
            dict: Energy usage statistics
        """
        # Count active devices
        active_devices = sum(1 for d in self.devices.values() if d.get('state') in ['on', 'locked'])
        
        usage = {
            'total_devices': len(self.devices),
            'active_devices': active_devices,
            'estimated_usage_kwh': active_devices * 0.5,  # Simulated
            'monthly_estimate': f"${active_devices * 15:.2f}",
            'recommendations': [
                'Turn off unused lights',
                'Adjust thermostat when away'
            ] if active_devices > 3 else ['Energy usage is optimal']
        }
        
        return usage
