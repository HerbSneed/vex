import datetime
from colorize import Fore, Style, init

init(autoreset=True)

def timestamp():
    x = datetime.datetime.now()
    time = x.strftime("%x %X")
    return time

VEX_COLOR = Fore.GREEN
USER_COLOR = Fore.BLUE

def colorize(text, color):
    return f"{color}{text}{Style.RESET_ALL}"