# WhatsApp Chat Analyzer 📊

A Streamlit web app that analyzes exported WhatsApp chat files and generates detailed statistics and visualizations — message trends, most active users, word clouds, emoji usage, and daily/monthly activity patterns.

🔗 **Live Demo:** [whatsapp-chat-analyzer-au9f.onrender.com](https://whatsapp-chat-analyzer-au9f.onrender.com/)

> ⚠️ Hosted on Render's free tier — the app sleeps after 15 mins of inactivity, so the first load may take ~30–50 seconds to wake up.

---

## ✨ Features

- **Top Statistics** — total messages, words, media shared, and links shared
- **Monthly & Daily Timeline** — visualize messaging activity over time
- **Activity Map** — most active days of the week and months of the year
- **Most Active Users** — identify top participants in group chats
- **Word Cloud** — visualize frequently used words
- **Most Common Words** — see word frequency breakdown
- **Emoji Analysis** — most used emojis in the chat

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** — web app framework
- **Pandas** — data processing
- **Matplotlib** — visualizations
- **Regex** — chat parsing

---

## 📂 Project Structure

```
whatsapp-chat-analyzer_/
├── app.py              # Main Streamlit app
├── preprocessor.py      # Parses raw WhatsApp chat text into a structured DataFrame
├── helper.py            # Core analysis functions (stats, timelines, wordcloud, etc.)
├── requirements.txt     # Python dependencies
└── README.md
```

---

## 🚀 Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/soumyadeep-polley/whatsapp-chat-analyzer_.git
   cd whatsapp-chat-analyzer_
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in your terminal (usually `http://localhost:8501`).

---

## 📱 How to Use

1. Export your WhatsApp chat:
   - Open the chat (individual or group) → tap the three dots (⋮) → **More** → **Export Chat** → choose **Without Media**
2. Upload the exported `.txt` file into the app.
3. Select a user (or "Overall" for group analysis) from the sidebar.
4. Click **Show Analysis** to view stats and visualizations.

> **Note:** The app is designed for chats exported in 12-hour time format.

---

## ☁️ Deployment

This app is deployed on [Render](https://render.com) as a Web Service with the following configuration:

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

---

## 🔒 Privacy

No chat data is stored on the server. All processing happens in-memory during your session.

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repo, make changes, and submit a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
