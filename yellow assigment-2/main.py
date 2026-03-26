import asyncio
import json
import os
from urllib import error, parse, request


DELAY_TYPES = ["Rain", "Snow", "Extreme"]


def load_env():
    if not os.path.exists(".env"):
        return

    with open(".env", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        if key not in os.environ:
            os.environ[key] = value


def read_orders():
    with open("orders.json", "r", encoding="utf-8") as file:
        return json.load(file)


def write_orders(data):
    with open("orders.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def apology_message(customer, city, weather_text):
    name = customer.split()[0]
    return f"Hi {name}, your order to {city} is delayed due to {weather_text.lower()}. We appreciate your patience!"


def get_weather(city, api_key):
    params = parse.urlencode({"q": city, "appid": api_key})
    url = f"https://api.openweathermap.org/data/2.5/weather?{params}"

    with request.urlopen(url, timeout=20) as response:
        data = response.read().decode("utf-8")
        return json.loads(data)


async def update_one_order(order, api_key):
    order["status"] = "Pending"
    if "apology_message" in order:
        del order["apology_message"]

    try:
        weather_data = await asyncio.to_thread(get_weather, order["city"], api_key)
        weather_main = weather_data["weather"][0]["main"]
        weather_text = weather_data["weather"][0]["description"]

        if weather_main in DELAY_TYPES:
            order["status"] = "Delayed"
            order["apology_message"] = apology_message(order["customer"], order["city"], weather_text)

    except error.HTTPError as e:
        if e.code == 404:
            print(f"Error: city '{order['city']}' was not found.")
        else:
            print(f"Error processing city '{order['city']}': HTTP {e.code}")
    except Exception as e:
        print(f"Error processing city '{order['city']}': {e}")

    return order


async def main():
    load_env()
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key or api_key == "your_openweathermap_api_key_here":
        raise ValueError("Set a valid OPENWEATHER_API_KEY in the .env file before running the script.")

    orders = read_orders()
    tasks = []

    for order in orders:
        tasks.append(update_one_order(order, api_key))

    result = await asyncio.gather(*tasks)
    write_orders(result)

    print("Processing complete.")
    for order in result:
        print(json.dumps(order, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
