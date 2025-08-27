# File Read & Write Challenge
# Read File

try:
    with open("assignment.md", "r", encoding="utf-8") as source_file:
        content = source_file.read()

    #write content
    modified_content = content.upper()

    with open("assignment.md", "w", encoding="utf-8") as target_file:
        target_file.write(modified_content)

    print("Modified content written to 'assignment.md' successfully.")

except FileNotFoundError:
    print("Source file not found. Please check the filename.")
except Exception as e:
    print(f"An error occurred: {e}")