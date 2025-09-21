
import requests
import time
import random
import os
import json
from datetime import datetime
from colorama import Fore, Style, init
from pystyle import *

# Initialize colorama
init(autoreset=True)

# Tool Hub-themed banner with ASCII art
banner = f'''
{Fore.MAGENTA}╔══════════════════════════════════════════════════════════════════════════════════╗
{Fore.CYAN}║                                                                                  ║
{Fore.BLUE}║         TOOL HUB TOKEN JOINER                                                    ║
{Fore.MAGENTA}║                                                                                  ║
{Fore.MAGENTA}║     ██████╗  █████╗ ██╗      █████╗ ██╗  ██╗██╗   ██╗                          ║
{Fore.CYAN}║    ██╔════╝ ██╔══██╗██║     ██╔══██╗╚██╗██╔╝╚██╗ ██╔╝                          ║
{Fore.BLUE}║    ██║  ███╗███████║██║     ███████║ ╚███╔╝  ╚████╔╝                           ║
{Fore.MAGENTA}║    ██║   ██║██╔══██║██║     ██╔══██║ ██╔██╗   ╚██╔╝                            ║
{Fore.MAGENTA}║    ╚██████╔╝██║  ██║███████╗██║  ██║██╔╝ ██╗   ██║                             ║
{Fore.CYAN}║     ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝                             ║
{Fore.BLUE}║                                                                                  ║
{Fore.MAGENTA}║               Created By Doctor </> | Support: .gg/tool-hub                     ║
{Fore.MAGENTA}║                                                                                  ║
{Fore.CYAN}╚══════════════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.LIGHTCYAN_EX}Welcome to the Tool Hub Token Joiner!
{Fore.LIGHTMAGENTA_EX}Join Discord servers with style!
'''

# Tool Hub-themed colors and effects
TOOL_HUB_COLORS = [Fore.MAGENTA, Fore.CYAN, Fore.BLUE, Fore.LIGHTMAGENTA_EX, Fore.LIGHTCYAN_EX]

def tool_hub_print(text, delay=0.02):
    """Print text with Tool Hub animation effect"""
    for char in text:
        color = random.choice(TOOL_HUB_COLORS)
        print(f"{color}{char}", end="", flush=True)
        time.sleep(delay)
    print(Style.RESET_ALL)

def timestamp():
    """Get formatted timestamp"""
    return f"{Fore.LIGHTBLACK_EX}[{datetime.now().strftime('%H:%M:%S')}]"

def log_action(message, color=Fore.WHITE, prefix="[INFO]"):
    """Log actions with Tool Hub theme"""
    print(f"{timestamp()} {prefix} {color}{message}{Style.RESET_ALL}")

def clear_screen():
    """Clear the terminal screen"""
    if os.name == 'nt':  # Windows
        os.system("cls")
    else:  # Linux/Unix
        os.system("clear")

def load_tokens_from_file(filename):
    """Load tokens from a file"""
    try:
        if not os.path.exists(filename):
            log_action(f"File {filename} not found!", Fore.RED, "[ERROR]")
            return []
        
        with open(filename, 'r') as f:
            lines = f.readlines()
        
        tokens = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):
                # Support different formats: token, token:email:pass, etc.
                token = line.split(':')[0] if ':' in line else line
                tokens.append(token)
        
        log_action(f"Loaded {len(tokens)} tokens from {filename}", Fore.GREEN, "[SUCCESS]")
        return tokens
    
    except Exception as e:
        log_action(f"Error loading tokens: {str(e)}", Fore.RED, "[ERROR]")
        return []

def validate_token(token):
    """Validate if a Discord token is valid"""
    try:
        headers = {
            "Authorization": token,
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        response = requests.get("https://discord.com/api/v9/users/@me", headers=headers, timeout=10)
        
        if response.status_code == 200:
            user_data = response.json()
            username = user_data.get('username', 'Unknown')
            user_id = user_data.get('id', 'Unknown')
            return True, f"{username}#{user_data.get('discriminator', '0000')} ({user_id})"
        else:
            return False, f"Invalid token (Status: {response.status_code})"
    
    except Exception as e:
        return False, f"Error validating token: {str(e)}"

def join_server(token, invite_code, token_info=""):
    """Join a Discord server using a token"""
    try:
        # Clean invite code
        if "discord.gg/" in invite_code:
            invite_code = invite_code.split("discord.gg/")[-1]
        elif "discord.com/invite/" in invite_code:
            invite_code = invite_code.split("discord.com/invite/")[-1]
        
        headers = {
            "Authorization": token,
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "X-Requested-With": "XMLHttpRequest",
            "Referer": "https://discord.com/channels/@me"
        }
        
        # First, get invite info
        invite_response = requests.get(f"https://discord.com/api/v9/invites/{invite_code}", headers=headers, timeout=15)
        
        if invite_response.status_code != 200:
            return False, f"Invalid invite code (Status: {invite_response.status_code})"
        
        invite_data = invite_response.json()
        server_name = invite_data.get('guild', {}).get('name', 'Unknown Server')
        
        # Join the server
        join_payload = {
            "session_id": f"session_{random.randint(100000, 999999)}"
        }
        
        join_response = requests.post(
            f"https://discord.com/api/v9/invites/{invite_code}",
            json=join_payload,
            headers=headers,
            timeout=15
        )
        
        if join_response.status_code == 200:
            return True, f"Successfully joined '{server_name}'"
        elif join_response.status_code == 400:
            error_data = join_response.json()
            if error_data.get('code') == 10006:
                return False, "Unknown invite"
            elif 'captcha' in str(error_data).lower():
                return False, "Captcha required"
            else:
                return False, f"Join failed: {error_data}"
        elif join_response.status_code == 403:
            return False, "Access forbidden (banned/restricted)"
        elif join_response.status_code == 429:
            return False, "Rate limited"
        else:
            return False, f"Join failed (Status: {join_response.status_code})"
    
    except Exception as e:
        return False, f"Error: {str(e)}"

def tool_hub_menu():
    """Display the Tool Hub-themed menu"""
    clear_screen()
    print(Colorate.Vertical(Colors.purple_to_blue, Center.XCenter(banner)))
    
    print(f"\n{Fore.CYAN}TOOL HUB MENU{Style.RESET_ALL}")
    print(f"{Fore.LIGHTMAGENTA_EX}[1] Join server with single token")
    print(f"{Fore.LIGHTCYAN_EX}[2] Mass join with tokens from file")
    print(f"{Fore.LIGHTBLUE_EX}[3] Validate tokens")
    print(f"{Fore.LIGHTGREEN_EX}[4] About")
    print(f"{Fore.LIGHTRED_EX}[5] Exit")
    print(f"{Fore.CYAN}========================================{Style.RESET_ALL}")

def single_token_join():
    """Join server with a single token"""
    print(f"\n{Fore.CYAN}Single Token Join Mode{Style.RESET_ALL}")
    
    token = input(f"{Fore.YELLOW}Enter Discord token: {Style.RESET_ALL}").strip()
    if not token:
        log_action("No token provided!", Fore.RED, "[ERROR]")
        return
    
    invite = input(f"{Fore.YELLOW}Enter invite code/link: {Style.RESET_ALL}").strip()
    if not invite:
        log_action("No invite provided!", Fore.RED, "[ERROR]")
        return
    
    print(f"\n{Fore.CYAN}Validating token...{Style.RESET_ALL}")
    is_valid, info = validate_token(token)
    
    if not is_valid:
        log_action(f"Token validation failed: {info}", Fore.RED, "[ERROR]")
        return
    
    log_action(f"Token valid: {info}", Fore.GREEN, "[SUCCESS]")
    
    print(f"\n{Fore.CYAN}Joining server...{Style.RESET_ALL}")
    success, message = join_server(token, invite, info)
    
    if success:
        log_action(message, Fore.GREEN, "[SUCCESS]")
    else:
        log_action(message, Fore.RED, "[ERROR]")

def mass_token_join():
    """Mass join servers with tokens from file"""
    print(f"\n{Fore.CYAN}Mass Token Join Mode{Style.RESET_ALL}")
    
    filename = input(f"{Fore.YELLOW}Enter tokens file (default: tokens.txt): {Style.RESET_ALL}").strip()
    if not filename:
        filename = "tokens.txt"
    
    tokens = load_tokens_from_file(filename)
    if not tokens:
        log_action("No valid tokens found!", Fore.RED, "[ERROR]")
        return
    
    invite = input(f"{Fore.YELLOW}Enter invite code/link: {Style.RESET_ALL}").strip()
    if not invite:
        log_action("No invite provided!", Fore.RED, "[ERROR]")
        return
    
    delay = input(f"{Fore.YELLOW}Delay between joins in seconds (default: 2): {Style.RESET_ALL}").strip()
    try:
        delay = float(delay) if delay else 2.0
    except ValueError:
        delay = 2.0
    
    print(f"\n{Fore.CYAN}Starting mass join with {len(tokens)} tokens...{Style.RESET_ALL}")
    
    success_count = 0
    fail_count = 0
    
    for i, token in enumerate(tokens, 1):
        print(f"\n{Fore.BLUE}[{i}/{len(tokens)}] Processing token...{Style.RESET_ALL}")
        
        # Validate token first
        is_valid, info = validate_token(token)
        if not is_valid:
            log_action(f"Invalid token: {info}", Fore.RED, "[ERROR]")
            fail_count += 1
            continue
        
        log_action(f"Valid token: {info}", Fore.GREEN, "[SUCCESS]")
        
        # Join server
        success, message = join_server(token, invite, info)
        if success:
            log_action(message, Fore.GREEN, "[SUCCESS]")
            success_count += 1
        else:
            log_action(message, Fore.RED, "[ERROR]")
            fail_count += 1
        
        # Delay between attempts
        if i < len(tokens):
            log_action(f"Waiting {delay} seconds...", Fore.YELLOW, "[WAIT]")
            time.sleep(delay)
    
    print(f"\n{Fore.CYAN}Mass join completed!{Style.RESET_ALL}")
    log_action(f"Results: {success_count} successful, {fail_count} failed", Fore.BLUE, "[STATS]")

def validate_tokens_menu():
    """Validate tokens from file"""
    print(f"\n{Fore.CYAN}Token Validation Mode{Style.RESET_ALL}")
    
    filename = input(f"{Fore.YELLOW}Enter tokens file (default: tokens.txt): {Style.RESET_ALL}").strip()
    if not filename:
        filename = "tokens.txt"
    
    tokens = load_tokens_from_file(filename)
    if not tokens:
        log_action("No tokens found!", Fore.RED, "[ERROR]")
        return
    
    print(f"\n{Fore.CYAN}Validating {len(tokens)} tokens...{Style.RESET_ALL}")
    
    valid_tokens = []
    invalid_tokens = []
    
    for i, token in enumerate(tokens, 1):
        print(f"\n{Fore.BLUE}[{i}/{len(tokens)}] Validating token...{Style.RESET_ALL}")
        
        is_valid, info = validate_token(token)
        if is_valid:
            log_action(f"Valid: {info}", Fore.GREEN, "[SUCCESS]")
            valid_tokens.append(token)
        else:
            log_action(f"Invalid: {info}", Fore.RED, "[ERROR]")
            invalid_tokens.append(token)
        
        time.sleep(1)  # Rate limit protection
    
    print(f"\n{Fore.CYAN}Validation completed!{Style.RESET_ALL}")
    log_action(f"Valid: {len(valid_tokens)}, Invalid: {len(invalid_tokens)}", Fore.BLUE, "[STATS]")
    
    if valid_tokens:
        save_valid = input(f"\n{Fore.YELLOW}Save valid tokens to file? (y/n): {Style.RESET_ALL}").lower().strip()
        if save_valid == 'y':
            with open("valid_tokens.txt", "w") as f:
                for token in valid_tokens:
                    f.write(f"{token}\n")
            log_action("Valid tokens saved to valid_tokens.txt", Fore.GREEN, "[SAVED]")

def show_about():
    """Show about information"""
    print(f"\n{Fore.CYAN}About Tool Hub Token Joiner{Style.RESET_ALL}")
    print(f"{Fore.LIGHTMAGENTA_EX}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.LIGHTCYAN_EX}Tool Hub Token Joiner v1.0")
    print(f"{Fore.LIGHTBLUE_EX}Created by Doctor </> for Tool Hub")
    print(f"{Fore.LIGHTGREEN_EX}Support: .gg/tool-hub")
    print(f"{Fore.LIGHTYELLOW_EX}Features:")
    print(f"{Fore.WHITE}   • Single token joining")
    print(f"{Fore.WHITE}   • Mass token joining from file")
    print(f"{Fore.WHITE}   • Token validation")
    print(f"{Fore.WHITE}   • Tool Hub-themed UI")
    print(f"{Fore.WHITE}   • Rate limit protection")
    print(f"{Fore.LIGHTMAGENTA_EX}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}")

def main():
    """Main function"""
    while True:
        tool_hub_menu()
        
        choice = input(f"\n{Fore.YELLOW}Select an option: {Style.RESET_ALL}").strip()
        
        if choice == "1":
            single_token_join()
        elif choice == "2":
            mass_token_join()
        elif choice == "3":
            validate_tokens_menu()
        elif choice == "4":
            show_about()
        elif choice == "5":
            tool_hub_print(f"\n{Fore.CYAN}Thanks for using Tool Hub Token Joiner!", 0.05)
            tool_hub_print(f"{Fore.LIGHTMAGENTA_EX}Created by Doctor </> for Tool Hub", 0.05)
            break
        else:
            log_action("Invalid option! Please try again.", Fore.RED, "[ERROR]")
        
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
