import socket
import ipaddress
from rich.console import Console

console = Console()

port = 5555
network = ipaddress.ip_network("192.168.1.1/24", strict=False)

def scanner():
    x = 0
    console.print("[bold red]Scanning The Network To Show Vulnerable Devices 'press ctrl+c to stop scanning'[/bold red]")
    for ip in network.hosts():
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        ip = str(ip)
        s.settimeout(0.5)
        
        console.print(f"[yellow]Scanning {ip}[/yellow]")
        try:
            m = s.connect_ex((ip,port))
            s.close()
        
            if m == 0:
               console.print(f"[bold cyan]Vulnerable Device --> {ip}:{port}[/bold cyan]")
               x += 1
        except KeyboardInterrupt :
             break   
    console.print(f"[bold magenta]Numbers Of Vulnerable Devices:{x}[/bold magenta]")          
