# Yellow.ai Assignment 2

This project reads order data from `orders.json`, checks the current weather for each city using the OpenWeatherMap API, and updates the order status based on the result.

## Files
- `main.py` - main script
- `orders.json` - sample order data
- `.env` - API key
- `AI_LOG.md` - prompts used while building the solution

## How to run
1. Add your OpenWeatherMap API key in `.env`
2. Run the script:

```bash
python main.py
```

## What the script does
- reads all orders from `orders.json`
- fetches weather for all cities concurrently using `asyncio.gather`
- marks the order as `Delayed` if weather is `Rain`, `Snow`, or `Extreme`
- keeps the order as `Pending` for other valid weather conditions
- adds a personalized apology message for delayed orders
- handles invalid city errors without stopping the full script

## Output
After running the script:
- `orders.json` gets updated
- delayed orders get an `apology_message`
- invalid city errors are shown in the terminal
