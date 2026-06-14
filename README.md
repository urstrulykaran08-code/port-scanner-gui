# 🔍 Advanced Port Scanner

A high-performance, multi-threaded network port scanner with a modern GUI interface. Built with Python for cybersecurity professionals and network administrators.

## ✨ Features

- ⚡ **Lightning Fast** - Scans 100+ ports in under 60 seconds using multi-threading
- 🎨 **Modern GUI** - Dark-themed interface built with CustomTkinter
- 🔍 **Service Detection** - Identifies 100+ common services and their ports
- 📡 **Banner Grabbing** - Captures service banners from HTTP, FTP, SSH, and more
- 📊 **Real-time Progress** - Live progress tracking with percentage updates
- 🎯 **Flexible Scanning** - Choose between common ports or custom port ranges
- 🚀 **Concurrent Scanning** - 100 parallel threads for maximum performance

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- tkinter 8.6.15 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/urstrulykaran08/port-scanner.git
cd port-scanner
Step 2: Install Dependencies
bash
pip install customtkinter
Step 3: Run the Scanner
bash
python port_scanner.py
📖 Usage Guide
Basic Scan
Enter Target - IP address (e.g., 192.168.1.1) or hostname (e.g., google.com)

Select Port Mode:

Standard Ports - Scans 100+ common ports (HTTP, SSH, FTP, etc.)

Custom Range - Define your own port range (1-65535, max 1000 ports for speed)

Click "Start Scan" - Watch real-time results appear

Review Results - Open ports, services, and banners displayed with color coding

Example Output
text
======================================================================
🔍 PORT SCAN REPORT
Target: scanme.nmap.org
Started at: 2024-01-15 14:30:22
======================================================================

PORT     STATE    SERVICE             | BANNER
----------------------------------------------------------------------
22       OPEN     SSH                 | OpenSSH 7.2p2 Ubuntu 4ubuntu2.10
80       OPEN     HTTP                | Apache/2.4.18 (Ubuntu)
443      OPEN     HTTPS               | nginx/1.10.3

======================================================================
✅ Scan Complete!
📊 Total ports scanned: 105
🔓 Open ports found: 3
🗒️ Open port list: 22, 80, 443
⏱️ Finished at: 2024-01-15 14:30:45
======================================================================
🎯 Supported Services (100+ Common Ports)
Port	Service	Port	Service	Port	Service
21	FTP	80	HTTP	443	HTTPS
22	SSH	110	POP3	445	SMB
23	Telnet	139	NetBIOS	3306	MySQL
25	SMTP	143	IMAP	3389	RDP
53	DNS	161	SNMP	5432	PostgreSQL
...and 90+ more!					
🏗️ Technical Architecture
Multi-threading: Uses concurrent.futures.ThreadPoolExecutor with 100 workers

Socket Timeout: 2-second timeout per port for optimal speed

Banner Grabbing: Protocol-specific requests for HTTP/FTP/SSH services

GUI Framework: CustomTkinter for modern, cross-platform interface

Thread Safety: All GUI updates are thread-safe using after() method

📁 Project Structure
text
port-scanner/
├── port_scanner.py      # Main application file
├── README.md            # Documentation
└── requirements.txt     # Dependencies
🔒 Legal Disclaimer
⚠️ Important: This tool is designed for educational purposes and authorized security testing only.

Only scan systems you own or have explicit permission to test

Unauthorized port scanning may violate laws and network policies

The author assumes no liability for misuse of this software

🚀 Future Enhancements
Export results to CSV/JSON/PDF

Service version detection (deep banner grabbing)

Scan speed configuration (adjustable thread count)

Live graph visualization of open ports

Save/load scan configurations

Port knocking simulation

OS fingerprinting

🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

Fork the repository

Create your feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

📝 License
This project is licensed under the MIT License - see the LICENSE file for more details.

📧 Contact
Karan Sodari - @Memy968051 - urstrulykaran08@gmail.com

Project Link: https://github.com/yourusername/port-scanner

🙏 Acknowledgments

Python socket library documentation

CustomTkinter development team

Nmap project for service port inspiration

Cybersecurity community for testing and feedback

⭐ Star this repository if you found it useful!


