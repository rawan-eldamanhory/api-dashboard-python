from api_wrapper import APIWrapper

# Initialize
api = APIWrapper()

# Get weather
weather = api.get_weather("Paris", use_demo=True)
print(f"  {weather['city']}: {weather['temperature']}°C")

# Get stock
stock = api.get_stock_quote("AAPL", use_demo=True)
print(f" AAPL: ${stock['price']}")

# Get GitHub user
user = api.get_github_user("torvalds", use_demo=True)
print(f" {user['username']}: {user['public_repos']} repos")