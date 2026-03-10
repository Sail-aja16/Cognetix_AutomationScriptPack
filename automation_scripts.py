import os
import re

# File rename automation
def rename_files(folder):
    files = os.listdir(folder)
    for i, file in enumerate(files):
        ext = file.split('.')[-1]
        os.rename(os.path.join(folder,file), os.path.join(folder,f"file_{i}.{ext}"))
    print("Files renamed successfully")

# Email extraction
def extract_emails(text):
    emails = re.findall(r'\S+@\S+', text)
    return emails

# Phone extraction
def extract_phones(text):
    phones = re.findall(r'\d{10}', text)
    return phones


text = """
Contact us:
rahul@gmail.com
9876543210
support@test.com
"""

print("Emails:", extract_emails(text))
print("Phones:", extract_phones(text))
