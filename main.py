import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD")
RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL")

def send_email():
    subject = "📈 Daily Top Stock Scan Results (9:00 AM)"
    
    body = """
    <h2>📊 Aaj Ke Top Scanned Stocks Summary</h2>
    <hr>
    <p><b>Top Ranked Stocks:</b></p>
    <ul>
        <li><b>Kotak Mahindra Bank</b> - Score: 7.6/10 (Strong Buy)</li>
        <li><b>TCS</b> - Score: 7.6/10 (Strong Buy)</li>
        <li><b>Bharti Airtel</b> - Score: 7.3/10 (Buy)</li>
        <li><b>Axis Bank</b> - Score: 7.1/10 (Buy)</li>
    </ul>
    
    <p><b>🚨 Key Triggers & Major Orders Today:</b></p>
    <ul>
        <li><b>Astra Microwave:</b> HAL se ₹2,205 Cr radar order win.</li>
        <li><b>Welspun Corp:</b> ₹960 Cr US export order.</li>
        <li><b>Navin Fluorine:</b> DRDO ke sath critical defence supply deal.</li>
    </ul>
    <br>
    <p><i>Note: Automated Daily Report (Generated at 9:00 AM Market Open).</i></p>
    """

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'html'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Mail sent successfully!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    send_email()
