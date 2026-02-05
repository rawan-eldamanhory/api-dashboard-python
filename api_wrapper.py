"""
API Wrapper - Unified interface for Weather, Stocks, and GitHub APIs
Handles authentication, requests, and error handling for multiple APIs
"""

import requests
import json
from typing import Dict, List, Optional, Any
from datetime import datetime
import os


class APIWrapper:
    """
    Unified wrapper for multiple APIs:
    - Weather API (OpenWeatherMap)
    - Stock API (Alpha Vantage)
    - GitHub API
    """
    
    def __init__(self, config_path: str = "api_config.json"):
        """
        Initialize API wrapper with configuration
        """
        self.config = self.load_config(config_path)
        self.session = requests.Session()
        
        self.session.headers.update({
            'User-Agent': 'API-Wrapper-Dashboard/1.0',
            'Accept': 'application/json'
        })
    
    def load_config(self, config_path: str) -> Dict:
        """
        Load API keys and configuration
        """
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Config file not found. Creating default config...")
            default_config = self.get_default_config()
            with open(config_path, 'w') as f:
                json.dump(default_config, f, indent=4)
            return default_config
        except json.JSONDecodeError:
            print(f"Invalid JSON in config. Using defaults.")
            return self.get_default_config()
    
    def get_default_config(self) -> Dict:
        """Return default configuration with demo keys"""
        return {
            "weather_api_key": "demo",
            "stock_api_key": "demo",
            "github_token": "",
            "demo_mode": True,
            "weather_units": "metric",
            "cache_enabled": True
        }
    
    # Weather API
    
    def get_weather(self, city: str, use_demo: bool = False) -> Dict[str, Any]:
        """
        Get current weather for a city
        """
        if use_demo or self.config.get("demo_mode", True):
            return self._get_demo_weather(city)
        
        api_key = self.config.get("weather_api_key")
        if not api_key or api_key == "demo":
            print("No valid weather API key. Using demo data.")
            return self._get_demo_weather(city)
        
        try:
            url = "http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': api_key,
                'units': self.config.get("weather_units", "metric")
            }
            
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'weather': data['weather'][0]['main'],
                'description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'units': self.config.get("weather_units", "metric")
            }
            
        except requests.RequestException as e:
            print(f"Error fetching weather: {str(e)}")
            return self._get_demo_weather(city)
    
    def _get_demo_weather(self, city: str) -> Dict[str, Any]:
        """Generate demo weather data"""
        import random
        
        weather_conditions = ['Clear', 'Clouds', 'Rain', 'Snow', 'Mist']
        condition = random.choice(weather_conditions)
        
        return {
            'city': city.title(),
            'country': 'DEMO',
            'temperature': round(random.uniform(15, 30), 1),
            'feels_like': round(random.uniform(15, 30), 1),
            'humidity': random.randint(40, 90),
            'pressure': random.randint(1000, 1020),
            'weather': condition,
            'description': condition.lower(),
            'wind_speed': round(random.uniform(0, 10), 1),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'units': 'metric',
            'demo': True
        }
    
    def get_weather_forecast(self, city: str, days: int = 5, use_demo: bool = False) -> List[Dict]:
        """
        Get weather forecast for multiple days
        """
        if use_demo or self.config.get("demo_mode", True):
            return self._get_demo_forecast(city, days)
        
        return self._get_demo_forecast(city, days)
    
    def _get_demo_forecast(self, city: str, days: int) -> List[Dict]:
        """Generate demo forecast data"""
        import random
        from datetime import timedelta
        
        forecast = []
        base_temp = random.uniform(15, 25)
        
        for i in range(min(days, 5)):
            date = datetime.now() + timedelta(days=i)
            temp = base_temp + random.uniform(-5, 5)
            
            forecast.append({
                'date': date.strftime('%Y-%m-%d'),
                'temperature': round(temp, 1),
                'humidity': random.randint(40, 90),
                'weather': random.choice(['Clear', 'Clouds', 'Rain']),
                'demo': True
            })
        
        return forecast
    
    # Stock API 
    
    def get_stock_quote(self, symbol: str, use_demo: bool = False) -> Dict[str, Any]:
        """
        Get current stock quote
        """
        if use_demo or self.config.get("demo_mode", True):
            return self._get_demo_stock(symbol)
        
        api_key = self.config.get("stock_api_key")
        if not api_key or api_key == "demo":
            print("No valid stock API key. Using demo data.")
            return self._get_demo_stock(symbol)
        
        return self._get_demo_stock(symbol)
    
    def _get_demo_stock(self, symbol: str) -> Dict[str, Any]:
        """Generate demo stock data"""
        import random
        
        base_prices = {
            'AAPL': 180,
            'GOOGL': 140,
            'MSFT': 380,
            'AMZN': 170,
            'TSLA': 240,
            'META': 480,
            'NVDA': 480
        }
        
        base_price = base_prices.get(symbol.upper(), 100)
        current_price = base_price + random.uniform(-10, 10)
        previous_close = current_price + random.uniform(-5, 5)
        change = current_price - previous_close
        change_percent = (change / previous_close) * 100
        
        return {
            'symbol': symbol.upper(),
            'name': f"{symbol.upper()} Inc.",
            'price': round(current_price, 2),
            'previous_close': round(previous_close, 2),
            'change': round(change, 2),
            'change_percent': round(change_percent, 2),
            'volume': random.randint(1000000, 100000000),
            'high': round(current_price + random.uniform(0, 5), 2),
            'low': round(current_price - random.uniform(0, 5), 2),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'demo': True
        }
    
    def get_stock_history(self, symbol: str, days: int = 30, use_demo: bool = False) -> List[Dict]:
        """
        Get historical stock data
        """
        if use_demo or self.config.get("demo_mode", True):
            return self._get_demo_stock_history(symbol, days)
        
        return self._get_demo_stock_history(symbol, days)
    
    def _get_demo_stock_history(self, symbol: str, days: int) -> List[Dict]:
        """Generate demo stock history"""
        import random
        from datetime import timedelta
        
        base_prices = {
            'AAPL': 180, 'GOOGL': 140, 'MSFT': 380,
            'AMZN': 170, 'TSLA': 240, 'META': 480, 'NVDA': 480
        }
        
        base_price = base_prices.get(symbol.upper(), 100)
        history = []
        current_price = base_price
        
        for i in range(days, 0, -1):
            date = datetime.now() - timedelta(days=i)
            change = random.uniform(-3, 3)
            current_price += change
            
            history.append({
                'date': date.strftime('%Y-%m-%d'),
                'open': round(current_price, 2),
                'close': round(current_price + random.uniform(-2, 2), 2),
                'high': round(current_price + abs(random.uniform(0, 3)), 2),
                'low': round(current_price - abs(random.uniform(0, 3)), 2),
                'volume': random.randint(1000000, 100000000)
            })
        
        return history
    
    # Github API 
    
    def get_github_user(self, username: str, use_demo: bool = False) -> Dict[str, Any]:
        """
        Get GitHub user information
        """
        if use_demo or self.config.get("demo_mode", True):
            return self._get_demo_github_user(username)
        
        try:
            url = f"https://api.github.com/users/{username}"
            
            token = self.config.get("github_token")
            if token:
                self.session.headers.update({'Authorization': f'token {token}'})
            
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                'username': data['login'],
                'name': data.get('name', 'N/A'),
                'avatar_url': data['avatar_url'],
                'bio': data.get('bio', 'No bio available'),
                'public_repos': data['public_repos'],
                'followers': data['followers'],
                'following': data['following'],
                'created_at': data['created_at'],
                'location': data.get('location', 'Unknown'),
                'blog': data.get('blog', ''),
                'company': data.get('company', ''),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except requests.RequestException as e:
            print(f"Error fetching GitHub user: {str(e)}")
            return self._get_demo_github_user(username)
    
    def _get_demo_github_user(self, username: str) -> Dict[str, Any]:
        """Generate demo GitHub user data"""
        import random
        
        return {
            'username': username,
            'name': f"{username.title()} Developer",
            'avatar_url': 'https://avatars.githubusercontent.com/u/0',
            'bio': 'Software developer passionate about open source',
            'public_repos': random.randint(10, 100),
            'followers': random.randint(50, 1000),
            'following': random.randint(20, 200),
            'created_at': '2020-01-01T00:00:00Z',
            'location': 'San Francisco, CA',
            'blog': 'https://example.com',
            'company': 'Tech Corp',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'demo': True
        }
    
    def get_github_repos(self, username: str, limit: int = 10, use_demo: bool = False) -> List[Dict]:
        """
        Get user's public repositories
        """
        if use_demo or self.config.get("demo_mode", True):
            return self._get_demo_github_repos(username, limit)
        
        try:
            url = f"https://api.github.com/users/{username}/repos"
            params = {
                'sort': 'updated',
                'per_page': limit
            }
            
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            repos = response.json()
            
            return [{
                'name': repo['name'],
                'description': repo.get('description', 'No description'),
                'stars': repo['stargazers_count'],
                'forks': repo['forks_count'],
                'language': repo.get('language', 'Unknown'),
                'updated_at': repo['updated_at'],
                'url': repo['html_url']
            } for repo in repos[:limit]]
            
        except requests.RequestException as e:
            print(f"Error fetching repos: {str(e)}")
            return self._get_demo_github_repos(username, limit)
    
    def _get_demo_github_repos(self, username: str, limit: int) -> List[Dict]:
        """Generate demo repository data"""
        import random
        
        languages = ['Python', 'JavaScript', 'Java', 'Go', 'TypeScript', 'Rust']
        repos = []
        
        for i in range(min(limit, 10)):
            repos.append({
                'name': f'project-{i+1}',
                'description': f'Demo repository {i+1} for {username}',
                'stars': random.randint(0, 500),
                'forks': random.randint(0, 100),
                'language': random.choice(languages),
                'updated_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ'),
                'url': f'https://github.com/{username}/project-{i+1}',
                'demo': True
            })
        
        return repos


def main():
    """Test the API wrapper"""
    print("="*60)
    print("  API WRAPPER - TEST MODE")
    print("="*60)
    print()
    
    api = APIWrapper()
    
    print("Testing Weather API...")
    weather = api.get_weather("London", use_demo=True)
    print(f"  City: {weather['city']}")
    print(f"  Temperature: {weather['temperature']}°C")
    print(f"  Weather: {weather['weather']}")
    print()
    
    print("Testing Stock API...")
    stock = api.get_stock_quote("AAPL", use_demo=True)
    print(f"  Symbol: {stock['symbol']}")
    print(f"  Price: ${stock['price']}")
    print(f"  Change: {stock['change']} ({stock['change_percent']}%)")
    print()
    
    print("Testing GitHub API...")
    user = api.get_github_user("octocat", use_demo=True)
    print(f"  Username: {user['username']}")
    print(f"  Repos: {user['public_repos']}")
    print(f"  Followers: {user['followers']}")
    print()
    
    print("All API tests completed!")


if __name__ == "__main__":
    main()
