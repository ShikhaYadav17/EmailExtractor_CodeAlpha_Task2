# Task Automation with Python Scripts - Email Extractor

## Overview
This project is a simple Python automation script that extracts email addresses from a text file and saves them into another file.

The script reads data from `input.txt`, identifies all email addresses using Regular Expressions (`re` module), and stores the extracted emails in `extracted_emails.txt`.

## Features
- Reads text from a file
- Extracts valid email addresses automatically
- Saves extracted emails to a separate file
- Displays extracted emails and total count
- Handles missing input file errors

## Technologies Used
- Python
- Regular Expressions (`re`)
- File Handling

## Project Structure

Task3_Email_Extractor_Automation/

├── emailExtractor.py

├── input.txt

├── extracted_emails.txt

└── README.md


## How to Run

1. Create an `input.txt` file and add text containing email addresses.
2. Run the Python script:

```bash
python emailExtractor.py
```

3. The extracted email addresses will be saved in:

```text
extracted_emails.txt
```

## Example Input

```text
Contact us at support@example.com

For business inquiries:
business@company.com

Personal:
john.doe@gmail.com
```

## Example Output

```text
support@example.com
business@company.com
john.doe@gmail.com
```

## Learning Outcomes
This project demonstrates:
- Python scripting
- Automation of repetitive tasks
- File handling operations
- Pattern matching using Regular Expressions

## Internship Information
Project completed as part of the CodeAlpha Python Programming Internship.