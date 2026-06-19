import re

# Read content from input.txt
try:
    with open("input.txt", "r") as file:
        text = file.read()

    # Regular expression to find email addresses
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    # Save extracted emails to a new file
    with open("extracted_emails.txt", "w") as output_file:
        for email in emails:
            output_file.write(email + "\n")

    # Display results
    print("\nExtracted Email Addresses:")
    print("-" * 30)

    if emails:
        for email in emails:
            print(email)
        print("\nTotal emails found:", len(emails))
    else:
        print("No email addresses found.")

    print("\nResults saved to 'extracted_emails.txt'")

except FileNotFoundError:
    print("Error: 'input.txt' not found.")
    print("Please create an input.txt file and add some text containing email addresses.")