# 📰 News Fetcher

A modern and responsive **News Fetcher** application built with **Python**, **Streamlit**, and **NewsAPI**. Search for any topic and instantly browse the latest headlines from trusted news sources around the world.

---

## 📌 Features

* 🔍 Search news by keyword
* 📰 Displays the latest 5 news articles
* 🖼️ Article thumbnail images
* 📅 Publication date
* 🏷️ News source information
* 📖 Direct link to the full article
* 🌙 Modern dark-themed user interface
* ⚡ Fast and responsive Streamlit frontend
* 🔐 Secure API key management using `.env`

---

## 📸 Preview

*(Add a screenshot of your application here.)*

Example:

```
Newsfetcher/
│
├── screenshots/
│     └── homepage.png
```

---

## 🛠️ Technologies Used

* Python 3
* Streamlit
* Requests
* Python Dotenv
* NewsAPI

---

## 📂 Project Structure

```
Newsfetcher/
│
├── app.py              # Streamlit frontend
├── news.py             # Backend logic (optional CLI version)
├── .env                # API Key (not uploaded to GitHub)
├── requirements.txt
├── README.md
└── screenshots/
      └── homepage.png
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/news-fetcher.git
```

---

### 2. Navigate into the project

```bash
cd news-fetcher
```

---

### 3. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

---

### 4. Get a NewsAPI Key

Visit:

https://newsapi.org/

Create a free account and generate your API key.

---

### 5. Create a `.env` file

```env
API_KEY=YOUR_NEWSAPI_KEY
```

---

### 6. Run the application

```bash
python3 -m streamlit run app.py
```

The application will open automatically in your browser.

---

## 🚀 How It Works

1. User enters a keyword.
2. The application sends an HTTP GET request to NewsAPI.
3. NewsAPI returns a JSON response.
4. The JSON is converted into a Python dictionary.
5. The first five articles are extracted.
6. Streamlit displays them as modern news cards with:

   * Image
   * Headline
   * Source
   * Date
   * Read More button

---

## 🔄 Application Workflow

```
User enters keyword
        │
        ▼
Streamlit UI
        │
        ▼
Build API Request
        │
        ▼
Send GET Request
        │
        ▼
NewsAPI
        │
        ▼
JSON Response
        │
        ▼
Python Dictionary
        │
        ▼
Extract Articles
        │
        ▼
Display Beautiful News Cards
```

---

## 📦 API Used

**NewsAPI**

Provides real-time news articles from thousands of trusted publishers worldwide.

Documentation:

https://newsapi.org/docs

---

## 📚 Python Concepts Used

* Variables
* Dictionaries
* Lists
* Loops
* Functions
* HTTP Requests
* JSON Parsing
* Exception Handling
* Environment Variables
* Streamlit Components

---

## 💡 Future Improvements

* 🌎 Country selection
* 🏷️ Category filters (Business, Sports, Technology, Health, etc.)
* 🌙 Light/Dark mode toggle
* ❤️ Bookmark favorite articles
* 🔎 Advanced search options
* 📱 Mobile-friendly responsive layout
* 🔄 Auto-refresh latest headlines
* 🌐 Multi-language support
* 🤖 AI-powered article summaries
* 🎯 Personalized news recommendations

---

## 👨‍💻 Author

**Deepak Saladi**

GitHub: https://github.com/deeepak098

---

## 📜 License

This project is developed for learning and educational purposes.

Feel free to use, modify, and improve it.

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
