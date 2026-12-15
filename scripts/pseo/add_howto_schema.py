"""Add HowTo JSON-LD to the step-by-step guides.

Google and other search engines read HowTo structured data from pages that
explain a task as a numbered procedure. This script writes one HowTo block
into the <head> of each step-by-step guide and keeps it inside a marker pair,
so repeat runs replace the block instead of adding a second copy. Step text
follows the visible instructions on each page.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOST = "https://www.vcardqrcodegenerator.com"
START = "<!-- howto-schema:start -->"
END = "<!-- howto-schema:end -->"

HOWTOS = [
    {
        "path": "vcard-qr-code-guide.html",
        "url": "/vcard-qr-code-guide.html",
        "name": "How to Create a vCard QR Code",
        "description": "Create a free vCard QR code with your contact details and add it to business cards, email signatures, or websites.",
        "steps": [
            ("Choose a vCard QR code generator", "Open a free vCard QR code generator in your browser."),
            ("Enter your contact details", "Fill in your name, phone number, email, company, and job title."),
            ("Review your information", "Check every field for accuracy before you generate the code."),
            ("Generate the QR code", "Click Generate to create your vCard QR code."),
            ("Download and test the code", "Save the image and scan it with your phone to confirm the contact data saves correctly."),
            ("Use the code", "Add the tested QR code to business cards, email signatures, or websites."),
        ],
    },
    {
        "path": "dynamic-qr-guide.html",
        "url": "/dynamic-qr-guide.html",
        "name": "How to Create Your First Dynamic QR Code",
        "description": "Create a dynamic vCard QR code in the dashboard so you can edit contact details and see scan analytics after printing.",
        "steps": [
            ("Create a new QR code", "Click Create New QR Code in your dashboard."),
            ("Enter your vCard details", "Fill in your name, job title, company, phone numbers, email, website, and address."),
            ("Preview the code", "Check the live preview of the QR code and the contact card that scanners will see."),
            ("Save the code", "Click Create to generate your dynamic QR code."),
            ("Download the image", "Download the PNG file for print or digital use, and test it with your phone before bulk printing."),
        ],
    },
    {
        "path": "blog/qr-code-and-vcard-guide/index.html",
        "url": "/blog/qr-code-and-vcard-guide/",
        "name": "How to Create a vCard QR Code",
        "description": "Make a vCard QR code in six steps: choose a generator, enter contact details, customize the design, test the scan, and download the code.",
        "steps": [
            ("Open a trusted QR code generator", "Visit a trusted vCard QR code generator."),
            ("Choose the vCard type", "Select vCard as your QR code type."),
            ("Enter your contact details", "Add your name, job title, company, phone number, and email."),
            ("Customize the design", "Pick colors, add a logo, and choose a shape for the code."),
            ("Preview and test the scan", "Scan the preview with your phone before you print or share the code."),
            ("Download and share the QR code", "Download the QR code and use it on business cards, email signatures, and more."),
        ],
    },
    {
        "path": "blog/how-to-scan-vcard-qr-code-android-iphone/index.html",
        "url": "/blog/how-to-scan-vcard-qr-code-android-iphone/",
        "name": "How to Scan a vCard QR Code on iPhone or Android",
        "description": "Scan a vCard QR code with the camera app on iPhone or with Google Lens or the camera app on Android, then save the contact.",
        "steps": [
            ("Open the camera app on iPhone", "Open the Camera app from the Home Screen or Lock Screen."),
            ("Point the camera at the QR code", "Hold the phone so the whole code is clearly visible."),
            ("Tap the contact banner", "Tap the yellow banner that says Contacts or Add Contact."),
            ("Save the contact", "Check the pre-filled details on the New Contact screen and tap Save."),
            ("Scan on Android", "Open Google Lens or the Camera app, point it at the code, tap the result, and choose Add to Contacts."),
        ],
    },
    {
        "path": "blog/phone-contact-qr-code-how-to/index.html",
        "url": "/blog/phone-contact-qr-code-how-to/",
        "name": "How to Create a Phone Contact QR Code",
        "description": "Create a free phone contact QR code that lets people save your phone number and contact details with one scan.",
        "steps": [
            ("Open the generator", "Visit the free vCard QR code generator on any device."),
            ("Enter your name", "Type your full name as you want it to appear in contacts."),
            ("Add your phone number", "Enter the number in international format, such as +1 555 123 4567."),
            ("Add email and company details", "Optionally include your email, organization, and job title."),
            ("Generate the code", "Click Generate to create your phone contact QR code."),
            ("Test and download", "Scan the code with your own phone to verify the number, then download the PNG file."),
        ],
    },
    {
        "path": "blog/vcard-qr-code-generator/index.html",
        "url": "/blog/vcard-qr-code-generator/",
        "name": "How to Create a vCard QR Code",
        "description": "Create a free vCard QR code with no signup and no watermark in a few minutes.",
        "steps": [
            ("Open the generator", "Open the vCard QR code generator in a browser on desktop or mobile."),
            ("Enter your name", "Type your full name as you want it to appear in contacts."),
            ("Add your phone and email", "Use international format for your phone number and add your professional email."),
            ("Fill in company details", "Add your organization, job title, website, and address if relevant."),
            ("Generate and test", "Click Generate, then scan the code with your phone to verify the details."),
            ("Download the PNG", "Save the high-resolution image for printing or digital use."),
        ],
    },
    {
        "path": "blog/contact-qr-code-generator/index.html",
        "url": "/blog/contact-qr-code-generator/",
        "name": "How to Create a Contact QR Code",
        "description": "Create a contact QR code in under a minute with your name, phone number, email, and company details.",
        "steps": [
            ("Open the generator", "Visit the free contact QR code generator on any device."),
            ("Enter your name", "Type your name as you want it to appear in contacts."),
            ("Add your phone number", "Use international format with a country code, such as +1 555 123 4567."),
            ("Include email and company details", "Add your professional email, organization, and job title."),
            ("Generate and test", "Click Generate, then scan the code with your phone to verify the details."),
            ("Download the PNG", "Save the image file for printing or digital use."),
        ],
    },
    {
        "path": "blog/add-logo-to-qr-code/index.html",
        "url": "/blog/add-logo-to-qr-code/",
        "name": "How to Add a Logo to a QR Code",
        "description": "Add your logo to a vCard QR code, adjust the logo size, test the scan, and download the result.",
        "steps": [
            ("Open the Logo QR Code Generator", "Go to the logo QR code generator, or start from the free vCard generator and upgrade to add a logo."),
            ("Enter your contact information", "Fill in your name, phone, email, company, title, and website."),
            ("Upload your logo", "Select a square PNG image with a transparent background for the best result."),
            ("Adjust the logo size", "Keep the logo at about 15 to 20 percent of the QR code area."),
            ("Customize colors if needed", "Pick foreground and background colors that keep high contrast."),
            ("Generate and test", "Click Generate, then scan the code with your phone to verify it works."),
            ("Download the code", "Save as PNG for web use or SVG for print materials."),
        ],
    },
    {
        "path": "blog/qr-code-contact-card/index.html",
        "url": "/blog/qr-code-contact-card/",
        "name": "How to Create a QR Code Contact Card",
        "description": "Create a QR code contact card: generate the code, add your details, download a high-resolution PNG, lay out the card, test it, and print.",
        "steps": [
            ("Generate your QR code", "Use the free vCard QR code generator to create your code."),
            ("Enter your details", "Add your name, phone number with country code, email, and company."),
            ("Add optional information", "Include your website, job title, and address if needed."),
            ("Download a high-resolution PNG", "Get the file at 300 DPI or more for print quality."),
            ("Design your card", "Place the QR code in your business card layout."),
            ("Test before printing", "Scan the code at your intended print size."),
            ("Print the cards", "Order your cards from a professional printer."),
        ],
    },
    {
        "path": "blog/vcard-qr-code/index.html",
        "url": "/blog/vcard-qr-code/",
        "name": "How to Create a vCard QR Code",
        "description": "Create a vCard QR code with your name, phone number, email, and company details in a few minutes.",
        "steps": [
            ("Enter your name", "Type your full name as you want it to appear in contacts."),
            ("Add your phone number", "Use international format, such as +1 555 123 4567."),
            ("Include your email", "Add your professional email address for business networking."),
            ("Add company details", "Enter your organization name and job title."),
            ("Add your website if needed", "Include your portfolio, LinkedIn, or company website."),
            ("Generate and test", "Click Generate, then scan the code with your phone to verify it."),
            ("Download the code", "Save the PNG file for printing or digital use."),
        ],
    },
    {
        "path": "blog/bulk-vcard-qr-codes-from-csv/index.html",
        "url": "/blog/bulk-vcard-qr-codes-from-csv/",
        "name": "How to Create Bulk vCard QR Codes From a CSV File",
        "description": "Create a batch of vCard QR codes from a CSV contact list: upload the file, map columns, preview one contact, download the ZIP, and test the codes.",
        "steps": [
            ("Prepare the CSV file", "Use one contact per row with clear column headings, and save the file as CSV."),
            ("Open the bulk QR generator", "Open the bulk QR code generator and upload the saved CSV file."),
            ("Map the columns", "Match each CSV column to the correct vCard field and check the name mapping carefully."),
            ("Preview one contact", "Use the preview to check one contact before you generate the full batch."),
            ("Download the ZIP", "Download the ZIP file with one PNG QR code per contact."),
            ("Test before printing", "Scan a few finished codes on a phone before you send anything to print."),
        ],
    },
    {
        "path": "blog/generate-bulk-vcard-qr-codes-from-excel/index.html",
        "url": "/blog/generate-bulk-vcard-qr-codes-from-excel/",
        "name": "How to Create Bulk vCard QR Codes From Excel",
        "description": "Export an Excel contact list as CSV UTF-8, then create a batch of vCard QR codes, preview the codes, and test them before printing.",
        "steps": [
            ("Set up one contact per row", "List one contact per row in Excel with clear column headings."),
            ("Export the sheet as CSV UTF-8", "Save the Excel sheet as a CSV UTF-8 file."),
            ("Upload the CSV", "Open the bulk QR code generator and upload the saved CSV."),
            ("Map the columns", "Match each spreadsheet column to the correct vCard field and check full name and phone number."),
            ("Preview and generate", "Preview a contact, then generate all codes and download the ZIP with named PNG files."),
            ("Test before printing", "Scan a few QR codes on a phone before you print the full batch."),
        ],
    },
    {
        "path": "blog/email-vcard-qr-code-generator/index.html",
        "url": "/blog/email-vcard-qr-code-generator/",
        "name": "How to Create a vCard QR Code With Email",
        "description": "Create a free vCard QR code that includes your email address so people can save it and follow up after a scan.",
        "steps": [
            ("Open the generator", "Visit the free vCard QR code generator on any device."),
            ("Enter your name", "Use your full professional name as it should appear in contacts."),
            ("Add your email", "Enter your professional email address."),
            ("Include your phone number", "Add your phone number in international format."),
            ("Generate and test", "Click Generate, then scan the code with your phone to verify the email saves correctly."),
            ("Download the PNG", "Save the image for your business card, email signature, or event materials."),
        ],
    },
    {
        "path": "blog/vcard-export-guide/index.html",
        "url": "/blog/vcard-export-guide/",
        "name": "How to Export a vCard QR Code",
        "description": "Enter your contact details in the generator, then download the QR code as a PNG image or copy the raw vCard data.",
        "steps": [
            ("Enter your contact details", "Fill in your name, phone numbers, email, company, and other details in the form."),
            ("Check the live preview", "Review the QR code image and vCard data as the generator updates in real time."),
            ("Download the QR code", "Click the download button to save the QR code as a high-resolution PNG image."),
            ("Copy the raw vCard data if needed", "Use the raw vCard data to create a code in another tool or import the contact into a CRM."),
            ("Add a logo if needed", "Add a custom logo to the QR code for brand recognition without losing functionality."),
        ],
    },
    {
        "path": "blog/vcard-qr-code-download-guide/index.html",
        "url": "/blog/vcard-qr-code-download-guide/",
        "name": "How to Download a vCard QR Code",
        "description": "Enter your contact details, generate the code, test it with your phone, and download the PNG or SVG file.",
        "steps": [
            ("Complete your contact details", "Enter your name, phone number, email, company, and any other information you want to include."),
            ("Click Generate", "Your vCard QR code appears in the preview area."),
            ("Review the preview", "Check that the QR code looks correct and test it with your phone camera."),
            ("Click the Download button", "The file saves to your device's default download folder."),
            ("Locate your file", "Check your Downloads folder or the location your browser uses for saved files."),
        ],
    },
    {
        "path": "blog/contact-qr-code-printing-guide/index.html",
        "url": "/blog/contact-qr-code-printing-guide/",
        "name": "How to Test a Contact QR Code Before Printing",
        "description": "Test a contact QR code with a proof print, several phones, different lighting, angles, and distances before you print in bulk.",
        "steps": [
            ("Print a single proof", "Print one copy at the intended final size and material."),
            ("Test with multiple devices", "Scan the proof with at least one iPhone and one Android phone."),
            ("Scan in different lighting", "Test in bright sunlight, indoor fluorescent light, and dim light."),
            ("Test from different angles", "Scan the code from several angles, not only straight on."),
            ("Verify the saved contact", "Check that the name, phone, email, and other fields appear correctly."),
            ("Test the viewing distance", "Step back to the expected viewing distance for posters and large formats."),
        ],
    },
]


def build_block(entry: dict) -> str:
    url = HOST + entry["url"]
    data = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": entry["name"],
        "description": entry["description"],
        "url": url,
        "step": [
            {"@type": "HowToStep", "name": name, "text": text}
            for name, text in entry["steps"]
        ],
    }
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    payload = payload.replace("</", "<\\/")
    indented = "\n".join("  " + line if line else line for line in payload.splitlines())
    return f"{START}\n  <script type=\"application/ld+json\">\n{indented}\n  </script>\n  {END}"


def apply(path: Path, block: str) -> bool:
    text = path.read_text(encoding="utf-8")
    if START in text and END in text:
        start = text.index(START)
        end = text.index(END, start) + len(END)
        new_text = text[:start] + block + text[end:]
    else:
        match = re.search(r"</head>", text, flags=re.IGNORECASE)
        if not match:
            raise SystemExit(f"No </head> tag in {path}")
        new_text = text[: match.start()] + block + "\n" + text[match.start():]
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    changed = 0
    for entry in HOWTOS:
        path = ROOT / entry["path"]
        if not path.is_file():
            raise SystemExit(f"Missing page: {entry['path']}")
        if apply(path, build_block(entry)):
            changed += 1
    print(f"HowTo schema on {len(HOWTOS)} pages, {changed} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
