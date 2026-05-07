#!/usr/bin/env python3
"""Test email connection to Gmail"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Gmail SMTP settings
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
EMAIL_ADDRESS = "shalakawagh22@gmail.com"
EMAIL_PASSWORD = "thsyceouvdwuluip"

print("Testing Gmail SMTP connection...\n")
print(f"Server: {SMTP_SERVER}:{SMTP_PORT}")
print(f"From: {EMAIL_ADDRESS}\n")

# Test 1: Send to self
print("=" * 50)
print("TEST 1: Sending to same email (self)")
print("=" * 50)
try:
    server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, timeout=10)
    print("✓ Connected to SMTP server")
    
    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    print("✓ Login successful!")
    
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = EMAIL_ADDRESS
    msg['Subject'] = 'Test Email 1 - Same Address'
    msg.attach(MIMEText("This is a test email to self.", 'plain'))
    
    server.sendmail(EMAIL_ADDRESS, [EMAIL_ADDRESS], msg.as_string())
    print("✓ Test email sent successfully to self!\n")
    
    server.quit()
    
except Exception as e:
    print(f"✗ Error: {type(e).__name__}: {e}\n")

# Test 2: Send to external email
print("=" * 50)
print("TEST 2: Sending to external email")
print("=" * 50)
external_email = input("Enter external email to test (or press Enter to skip): ").strip()

if external_email:
    try:
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, timeout=10)
        print("✓ Connected to SMTP server")
        
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        print("✓ Login successful!")
        
        msg = MIMEMultipart()
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = external_email
        msg['Subject'] = 'Test Email 2 - External Address'
        msg.attach(MIMEText("This is a test email to external address.", 'plain'))
        
        print(f"Sending to: {external_email}")
        server.sendmail(EMAIL_ADDRESS, [external_email], msg.as_string())
        print(f"✓ Test email sent successfully to {external_email}!\n")
        
        server.quit()
        
    except smtplib.SMTPRecipientsRefused as e:
        print(f"✗ Recipients refused: {e}\n")
    except Exception as e:
        print(f"✗ Error: {type(e).__name__}: {e}\n")
else:
    print("Skipped external email test.\n")

print("=" * 50)
print("✓ Email configuration test complete!")
print("=" * 50)

