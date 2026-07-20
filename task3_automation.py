
import re

print("--- Email Extractor Script ---")

try:
    # 1. Reading the input text file
    file_name = "input.txt"
    f = open(file_name, "r")
    file_content = f.read()
    f.close()
    
    # Simple regex pattern for normal email addresses
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    
    # Finding all matching emails in the text
    emails_found = re.findall(email_pattern, file_content)
    
    print("Scanning '" + file_name + "' for email addresses...")
    print("-----------------------------------")
    
    if len(emails_found) > 0:
        print("Found these emails:")
        
        # 2. Saving the found emails to a new file
        output_file = "extracted_emails.txt"
        out = open(output_file, "w")
        
        for email in emails_found:
            print("- " + email)
            out.write(email + "\n")
            
        out.close()
        print("-----------------------------------")
        print("Success! Saved all emails to '" + output_file + "'")
    else:
        print("No email addresses found in the file.")
        
except FileNotFoundError:
    print("Error: '" + file_name + "' not found!")
    print("Please create an 'input.txt' file in this folder and add some text with emails first.")