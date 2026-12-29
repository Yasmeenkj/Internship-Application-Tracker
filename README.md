# 🎓 Internship Application Tracker

\<p align="center">   \<img src="[https://capsule-render.vercel.app/api?type=rect&color=0:080B16,100:26345C&height=180&section=header&text=INTERNSHIP%20TRACKER&fontSize=38&fontColor=E5C98B&fontAlignY=45&desc=YOUR%20CAREER%20JOURNEY%2C%20ORGANIZED&descSize=14&descColor=C9D1F0](https://capsule-render.vercel.app/api?type=rect\&color=0:080B16,100:26345C\&height=180\&section=header\&text=INTERNSHIP%20TRACKER\&fontSize=38\&fontColor=E5C98B\&fontAlignY=45\&desc=YOUR%20CAREER%20JOURNEY%2C%20ORGANIZED\&descSize=14\&descColor=C9D1F0)" width="100%" /> \</p>

\<p align="center">   \<strong>A simple and organized platform to manage internship applications, track progress, and stay on top of career opportunities.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/HTML-CSS-E34F26?style=for-the-badge&logo=html5&logoColor=white](https://img.shields.io/badge/HTML-CSS-E34F26?style=for-the-badge\&logo=html5\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Status-Completed-9B7CFF?style=for-the-badge](https://img.shields.io/badge/Status-Completed-9B7CFF?style=for-the-badge)" /> \</p>

---

## 📌 About the Project

Applying for multiple internships can become difficult to manage. Keeping track of application statuses, deadlines, company details, and follow-ups across different platforms can lead to missed opportunities.

**Internship Application Tracker** is a Python-based web application designed to help students organize their internship search in one place.

It provides a centralized dashboard to manage applications, monitor progress, receive follow-up reminders, and discover internship opportunities.

## ✨ Key Features

- 🔐 **User Authentication** – Registration and login functionality.
- 📊 **Personal Dashboard** – View and manage internship applications.
- 📝 **Application Management** – Add and update application details.
- 📌 **Status Tracking** – Track Applied, Interview, Offer, and Rejected statuses.
- 🔔 **Follow-up Reminders** – Keep track of important follow-up dates.
- 🔎 **Company Finder** – Generate targeted searches for company career pages and internship opportunities.
- 📥 **CSV Export** – Export application records for external use.
- 💾 **SQLite Database** – Persist application and account data locally.

## 🖥️ Application Screenshots

### 1. Dashboard

\<img src="[https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker.png?raw=true](https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker.png?raw=true)" width="100%" alt="Internship Tracker Dashboard" />

### 2. Application Management

\<img src="[https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker1.png?raw=true](https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker1.png?raw=true)" width="100%" alt="Application Management" />

### 3. Application Tracking

\<img src="[https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker2.png?raw=true](https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker2.png?raw=true)" width="100%" alt="Internship Application Tracking" />

### 4. Company Finder

\<img src="[https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker3.png?raw=true](https://github.com/Yasmeenkj/Internship-Application-Tracker/blob/main/internshiptracker3.png?raw=true)" width="100%" alt="Company Finder" />

## 🛠️ Technology Stack

| Technology         | Purpose                    |
| ------------------ | -------------------------- |
| Python             | Backend logic and server   |
| SQLite             | Database management        |
| HTML               | Web page structure         |
| CSS                | User interface and styling |
| JavaScript         | Client-side interactions   |
| Python HTTP Server | Web server implementation  |

## 🏗️ Architecture Overview

```text
             USER
               |
               v
       WEB APPLICATION
               |
       +-------+--------+
       |                |
       v                v
 Authentication    Application
                    Management
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
          Status      Reminders    Company
          Tracking                 Finder
             |
             v
        SQLite Database
             |
             v
         CSV Export
```

## 📂 Project Structure

```text
Internship-Application-Tracker/
│
├── app.py                  # Command-line application
├── web.py                  # Web application and server
├── applications.db         # SQLite database (created locally)
│
├── internshiptracker.png
├── internshiptracker1.png
├── internshiptracker2.png
├── internshiptracker3.png
│
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- Git
- VS Code or any Python-supported editor

### 1. Clone the Repository

```bash
git clone https://github.com/Yasmeenkj/Internship-Application-Tracker.git
```

### 2. Navigate to the Project

```bash
cd Internship-Application-Tracker
```

### 3. Run the Web Application

```bash
py web.py
```

### 4. Open in Your Browser

```text
http://127.0.0.1:8000
```

Register an account and log in to start managing internship applications.

### 5. Run the Command-Line Version

```bash
py app.py
```

## 🔄 Application Workflow

1. Register a new user account.
2. Log in to the application.
3. Add internship opportunities with company and role details.
4. Update application statuses as progress changes.
5. Monitor follow-up dates and deadlines.
6. Explore company career-page searches.
7. Export application records as CSV when needed.

## 🔮 Future Enhancements

- Email notifications for upcoming deadlines.
- Calendar integration for interviews.
- Advanced application analytics.
- AI-powered resume and job-description matching.
- Automated internship opportunity discovery.

## 👩‍💻 Author

**Yasmeen KJ**

Aspiring AI/ML Engineer | Information Technology Student

- GitHub: [@Yasmeenkj](https://github.com/Yasmeenkj)
- Portfolio: [Yasmeen | AI & Technology Portfolio](https://github.com/Yasmeenkj/yasmeen-portfolio)

---

\<p align="center">
&#x20; \<strong>Built with curiosity, consistency, and a passion for technology. ✨\</strong>
\</p>

