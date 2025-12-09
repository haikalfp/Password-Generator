import secrets
import string
import sys
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

def generate_password(length, use_upper, use_nums, use_symbols):
    """Generates a secure password based on user criteria."""
    
    char_pool = string.ascii_lowercase
    if use_upper:
        char_pool += string.ascii_uppercase
    if use_nums:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation

    if not char_pool:
        # Should be caught by input validation, but just in case
        return None

    password = ''.join(secrets.choice(char_pool) for _ in range(length))
    return password

def get_valid_int(prompt, min_val=1, max_val=None):
    """prompts for an integer input with validation."""
    while True:
        try:
            value = int(input(prompt))
            if value < min_val:
                print(f"{Fore.RED}Please enter a number greater than or equal to {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"{Fore.RED}Please enter a number less than or equal to {max_val}.")
                continue
            return value
        except ValueError:
            print(f"{Fore.RED}Invalid input. Please enter a valid number.")

def get_yes_no(prompt):
    """Prompts for a yes/no input."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print(f"{Fore.RED}Please enter 'y' for yes or 'n' for no.")

def save_passwords_to_file(passwords):
    """Saves the generated passwords to a file."""
    if not get_yes_no(f"{Fore.MAGENTA}Save these passwords to a file? (y/n): {Style.RESET_ALL}"):
        return

    filename = input(f"{Fore.CYAN}Enter filename (default: passwords.txt): {Style.RESET_ALL}").strip()
    if not filename:
        filename = "passwords.txt"
    
    try:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open(filename, "a") as f:
            f.write(f"\n--- Generated on {timestamp} ---\n")
            for i, pwd in enumerate(passwords, 1):
                f.write(f"Password {i}: {pwd}\n")
            f.write("----------------------------------\n")
        
        print(f"{Fore.GREEN}Passwords saved successfully to {filename}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Error saving to file: {e}{Style.RESET_ALL}")

def main():
    print(f"{Fore.CYAN}{Style.BRIGHT}=== Secure Password Generator ==={Style.RESET_ALL}")
    print("---------------------------------")

    while True:
        try:
            length = get_valid_int(f"{Fore.GREEN}Enter password length (min 4): {Style.RESET_ALL}", min_val=4)
            
            # Ensure at least one character type is selected
            while True:
                print(f"\n{Fore.YELLOW}Select character types to include:{Style.RESET_ALL}")
                use_upper = get_yes_no(f"Include {Fore.WHITE}Uppercase letters{Style.RESET_ALL} (A-Z)? (y/n): ")
                use_nums = get_yes_no(f"Include {Fore.WHITE}Numbers{Style.RESET_ALL} (0-9)? (y/n): ")
                use_symbols = get_yes_no(f"Include {Fore.WHITE}Symbols{Style.RESET_ALL} (@#$%)? (y/n): ")

                if not (use_upper or use_nums or use_symbols):
                     # If user said no to everything, we technically only have lowercase
                     # But let's warn them or ask if they are sure they only want lowercase
                     print(f"{Fore.RED}\nNote: You selected NO for all options. Passwords will only contain lowercase letters.")
                     confirm = get_yes_no("Is this what you want? (y/n): ")
                     if confirm:
                         break
                else:
                    break

            amount = get_valid_int(f"\n{Fore.GREEN}How many passwords to generate? {Style.RESET_ALL}", min_val=1, max_val=100)

            print(f"\n{Fore.CYAN}--- Generated Passwords ---{Style.RESET_ALL}")
            generated_passwords = []
            for i in range(amount):
                pwd = generate_password(length, use_upper, use_nums, use_symbols)
                generated_passwords.append(pwd)
                print(f"{Fore.WHITE}Password {i+1}: {Fore.GREEN}{Style.BRIGHT}{pwd}{Style.RESET_ALL}")
            print("---------------------------\n")

            save_passwords_to_file(generated_passwords)

            if not get_yes_no(f"{Fore.MAGENTA}Generate more passwords? (y/n): {Style.RESET_ALL}"):
                print(f"\n{Fore.CYAN}Goodbye! Stay secure.{Style.RESET_ALL}")
                break
            print("\n")

        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Operation cancelled by user. Goodbye!{Style.RESET_ALL}")
            sys.exit(0)

if __name__ == "__main__":
    main()
