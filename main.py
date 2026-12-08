from rich.table import Table
from rich.console import Console
import func as f
import scan_ip as s

console = Console()
table = Table(title="[bold yellow]Tool Options[/bold yellow]")

def banner():
    f.clear()
    ban = """
██████╗ ███████╗ ██████╗  █████╗ ███████╗██╗   ██╗███████╗       █████╗ ██████╗ ██████╗     ████████╗ ██████╗  ██████╗ ██╗     
██╔══██╗██╔════╝██╔════╝ ██╔══██╗██╔════╝██║   ██║██╔════╝      ██╔══██╗██╔══██╗██╔══██╗    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     
██████╔╝█████╗  ██║  ███╗███████║███████╗██║   ██║███████╗█████╗███████║██║  ██║██████╔╝       ██║   ██║   ██║██║   ██║██║     
██╔═══╝ ██╔══╝  ██║   ██║██╔══██║╚════██║██║   ██║╚════██║╚════╝██╔══██║██║  ██║██╔══██╗       ██║   ██║   ██║██║   ██║██║     
██║     ███████╗╚██████╔╝██║  ██║███████║╚██████╔╝███████║      ██║  ██║██████╔╝██████╔╝       ██║   ╚██████╔╝╚██████╔╝███████╗
╚═╝     ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚══════╝      ╚═╝  ╚═╝╚═════╝ ╚═════╝        ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝
                                                                                                                                  """
    console.print(f"[bold red]{ban}[/bold red]")
    console.print(f"[bold green]Pegasus-ADB Tool | Develooped By : belal-the-eagle | Using ADB Technology | For Ethical-Hackers | Telegram: @wolf_mma[/bold green]")
    print("_"*130)
    print("")

def press():
    print("")
    console.input("[bold yellow]Press any Key To Continue...[/bold yellow]")   
    print("")
    
while True:
   banner()
   console.print("[bold red][1] Show Devices        [/bold red][bold yellow][2] Make Wireless Conection    [/bold yellow][bold cyan][3] Show Model[/bold cyan]") 
   console.print("[bold red][4] Know Phone IP       [/bold red][bold yellow][5] Screen Mirror USB          [/bold yellow][bold cyan][6] Screen Mirror Wireless[/bold cyan]")  
   console.print("[bold red][7] Take Shell          [/bold red][bold yellow][8] Show APK list              [/bold yellow][bold cyan][9] Scan Vulnerable Devices[/bold cyan]")
   console.print("[bold red][10] Reboot Phone       [/bold red][bold yellow][11] Open Link automatically   [/bold yellow][bold cyan][12] Install APk[/bold cyan]")
   console.print("[bold red][13] Uninstall APK      [/bold red][bold yellow][14] Disconnect All Devices    [/bold yellow][bold cyan][00] Exit Tool[/bold cyan]")
   print("")
   z = console.input("[bold white]Pegasus@root$ [/bold white]")
   if z == "1" :
      console.print("[bold cyan]Connect Device And Allow USB Debugging[/bold cyan]") 
      f.check()
      press()
   elif z == "2":
       f.wireless_connection()
       press()
   elif z == "3":
       f.model()
       press()
   elif z == "4":
       f.know_ip()
       press()
   elif z == "5":
       f.usb_screen()            
       press()
   elif z == "6":
       f.wireless_screen()
       press()
   elif z == "7":
       f.shell()
       press()
   elif z == "8":
       f.show_apks()
       press()
   elif z == "9":
       s.scanner()
       press()
   elif z == "10":
       f.reboot_phone()
       press()
   elif z == "11":
       f.open_url()
       press()
   elif z == "12":
       f.install_apk()
       press()
   elif z == "13":
       f.uninstall_apk()                                      
       press()
   elif z == "14":
        f.disconnect()
        press()
   elif z == "00":
        console.print("[bold red]Exiting Tool , Bye Bye...[/bold red]")
        break
   else:
        console.print("[bold cyan]Wrong option , try again[/bold cyan]")              
        press()
