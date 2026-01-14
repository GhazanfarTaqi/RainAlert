# 🌦️ Rain Alert System (Python)

A simple and beginner-friendly **Python automation project** that checks the weather forecast using the **OpenWeather API** and sends an **email alert** if rain is expected in the next few hours.

Perfect for learning how to work with **APIs, environment variables, and email automation** in Python 🚀

---

## 📌 Features

- 🌍 Fetches real-time weather forecast data using the **OpenWeather API**
- 🌧️ Checks upcoming weather conditions to detect rain
- 📧 Sends automated email alerts via **Gmail SMTP**
- 🔐 Uses environment variables for secure credential management
- 🪶 Lightweight, clean, and beginner-friendly codebase

---

## 🛠️ Technologies Used

- 🐍 Python  
- ☁️ OpenWeather API  
- 📬 SMTP (Gmail)  
- 📦 requests  
- 🔑 python-dotenv  

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/RainCheck.git
cd RainCheck
```
### 2️⃣ Install Dependencies
```bash
pip install requests python-dotenv
```
### 3️⃣ Create a .env File


Create a .env file in the root directory and add:
```bash
openWeather_api_key=YOUR_OPENWEATHER_API_KEY
myEmail=YOUR_GMAIL_ADDRESS
googlePass=YOUR_GMAIL_APP_PASSWORD
```
### 4️⃣ Configure Location (Optional)

In main.py, change the city name:
```bash
parameter = {
    "q": "Toba Tek Singh",
    "appid": api_key,
    "cnt": 4
}
```

## License

[@ghazanfartaqi](https://github.com/GhazanfarTaqi)