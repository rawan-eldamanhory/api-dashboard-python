"""
CLI Tool - Command Line Interface for API Wrapper
Provides interactive terminal interface for Weather, Stock, and GitHub APIs
"""

import sys
from api_wrapper import APIWrapper
from typing import Optional
import json


class CLITool:
    """
    Command-line interface for API interactions
    Provides menu-driven interface for all APIs
    """
    
    def __init__(self):
        """Initialize CLI tool"""
        self.api = APIWrapper()
        self.running = True
    
    def print_header(self, title: str):
        """Print formatted header"""
        print("\n" + "="*60)
        print(f"  {title}")
        print("="*60 + "\n")
    
    def print_section(self, title: str):
        """Print section divider"""
        print("\n" + "-"*60)
        print(f"  {title}")
        print("-"*60)
    
    # Weather Commands 
    
    def weather_menu(self):
        """Weather API submenu"""
        while True:
            self.print_header("WEATHER API")
            print("1. Current Weather")
            print("2. 5-Day Forecast")
            print("3. Compare Cities")
            print("4. Back to Main Menu")
            print()
            
            choice = input("Select option (1-4): ").strip()
            
            if choice == "1":
                self.get_current_weather()
            elif choice == "2":
                self.get_weather_forecast()
            elif choice == "3":
                self.compare_cities()
            elif choice == "4":
                break
            else:
                print("Invalid option")
            
            input("\nPress Enter to continue...")
    
    def get_current_weather(self):
        """Get and display current weather"""
        self.print_section("Current Weather")
        city = input("Enter city name: ").strip()
        
        if not city:
            print("City name required")
            return
        
        print(f"\n Fetching weather for {city}...")
        weather = self.api.get_weather(city, use_demo=True)
        
        print(f"\n Location: {weather['city']}, {weather['country']}")
        print(f"  Temperature: {weather['temperature']}°C")
        print(f" Feels Like: {weather['feels_like']}°C")
        print(f"  Weather: {weather['weather']} ({weather['description']})")
        print(f" Humidity: {weather['humidity']}%")
        print(f"  Wind Speed: {weather['wind_speed']} m/s")
        print(f" Pressure: {weather['pressure']} hPa")
        print(f" Updated: {weather['timestamp']}")
        
        if weather.get('demo'):
            print("\n Using demo data")
    
    def get_weather_forecast(self):
        """Get and display weather forecast"""
        self.print_section("5-Day Weather Forecast")
        city = input("Enter city name: ").strip()
        
        if not city:
            print("City name required")
            return
        
        print(f"\n  Fetching forecast for {city}...")
        forecast = self.api.get_weather_forecast(city, days=5, use_demo=True)
        
        print(f"\n 5-Day Forecast for {city.title()}:\n")
        
        for day in forecast:
            print(f"  {day['date']}")
            print(f"      {day['temperature']}°C")
            print(f"      {day['weather']}")
            print(f"     {day['humidity']}%")
            print()
    
    def compare_cities(self):
        """Compare weather in multiple cities"""
        self.print_section("Compare Cities")
        
        cities_input = input("Enter city names (comma-separated): ").strip()
        if not cities_input:
            print("No cities entered")
            return
        
        cities = [c.strip() for c in cities_input.split(',')]
        
        print(f"\n Comparing weather in {len(cities)} cities...\n")
        
        results = []
        for city in cities:
            weather = self.api.get_weather(city, use_demo=True)
            results.append(weather)
        
        print(f"{'City':<20} {'Temp (°C)':<12} {'Weather':<15} {'Humidity':<10}")
        print("-" * 60)
        
        for w in results:
            print(f"{w['city']:<20} {w['temperature']:<12} {w['weather']:<15} {w['humidity']}%")
    
    # Stock Commands 
    
    def stock_menu(self):
        """Stock API submenu"""
        while True:
            self.print_header("STOCK API")
            print("1. Get Stock Quote")
            print("2. View Price History")
            print("3. Compare Stocks")
            print("4. Track Portfolio")
            print("5. Back to Main Menu")
            print()
            
            choice = input("Select option (1-5): ").strip()
            
            if choice == "1":
                self.get_stock_quote()
            elif choice == "2":
                self.view_stock_history()
            elif choice == "3":
                self.compare_stocks()
            elif choice == "4":
                self.track_portfolio()
            elif choice == "5":
                break
            else:
                print("Invalid option")
            
            input("\nPress Enter to continue...")
    
    def get_stock_quote(self):
        """Get and display stock quote"""
        self.print_section("Stock Quote")
        symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()
        
        if not symbol:
            print("Symbol required")
            return
        
        print(f"\n Fetching quote for {symbol}...")
        stock = self.api.get_stock_quote(symbol, use_demo=True)
        
        change_symbol = "🟢" if stock['change'] >= 0 else "🔴"
        
        print(f"\n {stock['symbol']} - {stock['name']}")
        print(f" Price: ${stock['price']}")
        print(f"{change_symbol} Change: ${stock['change']} ({stock['change_percent']}%)")
        print(f" Previous Close: ${stock['previous_close']}")
        print(f" High: ${stock['high']}")
        print(f" Low: ${stock['low']}")
        print(f" Volume: {stock['volume']:,}")
        print(f" Updated: {stock['timestamp']}")
        
        if stock.get('demo'):
            print("\n Using demo data")
    
    def view_stock_history(self):
        """View stock price history"""
        self.print_section("Stock Price History")
        symbol = input("Enter stock symbol: ").strip().upper()
        
        if not symbol:
            print("Symbol required")
            return
        
        try:
            days = int(input("Number of days (1-90, default 30): ").strip() or "30")
            days = max(1, min(days, 90))
        except ValueError:
            days = 30
        
        print(f"\n Fetching {days}-day history for {symbol}...")
        history = self.api.get_stock_history(symbol, days=days, use_demo=True)
        
        print(f"\n Price History for {symbol} (Last {len(history)} days):\n")
        print(f"{'Date':<15} {'Close':<12} {'High':<12} {'Low':<12}")
        print("-" * 60)
        
        for h in history[-10:]: 
            print(f"{h['date']:<15} ${h['close']:<11.2f} ${h['high']:<11.2f} ${h['low']:<11.2f}")
        
        if len(history) > 10:
            print(f"\n... and {len(history) - 10} more days")
    
    def compare_stocks(self):
        """Compare multiple stocks"""
        self.print_section("Compare Stocks")
        
        symbols_input = input("Enter stock symbols (comma-separated): ").strip()
        if not symbols_input:
            print("No symbols entered")
            return
        
        symbols = [s.strip().upper() for s in symbols_input.split(',')]
        
        print(f"\n Comparing {len(symbols)} stocks...\n")
        
        results = []
        for symbol in symbols:
            stock = self.api.get_stock_quote(symbol, use_demo=True)
            results.append(stock)
        
        print(f"{'Symbol':<10} {'Price':<12} {'Change':<15} {'Volume':<15}")
        print("-" * 60)
        
        for s in results:
            change_str = f"${s['change']} ({s['change_percent']}%)"
            print(f"{s['symbol']:<10} ${s['price']:<11.2f} {change_str:<15} {s['volume']:>14,}")
    
    def track_portfolio(self):
        """Track a stock portfolio"""
        self.print_section("Portfolio Tracker")
        
        print("Enter stocks and quantities (format: SYMBOL QUANTITY)")
        print("Example: AAPL 10")
        print("Enter 'done' when finished\n")
        
        portfolio = []
        
        while True:
            entry = input("Stock (or 'done'): ").strip()
            
            if entry.lower() == 'done':
                break
            
            try:
                parts = entry.split()
                if len(parts) != 2:
                    print("Format: SYMBOL QUANTITY")
                    continue
                
                symbol, quantity = parts[0].upper(), int(parts[1])
                portfolio.append({'symbol': symbol, 'quantity': quantity})
                print(f" Added {quantity} shares of {symbol}")
                
            except ValueError:
                print("Invalid quantity")
        
        if not portfolio:
            print("\n No stocks in portfolio")
            return
        
        print("\n Calculating portfolio value...\n")
        
        total_value = 0
        print(f"{'Symbol':<10} {'Quantity':<10} {'Price':<12} {'Value':<12}")
        print("-" * 60)
        
        for item in portfolio:
            stock = self.api.get_stock_quote(item['symbol'], use_demo=True)
            value = stock['price'] * item['quantity']
            total_value += value
            
            print(f"{item['symbol']:<10} {item['quantity']:<10} ${stock['price']:<11.2f} ${value:<11.2f}")
        
        print("-" * 60)
        print(f"{'TOTAL':<32} ${total_value:,.2f}")
    
    # Github Commands 
    
    def github_menu(self):
        """GitHub API submenu"""
        while True:
            self.print_header("GITHUB API")
            print("1. User Profile")
            print("2. User Repositories")
            print("3. Compare Users")
            print("4. Search Trending Repos (demo)")
            print("5. Back to Main Menu")
            print()
            
            choice = input("Select option (1-5): ").strip()
            
            if choice == "1":
                self.get_github_profile()
            elif choice == "2":
                self.get_github_repos()
            elif choice == "3":
                self.compare_github_users()
            elif choice == "4":
                self.trending_repos()
            elif choice == "5":
                break
            else:
                print("Invalid option")
            
            input("\nPress Enter to continue...")
    
    def get_github_profile(self):
        """Get GitHub user profile"""
        self.print_section("GitHub User Profile")
        username = input("Enter GitHub username: ").strip()
        
        if not username:
            print("Username required")
            return
        
        print(f"\n Fetching profile for {username}...")
        user = self.api.get_github_user(username, use_demo=True)
        
        print(f"\n {user['name']} (@{user['username']})")
        if user.get('bio'):
            print(f" {user['bio']}")
        print(f" Location: {user['location']}")
        if user.get('company'):
            print(f" Company: {user['company']}")
        print(f" Public Repos: {user['public_repos']}")
        print(f" Followers: {user['followers']}")
        print(f" Following: {user['following']}")
        print(f" Joined: {user['created_at'][:10]}")
        
        if user.get('demo'):
            print("\n Using demo data")
    
    def get_github_repos(self):
        """Get user's repositories"""
        self.print_section("User Repositories")
        username = input("Enter GitHub username: ").strip()
        
        if not username:
            print(" Username required")
            return
        
        try:
            limit = int(input("Number of repos (default 10): ").strip() or "10")
            limit = max(1, min(limit, 50))
        except ValueError:
            limit = 10
        
        print(f"\n Fetching repositories for {username}...")
        repos = self.api.get_github_repos(username, limit=limit, use_demo=True)
        
        print(f"\n  Top {len(repos)} Repositories:\n")
        
        for i, repo in enumerate(repos, 1):
            print(f"{i}. {repo['name']}")
            print(f"   {repo['description']}")
            print(f"    {repo['stars']} stars | 🍴 {repo['forks']} forks | 💻 {repo['language']}")
            print(f"    {repo['url']}")
            print()
    
    def compare_github_users(self):
        """Compare GitHub users"""
        self.print_section("Compare GitHub Users")
        
        users_input = input("Enter usernames (comma-separated): ").strip()
        if not users_input:
            print("No usernames entered")
            return
        
        usernames = [u.strip() for u in users_input.split(',')]
        
        print(f"\n Comparing {len(usernames)} users...\n")
        
        results = []
        for username in usernames:
            user = self.api.get_github_user(username, use_demo=True)
            results.append(user)
        
        print(f"{'Username':<20} {'Repos':<10} {'Followers':<12} {'Following':<10}")
        print("-" * 60)
        
        for u in results:
            print(f"{u['username']:<20} {u['public_repos']:<10} {u['followers']:<12} {u['following']:<10}")
    
    def trending_repos(self):
        """Show trending repos (demo)"""
        self.print_section("Trending Repositories")
        print("\n Trending Repositories Today:\n")
        
        # Demo trending repos
        trending = [
            {'name': 'awesome-python', 'stars': '150k', 'language': 'Python'},
            {'name': 'tensorflow', 'stars': '180k', 'language': 'Python'},
            {'name': 'react', 'stars': '200k', 'language': 'JavaScript'},
            {'name': 'vue', 'stars': '190k', 'language': 'JavaScript'},
            {'name': 'kubernetes', 'stars': '100k', 'language': 'Go'}
        ]
        
        for i, repo in enumerate(trending, 1):
            print(f"{i}. {repo['name']}")
            print(f"   {repo['stars']} stars | 💻 {repo['language']}")
            print()
        
        print("Demo data - Real trending repos would require GitHub API")
    
    # Main Menu ====================
    
    def main_menu(self):
        """Display and handle main menu"""
        while self.running:
            self.print_header("API WRAPPER - CLI TOOL")
            print("1.  Weather API")
            print("2. Stock API")
            print("3. GitHub API")
            print("4.  Settings")
            print("5. Exit")
            print()
            
            choice = input("Select option (1-5): ").strip()
            
            if choice == "1":
                self.weather_menu()
            elif choice == "2":
                self.stock_menu()
            elif choice == "3":
                self.github_menu()
            elif choice == "4":
                self.settings_menu()
            elif choice == "5":
                self.running = False
                print("\n Goodbye!")
            else:
                print("\n Invalid option. Please try again.")
    
    def settings_menu(self):
        """Settings menu"""
        self.print_header("SETTINGS")
        print("Current Configuration:")
        print(f"  Demo Mode: {self.api.config.get('demo_mode', True)}")
        print(f"  Weather Units: {self.api.config.get('weather_units', 'metric')}")
        print()
        print("To configure API keys, edit 'api_config.json'")
        print()
        
        input("Press Enter to continue...")
    
    def run(self):
        """Start the CLI tool"""
        try:
            self.main_menu()
        except KeyboardInterrupt:
            print("\n\n Interrupted by user. Goodbye!")
            sys.exit(0)


def main():
    """Entry point for CLI tool"""
    cli = CLITool()
    cli.run()


if __name__ == "__main__":
    main()
