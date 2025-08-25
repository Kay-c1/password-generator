import argparse 
from password_generator import generate_password 

def main():
    parser = argparse.ArgumentParser(description="Generate a secure password.")
    parser.add_argument("-l", "--length", type=int, default=12, help="Length of the password")
    parser.add_argument("-u", "--uppercase", action="store_true", help="Include uppercase letters")
    parser.add_argument("-n", "--numbers", action="store_true", help="Include numbers")
    parser.add_argument("-s", "--special", action="store_true", help="Include special characters")
    
    args = parser.parse_args()
    
    password = generate_password(args.length, args.uppercase, args.numbers, args.special)
    print("Generated Password:", password)


    if __name__ == "__main__":
        main()