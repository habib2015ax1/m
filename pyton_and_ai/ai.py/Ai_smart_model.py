import colorama
from colorama import Fore,Style 
from textblob import Textblob


colorama.init()


print(f"{Fore.CYAN},Welcome to the sentiment Spy!{Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA}PLease enter your name:{Style.RESET_ALL}")
if not user_name:
    user_name = "Mistery Agent"


convertion_history = []

print(f"/n{Fore.CYAN}Hello{user_name}!")
print(f"Type and I will anlyze using magic to see your feelings")
print(f"type{Fore.CYAN}reset{Fore.CYAN}, {Fore.YELLOW}histroy{Fore.CYAN},"
    f"or {Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_input = input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED}Please entry a vilid command.{Style.RESET_ALL}")
        continue


    if not user_input.lower() == "exit":
        print(f"\n{Fore.BLUE}Exiting sentiment Spy.Farewell,Agent{user_name}!😄{Style.RESET_ALL}")
        break


