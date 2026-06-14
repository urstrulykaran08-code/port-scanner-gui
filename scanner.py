import customtkinter as ctk
from tkinter import messagebox, scrolledtext
import socket
import threading
from datetime import datetime
import concurrent.futures

COMMON_PORTS = {
    20: "FTP-Data", 21: "FTP", 22: "SSH",
    23: "Telnet", 25: "SMTP", 53: "DNS",
    67: "DHCP", 69: "TFTP", 80: "HTTP",
    88: "Kerberos", 110: "POP3", 111: "RPC",
    123: "NTP", 135: "MSRPC", 137: "NetBIOS",
    138: "NetBIOS", 139: "NetBIOS-SSN",
    143: "IMAP", 161: "SNMP", 389: "LDAP",
    443: "HTTPS", 445: "SMB", 465: "SMTPS",
    500: "IKE", 512: "Rexec", 513: "Rlogin",
    514: "Syslog", 587: "SMTP", 636: "LDAPS",
    873: "Rsync", 902: "VMware", 993: "IMAPS",
    995: "POP3S", 1080: "SOCKS", 1194: "OpenVPN",
    1433: "MSSQL", 1434: "MSSQL-Mon",
    1521: "OracleDB", 1723: "PPTP",
    2049: "NFS", 2222: "SSH-Alt",
    2375: "Docker", 2376: "Docker-SSL",
    3000: "Node/Grafana", 3306: "MySQL",
    3389: "RDP", 4444: "Metasploit",
    5000: "Flask", 5432: "PostgreSQL",
    5555: "ADB", 5601: "Kibana",
    5900: "VNC", 5985: "WinRM",
    6379: "Redis", 6443: "Kubernetes",
    7001: "WebLogic", 8000: "HTTP-Alt",
    8080: "HTTP-Alt", 8443: "HTTPS-Alt",
    8888: "Jupyter", 9000: "PHP-FPM",
    9090: "Prometheus", 9200: "Elasticsearch",
    10000: "Webmin", 11211: "Memcached",
    15672: "RabbitMQ", 27017: "MongoDB",
    50070: "Hadoop"
}

def scan_port(target_ip, port):
    
    """Ultra-fast single port scan"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2.0)  
        result = s.connect_ex((target_ip, port))
        s.close()
        return port, result == 0, COMMON_PORTS.get(port, f"Port {port}")
    except:
        return port, False, COMMON_PORTS.get(port, f"Port {port}")
    
def grab_banner(ip, port):
    """Try to grab service banner from open port"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3.0)  
        s.connect((ip, port))
        
        
        if port == 80 or port == 8080 or port == 8443:
            s.send(b"HEAD / HTTP/1.0\r\n\r\n")  # http request
        elif port == 21:
            pass  
        elif port == 22:
            pass  
        else:
            s.send(b"\r\n")  
        
        banner = s.recv(1024).decode(errors="ignore").strip()
        s.close()
        
       
        banner = banner.split("\n")[0][:50]
        return banner
        
    except:
        return None  # No banner available

class PortScannerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        
        self.title("Advanced Port Scanner")
        self.geometry("800x600")
        

        ctk.set_appearance_mode("dark")  
        ctk.set_default_color_theme("blue")  
        
        
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        
        self.header_label = ctk.CTkLabel(
            self.main_frame, 
            text="🔍 Port Scanner", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.header_label.pack(pady=(0, 20))
        
        
        self.target_label = ctk.CTkLabel(
            self.main_frame, 
            text="Target IP Address or Hostname:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.target_label.pack(anchor="w", pady=(0, 5))
        
        self.target_entry = ctk.CTkEntry(
            self.main_frame, 
            placeholder_text="e.g., 192.168.1.1",
            width=400,
            height=35
        )
        self.target_entry.pack(pady=(0, 15))
        
        
        self.port_label = ctk.CTkLabel(
            self.main_frame, 
            text="Port Selection Mode:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.port_label.pack(anchor="w", pady=(0, 5))
        
        # Create frame for radio buttons
        self.port_mode_frame = ctk.CTkFrame(self.main_frame)
        self.port_mode_frame.pack(fill="x", pady=(0, 10))
        
        self.port_mode = ctk.StringVar(value="standard")
        
        self.standard_radio = ctk.CTkRadioButton(
            self.port_mode_frame, 
            text="Standard Ports (21+ ports)", 
            variable=self.port_mode, 
            value="standard",
            command=self.on_port_mode_change
        )
        self.standard_radio.pack(side="left", padx=(0, 20))
        
        self.custom_radio = ctk.CTkRadioButton(
            self.port_mode_frame, 
            text="Custom Port Range", 
            variable=self.port_mode, 
            value="custom",
            command=self.on_port_mode_change
        )
        self.custom_radio.pack(side="left")
        
        
        self.custom_frame = ctk.CTkFrame(self.main_frame)
        
        self.start_port_label = ctk.CTkLabel(self.custom_frame, text="Start Port:")
        self.start_port_label.pack(side="left", padx=(0, 10))
        
        self.start_port_entry = ctk.CTkEntry(self.custom_frame, width=100, placeholder_text="1")
        self.start_port_entry.pack(side="left", padx=(0, 20))
        
        self.end_port_label = ctk.CTkLabel(self.custom_frame, text="End Port:")
        self.end_port_label.pack(side="left", padx=(0, 10))
        
        self.end_port_entry = ctk.CTkEntry(self.custom_frame, width=100, placeholder_text="1024")
        self.end_port_entry.pack(side="left")
        
        #Scan Button
        self.scan_button = ctk.CTkButton(
            self.main_frame, 
            text="🚀 Start Scan", 
            command=self.start_scan,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#2E8B57",
            hover_color="#205E3C"
        )
        self.scan_button.pack(pady=(15, 10))
        
        #Progress Label
        self.progress_label = ctk.CTkLabel(
            self.main_frame, 
            text="Ready to scan",
            font=ctk.CTkFont(size=12)
        )
        self.progress_label.pack(pady=(0, 10))
        
        #Results Text Area
        self.results_text = scrolledtext.ScrolledText(
            self.main_frame, 
            wrap='word', 
            height=20,
            bg="#1e1e1e",
            fg="#00ff00",
            font=("Consolas", 11),
            insertbackground="white"
        )
        self.results_text.pack(fill="both", expand=True, pady=(10, 0))
        
        # Configure text colors
        self.results_text.tag_config("open", foreground="#00ff00")
        self.results_text.tag_config("closed", foreground="#ff4444")
        self.results_text.tag_config("error", foreground="#ffff00")
        self.results_text.tag_config("info", foreground="#00aaff")
        
        # Initially hide custom port inputs
        self.custom_frame.pack_forget()
    
    def on_port_mode_change(self):
        """Show/hide custom port inputs based on selection"""
        if self.port_mode.get() == "custom":
            self.custom_frame.pack(fill="x", pady=(5, 10))
        else:
            self.custom_frame.pack_forget()
    
    def update_results(self, message, tag=None):
        """Thread-safe way to update results text area"""
        self.after(0, lambda: self._update_results_threadsafe(message, tag))
    
    def _update_results_threadsafe(self, message, tag):
        """Actual update method called from main thread"""
        self.results_text.insert('end', message + "\n", tag)
        self.results_text.see('end')
    
    def update_progress(self, text):
        """Thread-safe progress update"""
        self.after(0, lambda: self.progress_label.configure(text=text))
    
    def start_scan(self):
        """Validate input and start the scan"""
        target = self.target_entry.get().strip()
        
        if not target:
            messagebox.showerror("Error", "Please enter a target IP or hostname")
            return
        
        # Disable scan button during scan
        self.scan_button.configure(state="disabled", text="🔄 Scanning...")
        self.progress_label.configure(text="Scanning in progress...")
        
        # Clear previous results
        self.results_text.delete(1.0, 'end')
        
        # Add header
        self.update_results("=" * 70, "info")
        self.update_results(f"🔍 PORT SCAN REPORT", "info")
        self.update_results(f"Target: {target}", "info")
        self.update_results(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", "info")
        self.update_results("=" * 70, "info")
        self.update_results("")
        
        # Run scan in separate thread
        scan_thread = threading.Thread(target=self.run_scan, args=(target,), daemon=True)
        scan_thread.start()
    
    def run_scan(self, target):
        open_ports = []
        """Execute the FAST multi-threaded port scan"""
        try:
            # Resolve hostname to IP
            try:
                target_ip = socket.gethostbyname(target)
                self.update_results(f"[*] Resolved {target} → {target_ip}", "info")
                self.update_results("")
            except socket.gaierror:
                self.update_results(f"[!] Error: Could not resolve hostname '{target}'", "error")
                self.finish_scan()
                return
            
            # Determine ports to scan
            ports_to_scan = []
            
            if self.port_mode.get() == "standard":
                ports_to_scan = list(COMMON_PORTS.keys())
                self.update_results(f"[*] Scanning 20+ common ports...", "info")
            else:
                # Custom port range
                try:
                    start_port = int(self.start_port_entry.get())
                    end_port = int(self.end_port_entry.get())
                    
                    if start_port < 1 or end_port > 65535 or start_port > end_port:
                        raise ValueError
                    
                    ports_to_scan = list(range(start_port, min(end_port + 1, start_port + 1000)))  # Limit to 1000 for speed
                    self.update_results(f"[*] Scanning custom range: {start_port}-{min(end_port, start_port+999)} ({len(ports_to_scan)} ports)", "info")
                except ValueError:
                    self.update_results("[!] Error: Invalid port range. Please use numbers between 1-65535", "error")
                    self.finish_scan()
                    return
            
            self.update_results("")
            self.update_results("-" * 70)
            self.update_results("PORT     STATE    SERVICE", "info")
            self.update_results("-" * 70)
            
            # FAST MULTI-THREADED SCAN (completes in <60 seconds)
            open_ports_count = 0
            total_ports = len(ports_to_scan)
            
            with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
                # Submit all port scans
                future_to_port = {
                    executor.submit(scan_port, target_ip, port): port 
                    for port in ports_to_scan
                }
                
                completed = 0
                for future in concurrent.futures.as_completed(future_to_port):
                    port = future_to_port[future]
                    try:
                        port_num, is_open, service = future.result()
                        completed += 1
                        
                        # Format output
                        port_display = f"{port_num:<6}"
                        service_display = service[:20].ljust(20)
                        
                        if is_open:
                            banner = grab_banner(target_ip, port_num)

                            if banner:
                                self.update_results(
                                    f"{port_num:<6}{'OPEN':<8}{service[:20].ljust(20)} | {banner}",
                                    "open"
                                )
                            else:
                                self.update_results(
                                    f"{port_num:<6}{'OPEN':<8}{service[:20].ljust(20)} | No banner",
                                    "open"
                                )
                            open_ports_count +=1
                        else:
                            continue
                            
                            
                    
                        # Update progress
                        self.update_progress(f"Scanned {completed}/{total_ports} ports... ({completed*100//total_ports}%)")
                        
                    except Exception as e:
                        self.update_results(f"{port:<6} ERROR     {str(e)[:20]}", "error")
            
            # Display summary
            self.update_results("")
            self.update_results("=" * 70, "info")
            self.update_results(f"✅ Scan Complete!", "info")
            self.update_results(f"📊 Total ports scanned: {total_ports}", "info")
            if open_ports_count > 0:
                self.update_results(f"🔓 Open ports: {open_ports_count}", "open")
                if is_open:
                    open_ports.append(port_num)
                    self.update_result(f"🗒️ Open ports :{','.join(map(str,sorted(open_ports)))}","open")
            else:
                self.update_results(f"🔒 No open ports found", "info")
            self.update_results(f"⏱️  Finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", "info")
            self.update_results("=" * 70, "info")
            
            # Show completion message box
            self.after(0, lambda: messagebox.showinfo("Scan Complete", 
                f"Lightning-fast scan completed!\n\nOpen ports found: {open_ports_count}"))
            
        except Exception as e:
            self.update_results(f"[!] Unexpected error: {str(e)}", "error")
        
        finally:
            self.finish_scan()
    
    def finish_scan(self):
        def reset():
            self.scan_button.configure(state="normal", text="🚀 Start Scan")
            self.progress_label.configure(text="Scan complete!")
        self.after(0, reset)

if __name__ == "__main__":
    app = PortScannerApp()
    app.mainloop()