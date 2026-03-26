# AI Log

## Prompt 1
Write a minimal Python script that reads orders from a JSON file, fetches weather for each city from the OpenWeatherMap API concurrently using asyncio.gather, and updates the order status to Delayed when the weather main field is Rain, Snow, or Extreme.

## Prompt 2
Add error handling so an invalid city is logged without crashing the script, and load the API key from a .env file instead of hardcoding it.

## Prompt 3
Write a simple personalized apology function for delayed orders, for example: "Hi Alice, your order to New York is delayed due to heavy rain. We appreciate your patience!"
