# 🌤️ Weather App

A lightweight, interactive CLI weather application that provides real-time weather information using the Open-Meteo API with an elegant terminal interface.

## ✨ Features

- **Real-time Weather Data**: Fetch current weather conditions instantly
- **Interactive City Search**: User-friendly questionnaire interface to select cities
- **Beautiful Terminal UI**: Rich formatting with emojis and color-coded information
- **Smart Caching**: Request caching to minimize API calls and improve performance
- **Temperature Display**: Shows current temperature in Celsius
- **Weather Status Icons**: Visual weather indicators with emojis (☀️ ⛅ 🌧️ ⛈️)
- **Comprehensive Weather Codes**: WMO weather code interpretation for accurate descriptions

## 🎯 Supported Weather Conditions

| Code | Condition |
|------|-----------|
| 0 | Clear sky ☀️ |
| 1-3 | Mainly clear, partly cloudy, and overcast ⛅ |
| 61-65 | Rain 🌧️ |
| 95 | Thunderstorm ⛈️ |

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Installation

1. Clone the repository
```bash
git clone https://github.com/mdsiddique05/synent-task6-weatherapp-siddique.git
cd synent-task6-weatherapp-siddique
```

2. Install required dependencies
```bash
pip install requests requests-cache questionary rich
```

### Usage

Run the application:
```bash
python api_test.py
```

1. Enter the city name when prompted
2. The app will fetch the current weather information
3. View the beautifully formatted weather panel with:
   - City name (in green)
   - Current temperature (in cyan)
   - Weather status with emoji (in yellow)

## 📦 Dependencies

- **requests**: HTTP library for API calls
- **requests-cache**: Caching library for optimized requests
- **questionary**: Interactive CLI user interface
- **rich**: Terminal formatting and styling library

## 🔌 API Integration

### APIs Used

1. **Open-Meteo Geocoding API**: Converts city names to geographical coordinates
   - Endpoint: `https://geocoding-api.open-meteo.com/v1/search`
   
2. **Open-Meteo Weather API**: Retrieves current weather data
   - Endpoint: `https://api.open-meteo.com/v1/forecast`

### No API Key Required!
Both APIs are free and require no authentication, making this app completely open-source and accessible.

## 💾 Caching System

The app implements intelligent request caching with a 60-second expiration window:
- Reduces redundant API calls
- Improves response time for repeated queries
- Cache stored in `global_cache.sqlite`

## 🎨 Output Example

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ London                                               ┃
┃ Temperature: 15°C                                    ┃
┃ Status: Mainly clear, partly cloudy ⛅              ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

## 📋 Project Structure

```
synent-task6-weatherapp-siddique/
├── api_test.py              # Main application
├── global_cache.sqlite      # Cached requests database
└── README.md                # This file
```

## 🛠️ How It Works

1. **User Input**: Ask user for city name using questionary
2. **Geocoding**: Use Open-Meteo Geocoding API to get latitude and longitude
3. **Weather Fetch**: Query Open-Meteo Weather API with coordinates
4. **Data Processing**: Parse WMO weather codes and format output
5. **Display**: Present formatted weather information using Rich library

## 📝 Code Highlights

- Efficient API call handling with automatic caching
- Clean separation of weather condition mappings
- Rich panel-based UI for professional appearance
- Error-tolerant city search with single result auto-selection

## 🌐 Live Example

```python
# Input: "New York"
# Output: NYC weather panel with current conditions
```

## 📄 License

This project is open source and available publicly on GitHub.

## 👤 Author

**MD Siddique** - [GitHub Profile](https://github.com/mdsiddique05)

---

**Made with ❤️ for weather enthusiasts**