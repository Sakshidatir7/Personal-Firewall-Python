# 🔥 Personal Firewall using Python

A simple Personal Firewall application developed in Python that monitors incoming TCP connections and filters them based on user-defined IP blocking rules. This project demonstrates the fundamentals of network security, socket programming, logging, and firewall rule management.

---

## 📌 Project Overview

The Personal Firewall is a lightweight Python-based application designed to simulate the basic functionality of a firewall. It listens for incoming client connections, checks whether the client's IP address is blocked, and either accepts or rejects the connection. All connection attempts are recorded in a log file for monitoring purposes.

This project was developed as part of a **Cyber Security Internship** to understand the concepts of firewall implementation and network security.

---

## 🎯 Objectives

- Monitor incoming TCP connections.
- Block or allow clients based on IP addresses.
- Store firewall rules in a configuration file.
- Log all connection attempts.
- Provide a simple command-line interface for managing firewall rules.

---

## ✨ Features

- ✅ Block IP addresses
- ✅ Unblock IP addresses
- ✅ Persistent firewall rules using JSON
- ✅ Connection logging with timestamps
- ✅ Multi-threaded server
- ✅ Menu-driven interface
- ✅ Simple and modular code structure

---

## 🛠️ Technologies Used

- Python 3.x
- Socket Programming
- Threading
- JSON
- File Handling

---

## 📂 Project Structure

```
PersonalFirewall/
│
├── config/
│   └── rules.json
│
├── firewall/
│   ├── logger.py
│   ├── menu.py
│   ├── rule_manager.py
│   └── server.py
│
├── logs/
│   └── firewall.log
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Personal-Firewall-Python.git
```

Move into the project directory:

```bash
cd Personal-Firewall-Python
```

(Optional) Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Start the firewall:

```bash
python main.py
```

The firewall will begin listening on the configured port.

Example:

```
Firewall running on port 9090

===== Firewall Menu =====

1. Block IP
2. Unblock IP
3. Exit
```

---

## 🧪 Testing

You can connect to the firewall using another terminal or a simple Python client.

If the client's IP is blocked:

```
Blocked 127.0.0.1
```

If the client is allowed:

```
Connection Accepted
```

---

## 📜 Log File

Every connection attempt is stored in:

```
logs/firewall.log
```

Example:

```
2026-07-19 17:20:11 | 127.0.0.1 | ALLOWED
2026-07-19 17:21:30 | 127.0.0.1 | BLOCKED
```

---

## 📖 Learning Outcomes

Through this project, I gained practical knowledge of:

- Firewall concepts
- TCP/IP communication
- Socket programming
- Multi-threading in Python
- Network security basics
- Logging and configuration management

---

## 🚀 Future Enhancements

- GUI using Tkinter or PyQt
- Port-based filtering
- Domain name blocking
- Real-time traffic monitoring
- User authentication
- Windows Firewall integration
- Email alerts for blocked connections

---

## 📸 Screenshots

Add screenshots here after running the project.

Example:

- Firewall Menu
- Blocking an IP
- Allowed Connection
- Blocked Connection
- Log File Output

---

## 👩‍💻 Author

**Sakshi Datir**

Cyber Security Intern

---

## 📄 License

This project is developed for educational and internship purposes only.
