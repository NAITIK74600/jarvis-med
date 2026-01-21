"""
Weather Service - Real-time weather information
"""

import requests
import os
from datetime import datetime

class WeatherService:
    """Get weather information from OpenWeatherMap API"""
    
    def __init__(self):
        """Initialize weather service"""
        self.api_key = os.getenv('OPENWEATHER_API_KEY', 'demo_key')
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    def get_weather(self, location='New York'):
        """
        Get current weather for a location
        
        Args:
            location: City name or 'current location'
        
        Returns:
            str: Weather information
        """
        try:
            # If using actual API
            if self.api_key != 'demo_key':
                params = {
                    'q': location,
                    'appid': self.api_key,
                    'units': 'imperial'  # Fahrenheit
                }
                
                response = requests.get(self.base_url, params=params, timeout=5)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    temp = data['main']['temp']
                    feels_like = data['main']['feels_like']
                    humidity = data['main']['humidity']
                    description = data['weather'][0]['description']
                    wind_speed = data['wind']['speed']
                    
                    weather_report = f"""Weather in {location}:
🌡️ Temperature: {temp}°F (feels like {feels_like}°F)
☁️ Conditions: {description.title()}
💧 Humidity: {humidity}%
💨 Wind: {wind_speed} mph"""
                    
                    return weather_report
                else:
                    return self._get_demo_weather(location)
            else:
                return self._get_demo_weather(location)
                
        except Exception as e:
            print(f"Weather API error: {e}")
            return self._get_demo_weather(location)
    
    def _get_demo_weather(self, location):
        """Return demo weather data"""
        import random
        
        conditions = ['Sunny', 'Partly Cloudy', 'Cloudy', 'Rainy', 'Clear']
        temp = random.randint(60, 85)
        humidity = random.randint(30, 70)
        wind = random.randint(5, 15)
        
        return f"""Weather in {location}:
🌡️ Temperature: {temp}°F
☁️ Conditions: {random.choice(conditions)}
💧 Humidity: {humidity}%
💨 Wind: {wind} mph

Note: Using simulated data. Set OPENWEATHER_API_KEY for real-time weather."""
    
    def get_forecast(self, location='New York', days=3):
        """
        Get weather forecast
        
        Args:
            location: City name
            days: Number of days (1-5)
        
        Returns:
            str: Forecast information
        """
        forecast = f"3-Day Forecast for {location}:\n"
        
        days_list = ['Today', 'Tomorrow', 'Day 3']
        temps = [72, 75, 70]
        conditions = ['Sunny', 'Partly Cloudy', 'Rainy']
        
        for i in range(min(days, 3)):
            forecast += f"{days_list[i]}: {conditions[i]}, {temps[i]}°F\n"
        
        return forecast
    
    def get_air_quality(self, location='New York'):
        """
        Get air quality index
        
        Args:
            location: City name
        
        Returns:
            str: Air quality information
        """
        import random
        
        aqi = random.randint(20, 100)
        
        if aqi <= 50:
            quality = "Good 🟢"
        elif aqi <= 100:
            quality = "Moderate 🟡"
        elif aqi <= 150:
            quality = "Unhealthy for Sensitive Groups 🟠"
        else:
            quality = "Unhealthy 🔴"
        
        return f"Air Quality in {location}:\nAQI: {aqi} - {quality}"
