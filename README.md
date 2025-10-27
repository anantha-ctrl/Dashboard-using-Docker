# 🧭 Flask Dashboard using Docker

A clean, responsive **Flask web dashboard** containerized using **Docker**, built for simplicity, modularity, and modern design.  
Includes multiple pages — **Home**, **About**, **Analytics**, and **Settings** — all mobile and tablet friendly with Bootstrap 5.

---

## 📦 Features

- ⚡ **Lightweight Flask backend**
- 🧱 **Modular page design** (each page has its own route and HTML)
- 🐳 **Dockerized** for easy container deployment
- 🎨 **Bootstrap 5 UI** for responsive design
- 🌍 **Runs locally or in Docker**
- 📊 **Analytics dashboard** with dummy metrics
- ⚙️ **Settings page** with theme and notification preferences

---

## 🗂️ Project Structure

```

simple_dashboard/
│
├── app.py
├── Dockerfile
├── requirements.txt
└── templates/
├── index.html
├── about.html
├── analytics.html
└── settings.html

````

---

## 🧠 Tech Stack

| Layer | Technology |
|-------|-------------|
| Backend | Flask (Python) |
| Frontend | HTML5, Bootstrap 5 |
| Containerization | Docker |
| Styling | CSS + Bootstrap |
| Data | In-memory (no DB required) |

---

## 🛠️ Setup Instructions

### 🔹 Run Locally

```bash
# Clone the repository
git clone https://github.com/your-username/flask-dashboard-docker.git
cd flask-dashboard-docker

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
python app.py
````

Then open 👉 **[http://localhost:5000](http://localhost:5000)**

---

### 🔹 Run with Docker

```bash
# Build Docker image
docker build -t flask-dashboard.

# Run container
docker run -p 5000:5000 flask-dashboard
```

App will be live at 👉 **[http://localhost:5000](http://localhost:5000)**

---

## ⚙️ Future Enhancements

* 🔒 User authentication system
* 📈 Real-time analytics with Chart.js
* 💾 Database integration (SQLite/PostgreSQL)
* 🌓 Dark/Light theme toggle
* 🪄 API integration for live data

---

## 📸 Preview

| Desktop                                                                                   | Mobile                                                                      |
| ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| ![Dashboard Desktop View](https://via.placeholder.com/600x350.png?text=Dashboard+Preview) | ![Mobile View](https://via.placeholder.com/300x500.png?text=Mobile+Preview) |

---

## 🧑‍💻 Author

**Your Name**
📧 [anantha130404@gmail.com](mailto:anantha130404@gmail.com)
🌐 [LinkedIn / Portfolio link]

---

## ⭐ Contribute

You can fix the repo, submit pull requests, or suggest any improvements.
Every contribution helps make this dashboard better!

---

## 📜 License

This project is licensed under the **MIT License** — free to use and modify.

---

### 🐍 Run. 🐳 Build. 🚀 Deploy.

A minimal, modern Flask dashboard that scales from laptop to cloud.

```

