# Weather App with Live OpenWeather API

## Project 05 – Python Programming

A command-line weather application that connects to the OpenWeather API to show live weather conditions and a five-day forecast for a city.

## Features

- Live city weather using the OpenWeather Current Weather API.
- Temperature in Celsius.
- Humidity percentage.
- Weather description.
- Wind speed.
- Five-day forecast with date, temperature, and condition.
- Handles unknown cities, invalid API keys, and network errors.
- Uses a 10-second request timeout.
- Caches successful results for 10 minutes to reduce repeated API calls.
- Reads the API key from a `.env` file instead of hard-coding it.

## Project files

- `weather_app.py` — complete Python application.
- `requirements.txt` — required Python packages.
- `.env.example` — example environment-variable file; contains no real key.
- `.gitignore` — prevents `.env` and virtual-environment files from being committed.
- `README.md` — project setup and usage instructions.

## Requirements

- Python 3.9 or newer.
- Internet connection.
- A free OpenWeather account and API key.
- `requests` and `python-dotenv` Python packages.

## 1. Get an OpenWeather API key

1. Create an account at the official OpenWeather website: https://openweathermap.org/.
2. Open your API keys page.
3. Copy your API key.
4. A newly created key may take some time (sometimes up to a couple of hours) to become active.

Never share your API key publicly.

## 2. Set up the project

Open a terminal in the project folder.

### Optional: create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install the required packages

```bash
pip install -r requirements.txt
```

## 3. Create your `.env` file

1. Make a copy of `.env.example`.
2. Rename the copy to `.env` (the filename must be exactly `.env`, not `.env.txt`).
3. Open `.env` and replace the placeholder with your own API key:

```env
OPENWEATHER_KEY=paste_your_own_api_key_here
```

Do not add quotation marks around the key.

The real `.env` file is ignored by Git. Do not upload it to GitHub or include it when sharing the project. The ZIP package intentionally contains only `.env.example`, not a real API key.

## 4. Run the app

```bash
python weather_app.py
```

If your computer uses `python3`, run:

```bash
python3 weather_app.py
```

Enter a city name, for example:

```text
City: London
```

The app displays current conditions and a five-day forecast. Press Enter at the city prompt to exit.

## Example display

The values below are illustrative. Your app retrieves live values when you run it with a valid API key.

```text
--- Current Weather ---
City        : London
Temperature : 18.5 °C
Humidity    : 65%
Condition   : Light Rain
Wind speed  : 3.2 m/s

--- Five-Day Forecast ---
Date          Temp (°C)  Condition
------------------------------------------------
2026-12-29         18.5  Light Rain
2026-12-30         17.2  Clouds
2026-12-31         16.8  Clear Sky
```

## API endpoints used

- Current weather: `https://api.openweathermap.org/data/2.5/weather`
- Five-day forecast: `https://api.openweathermap.org/data/2.5/forecast`

The program sends the city (`q`), API key (`appid`), and `units=metric` as request parameters. The API returns JSON, which the program reads to display the weather information.

## Error handling

- HTTP 404: city not found; check the spelling.
- HTTP 401: API key is invalid or not active yet.
- Other HTTP errors: the program displays the status code.
- Timeout/network problems: the program displays a helpful message instead of crashing.
- Missing API key: the program explains how to create the `.env` file.
- Missing JSON fields: safe `.get()` lookups prevent common missing-field errors.

## API request caching

Successful weather results are cached in memory for 10 minutes. If you request the same city again during that period, the app reuses the cached result instead of making two more API calls. The cache clears when the program exits.

## Test checklist

Test with at least five different cities, for example:

1. London
2. Chennai
3. Coimbatore
4. Mumbai
5. Delhi

Also test:

- An unknown city name.
- An empty city input to quit.
- A missing API key.
- An invalid API key (then restore your valid key).
- A network interruption.

Take a screenshot of a real successful result for your project submission. Do not use the illustrative values in this README as proof of a live API result.

## Protecting your API key

- The key is stored only in `.env`.
- `python-dotenv` loads it into the environment at runtime.
- `.gitignore` excludes `.env` from Git.
- `.env.example` contains only a placeholder.
- Before pushing to GitHub, run `git status` and confirm `.env` is not listed.

If a real key is accidentally published, revoke it in your OpenWeather account and create a new one.

## Submission checklist

- Share the Python source code and README without your API key.
- Include a screenshot showing a real weather result.
- Include a short note explaining that `.env` is excluded from Git using `.gitignore`.
