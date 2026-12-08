import subprocess
import time
import os
from rich.console import Console

console = Console()

def clear():
    os.system("clear")
   
def check():
    output = subprocess.run(["adb","devices"],text=True,capture_output=True)
    console.print(f"[bold red]{output.stdout}[/bold red]")

def usb_screen():
    console.print("[bold cyan]Mirroring Screen USB...[/bold cyan]")
    #os.system("./scrcpy --no-audio")
    subprocess.Popen(
    ["./scrcpy", "--no-audio"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
def know_ip():
    result = subprocess.run(["adb","shell","ip","route"],text=True,capture_output=True)    
    print(result.stdout)

def shell():
    console.print("[bold yellow]Using System Shell (enter 'exit' to exit shell)[/bold yellow]")
    os.system("adb shell")

def model():
    console.print("[bold white]Phone Name 'Model'[/bold white]")
    model = subprocess.run(["adb" ,"shell" ,"getprop" ,"ro.product.model"],text=True,capture_output=True)      
    console.print(f"[bold red]{model.stdout}[/bold red]")   
     
def wireless_connection():
   console.print("[bold white]Make Wireless Connection...[/bold white]")
   subprocess.run(["adb","tcpip","5555"])
   time.sleep(3)
   console.print("[bold red]Remove USB ![/bold red]")
   time.sleep(3)
   ip = input("Enter Device IP:")
   connection = f"{ip}:5555"
   subprocess.run(["adb","connect",connection])
   console.print("[green][+] Sucessfully[/green]")
   

def wireless_screen():
    console.print("[bold cyan]Mirroring Screen Wireless...[/bold cyan]")
    #os.system("./scrcpy --no-audio")
    subprocess.Popen(
    ["./scrcpy", "--no-audio"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
    
def reboot_phone():
   console.print("[bold green]Sending Rebooting Command To Phone..[/bold green]")
   subprocess.run(["adb","reboot"])
   time.sleep(3)
   console.print("[green][+] Reboot Phone Sucessfully[/green]")

def open_url():
    console.print("[bold magenta]Open Link Automatically [/bold magenta]")
    url = input("Enter Your Link:")
    subprocess.run(["adb", "shell" ,"am" , "start" ,"-a" ,"android.intent.action.VIEW","-d",url])
    time.sleep(3)
    console.print("[green][+] Open Link Sucessfully[/green]")

def install_apk():
    console.print("[bold blue]Intall APK 'full permisions'[/bold blue]")
    path = input("Enter APK Path:")   
    subprocess.run(["adb","install","-g",path]) 
    time.sleep(3)
    console.print("[green][+] APK Installed-Installing Sucessfully[/green]")

def show_apks():
    console.print("[bold magenta]Show Installed APK List[/bold magenta]")
    subprocess.run(["adb","shell","pm","list", "packages","-3"])

def uninstall_apk():
    console.print("[bold blue]Uninstall APK[/bold blue]")
    name = input("Enter APK 'package' Name:")   
    subprocess.run(["adb","uninstall",name]) 
    time.sleep(3)
    console.print("[green][+] APK Uninstalled-Uninstalling Sucessfully[/green]")

def disconnect():
    console.print("[bold green]Diconnecting All Devices[/bold green]")
    subprocess.run(["adb","disconnect"])
    time.sleep(3)
    console.print("[green][+] Successfully Disconnect All Devices[/green]")
   
