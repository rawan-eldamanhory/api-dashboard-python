"""
Flask Dashboard - Web interface for API Wrapper
Provides visual dashboard with charts and real-time data
"""

from flask import Flask, render_template, jsonify, request
from api_wrapper import APIWrapper
import json
from datetime import datetime

app = Flask(__name__)
api = APIWrapper()

# Routes

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/weather')
def weather_page():
    """Weather dashboard page"""
    return render_template('weather.html')

@app.route('/stocks')
def stocks_page():
    """Stock dashboard page"""
    return render_template('stocks.html')

@app.route('/github')
def github_page():
    """GitHub dashboard page"""
    return render_template('github.html')

# API Enpoints

@app.route('/api/weather/<city>')
def api_weather(city):
    """Get weather data for a city"""
    try:
        weather = api.get_weather(city, use_demo=True)
        return jsonify(weather)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/weather/forecast/<city>')
def api_weather_forecast(city):
    """Get weather forecast"""
    try:
        forecast = api.get_weather_forecast(city, days=5, use_demo=True)
        return jsonify(forecast)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stock/<symbol>')
def api_stock(symbol):
    """Get stock quote"""
    try:
        stock = api.get_stock_quote(symbol.upper(), use_demo=True)
        return jsonify(stock)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stock/history/<symbol>')
def api_stock_history(symbol):
    """Get stock history"""
    try:
        days = int(request.args.get('days', 30))
        history = api.get_stock_history(symbol.upper(), days=days, use_demo=True)
        return jsonify(history)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/github/user/<username>')
def api_github_user(username):
    """Get GitHub user info"""
    try:
        user = api.get_github_user(username, use_demo=True)
        return jsonify(user)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/github/repos/<username>')
def api_github_repos(username):
    """Get GitHub repositories"""
    try:
        limit = int(request.args.get('limit', 10))
        repos = api.get_github_repos(username, limit=limit, use_demo=True)
        return jsonify(repos)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/status')
def api_status():
    """API status endpoint"""
    return jsonify({
        'status': 'online',
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'demo_mode': api.config.get('demo_mode', True)
    })

# Error Handlers

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

# Main

def main():
    """Run the Flask dashboard"""
    print("="*60)
    print("  API WRAPPER DASHBOARD")
    print("="*60)
    print()
    print("Starting Flask server...")
    print()
    print("Dashboard will be available at:")
    print("  http://localhost:5000")
    print()
    print("Available pages:")
    print("  * Main Dashboard:  http://localhost:5000/")
    print("  * Weather:         http://localhost:5000/weather")
    print("  * Stocks:          http://localhost:5000/stocks")
    print("  * GitHub:          http://localhost:5000/github")
    print()
    print("Press Ctrl+C to stop the server")
    print("="*60)
    print()
    
    app.run(debug=True, host='0.0.0.0', port=5000)


if __name__ == '__main__':
    main()
