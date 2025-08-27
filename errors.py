# Ask user for a filename and handle errors
filename = input("Enter the filename to read: ")

try:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
        print("\nFile content:\n")
        print(content)

except FileNotFoundError:
    print("❌ File not found. Please check the filename and try again.")
except PermissionError:
    print("🚫 Permission denied. You don't have access to this file.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")