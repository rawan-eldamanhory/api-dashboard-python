# API Wrapper & Dashboard (Python)

A comprehensive Python project that provides a unified interface to multiple APIs (Weather, Stocks, GitHub) with both a CLI tool and interactive web dashboard featuring data visualization.

## Project Overview

This project demonstrates:
- **API Integration** - Multiple REST APIs with unified wrapper
- **CLI Tool** - Interactive command-line interface
- **Web Dashboard** - Flask-based visualization dashboard
- **Data Visualization** - Charts with Plotly and Chart.js
- **RESTful API** - Backend API endpoints
- **Error Handling** - Robust error management
- **Demo Mode** - Test without API keys

## Project Structure

```
api-dashboard/
├── api_wrapper.py          # Core API wrapper class
├── cli_tool.py             # Command-line interface
├── dashboard.py            # Flask web application
├── api_config.json         # API configuration
├── requirements.txt        # Python dependencies
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   ├── index.html         # Main dashboard
│   ├── weather.html       # Weather page
│   ├── stocks.html        # Stocks page
│   └── github.html        # GitHub page
```

## Features

### 1. API Wrapper (api_wrapper.py)
- Unified interface for multiple APIs
- Automatic error handling and retry logic
- Demo mode for testing without keys
- Session management for better performance

### 2. CLI Tool (cli_tool.py)
- Interactive menu-driven interface
- Weather: Current conditions, forecasts, city comparison
- Stocks: Quotes, price history, portfolio tracking
- GitHub: User profiles, repositories, comparisons

### 3. Web Dashboard (dashboard.py)
- Beautiful, responsive interface
- Real-time data visualization
- Interactive charts with Plotly
- RESTful API endpoints

### 4. Data Visualization
- Weather forecasts with line charts
- Stock price candlestick charts
- GitHub language distribution pie charts
- Comparison tables

## Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run CLI Tool
```bash
python cli_tool.py
```

### Step 3: Run Web Dashboard
```bash
python dashboard.py
```

Then open: http://localhost:5000

## Detailed Usage

### CLI Tool

**Start the CLI:**
```bash
python cli_tool.py
```

**Main Menu:**
```
1. Weather API
2. Stock API
3. GitHub API
4. Settings
5. Exit
```

**Weather Commands:**
- Current weather for any city
- 5-day forecast
- Compare multiple cities

**Stock Commands:**
- Real-time stock quotes
- 30-day price history
- Compare multiple stocks
- Track portfolio value

**GitHub Commands:**
- User profiles with stats
- Repository listings
- User comparisons
- Trending repos (demo)

### Web Dashboard

**Start the Server:**
```bash
python dashboard.py
```

**Access Dashboard:**
- Main: http://localhost:5000/
- Weather: http://localhost:5000/weather
- Stocks: http://localhost:5000/stocks
- GitHub: http://localhost:5000/github

**Features:**
- Interactive forms for data input
- Real-time API calls
- Visualizations update automatically
- Responsive design for mobile

### API Wrapper (Programmatic Use)

```python
from api_wrapper import APIWrapper

# Initialize
api = APIWrapper()

# Weather
weather = api.get_weather("London", use_demo=True)
print(f"Temperature: {weather['temperature']}°C")

# Stocks
stock = api.get_stock_quote("AAPL", use_demo=True)
print(f"Price: ${stock['price']}")

# GitHub
user = api.get_github_user("octocat", use_demo=True)
print(f"Repos: {user['public_repos']}")
```

## API Endpoints

The Flask dashboard provides RESTful endpoints:

### Weather Endpoints
```
GET /api/weather/<city>
GET /api/weather/forecast/<city>
```

### Stock Endpoints
```
GET /api/stock/<symbol>
GET /api/stock/history/<symbol>?days=30
```

### GitHub Endpoints
```
GET /api/github/user/<username>
GET /api/github/repos/<username>?limit=10
```

### System Endpoints
```
GET /api/status
```

## What You Learn

### API Integration
✅ Making HTTP requests with requests library
✅ Handling JSON responses
✅ API authentication (headers, tokens, keys)
✅ Error handling for network issues
✅ Rate limiting and delays

### Web Development
✅ Flask web framework basics
✅ RESTful API design
✅ HTML templates with Jinja2
✅ CSS styling and responsive design
✅ JavaScript fetch() API

### Data Visualization
✅ Plotly for interactive charts
✅ Chart.js for simple charts
✅ Line charts (weather forecasts)
✅ Candlestick charts (stock prices)
✅ Pie charts (language distribution)

### CLI Development
✅ Menu-driven interfaces
✅ User input handling
✅ Formatted terminal output
✅ Interactive prompts

### Software Engineering
✅ Class-based design (OOP)
✅ Separation of concerns
✅ Configuration management
✅ Error handling patterns
✅ Code documentation

## Testing

### Test API Wrapper
```bash
python api_wrapper.py
```

### Test CLI Tool
```bash
python cli_tool.py
# Try each menu option
```

### Test Dashboard
```bash
python dashboard.py
# Visit each page in browser
```

## Example Outputs

### CLI Weather Output:
```
Location: London, GB
Temperature: 18.5°C
Feels Like: 17.2°C
Weather: Clouds (scattered clouds)
Humidity: 65%
Wind Speed: 4.1 m/s
```

### CLI Stock Output:
```
AAPL - AAPL Inc.
Price: $180.25
Change: $2.50 (1.41%)
Previous Close: $177.75
High: $182.10
Low: $179.50
Volume: 52,345,100
```

### Dashboard Features:
- Interactive charts that update in real-time
- Responsive design for desktop and mobile
- Color-coded indicators (green/red for stock changes)
- Demo data badges for clarity
  

## 💡 Future Enhancements

Ideas to extend the project:

1. **More APIs**: News, Cryptocurrency, Social Media
2. **Database**: Store historical data in SQLite
3. **Caching**: Redis for API response caching
4. **Authentication**: User login system
5. **Alerts**: Email/SMS notifications for price changes
6. **Export**: Download data as CSV/PDF
7. **Scheduler**: Automated data updates
8. **Mobile App**: React Native version
9. **Docker**: Containerized deployment
10. **Cloud**: Deploy to Heroku/AWS

## API Documentation

### APIWrapper Class

**Methods:**

**Weather:**
- `get_weather(city, use_demo=False)` - Current weather
- `get_weather_forecast(city, days=5, use_demo=False)` - Forecast

**Stocks:**
- `get_stock_quote(symbol, use_demo=False)` - Stock quote
- `get_stock_history(symbol, days=30, use_demo=False)` - Price history

**GitHub:**
- `get_github_user(username, use_demo=False)` - User profile
- `get_github_repos(username, limit=10, use_demo=False)` - Repositories

## Use Cases

1. **Learning Project**: Demonstrate API integration skills
2. **Portfolio**: Showcase web development abilities
3. **Personal Tool**: Track weather, stocks, developers
4. **Teaching**: Educational resource for APIs
5. **Prototype**: Base for larger dashboard projects

## License

This is an educational project - use and modify freely for learning!

## Contributing

This is a learning project, but suggestions welcome!

---

**Built with Python  - Flask - Plotly**

**Demonstrates: API Integration, Web Development, Data Visualization, CLI Tools**
