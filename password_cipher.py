import re
def check_password_strength(password):
    '''Evaluate password strength and return missing requirements'''
    issues = []
    if len(password) < 8:
        issues.append('- At least 8 characters')
    if not re.search(r"[A-Z]", password):
        issues.append('- At least one uppercase letter')
    if not re.search(r"[a-z]", password):
        issues.append('- At least one lowercase letter')
    if not re.search(r"\d", password):
        issues.append('- At least one digit')
    if not re.search(r"[^A-Z9-z0-9^]", password):
        issues.append("- At least one special character")
    if len(issues) == 0:
        return('Strong password')
    else:
        return 'Weak password:\n' + '\n'.join(issues)

def encrypt_cipher(text, shift):
    '''Shift ACSII letters (mod26), keeping digits unchanged'''
    result = []
    for ch in text:
        if "A" <= ch <= "Z":
            base = ord("A")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        elif "a" <= ch <= "z":
            base = ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)

def decrypt_cipher(text, shift):
    '''Reverse the encryption by applying a negative shift'''
    return encrypt_cipher(text, -shift)
pw = input('Enter password: ')
def main():
    while True:
        choice = input("\n1) Check password 2) Encrypt 3) Decrypt (Enter to quit): ").strip()
        #exit immediately when the user presses Enter at the main menu
    
        if choice == "1":
            passw = pw
            print(check_password_strength(pw))
        elif choice in ("2", "3"):
            text = pw
            shift = int(input("Enter shift: "))
            if choice == "2":
                print('Encrypted: ', encrypt_cipher(text, shift))
            else:
                print('Decryption: ', decrypt_cipher(encrypt_cipher(text, shift), shift))
         #exit immediately when the user presses Enter at the main menu
        elif choice == '':
            print('Quit check')
            break
        
        else: 
            print('Invalid option')
            
#Run the interactive CLI only when this file is executed directly
if __name__ == "__main__":
    main()

        


        










