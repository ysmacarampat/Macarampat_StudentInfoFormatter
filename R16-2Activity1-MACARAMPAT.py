# Student Info Formatter - Version 2
# Added string formatting using strip(), title(), upper(), and len()

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
section = input("Enter section: ")
subject = input("Enter favorite subject: ")

# Remove extra spaces, then combine into a full name
full_name = first_name.strip() + " " + last_name.strip()

# Format the values
proper_name = full_name.title()
name_code = full_name.upper()
section_formatted = section.strip().upper()
subject_formatted = subject.strip().title()
char_count = len(proper_name)

print("\nFormatted Output:")
print("Name:", proper_name)
print("Name Code:", name_code)
print("Section:", section_formatted)
print("Favorite Subject:", subject_formatted)
print("Character Count:", char_count)
