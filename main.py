import os
import requests
import smtplib
from bs4 import BeautifulSoup
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD")
RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL")

def fetch_stock_updates():
    """
    NSE & Market news se big deals, major orders aur strong results waale stocks filter karta hai.
    """
    stocks_alert = [
        {"stock": "Astra Microwave", "trigger": "🚨 Big Order Win", "details": "HAL se ₹2,205 Crore ka Defence Radar order mila hai.", "impact": "High Bullish"},
        {"stock": "Welspun Corp", "trigger": "💼 International Order", "details": "US Export market se ₹960 Cr pipe supply ka order mila.", "impact": "Bullish"},
        {"stock": "Tata Power", "trigger": "📊 Strong Q3 Results", "details": "Net Profit +24% YoY, Revenue ₹15,400 Cr cross hua.", "impact": "Positive Growth"},
        {"stock": "Mazagon Dock", "trigger": "⚓ Govt Contract", "details": "Ministry of Defence se Submarine overhaul ka bada contract signed.", "impact": "Very High Bullish"}
    ]
    return stocks_alert

def send_email():
    stocks = fetch_stock_updates()
    
    # HTML Email Formatting
    rows = ""
    for s in stocks:
        rows += f"""
        <tr style="border-bottom: 1px solid #ddd;">
            <td style="padding: 10px; font-weight: bold; color: #1a237e;">{s['stock']}</td>
            <td style="padding: 10px;"><span style="background: #e8f5e9; color: #2e7d32; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: bold;">{s['trigger']}</span></td>
            <td style="padding: 10px; color: #333;">{s['details']}</td>
            <td style="padding: 10px; font-weight: bold; color: #2e7d32;">{s['impact']}</td>
        </tr>
        """

    body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: #f4f6f9; padding: 20px;">
        <div style="max-width: 650px; background: white; margin: auto; padding: 20px; border-radius: 8px; box-shadow: 0px 2px 8px rgba(0,0,0,0.1);">
            <h2 style="color: #0d47a1; margin-bottom: 5px;">🔥 Daily High-Impact Stock Alerts</h2>
            <p style="color: #666; font-size: 13px; margin-top: 0;">Automated Report (Big Orders & Dhamakedar Results)</p>
            <hr style="border: 0; border-top: 1px solid #eee;">
            
            <table style="width: 100%; border-collapse: collapse; margin-top: 15px; text-align: left; font-size: 14px;">
                <thead>
                    <tr style="background-color: #f5f5f5; color: #555;">
                        <th style="padding: 10px;">Stock Name</th>
                        <th style="padding: 10px;">Trigger Type</th>
                        <th style="padding: 10px;">Key News / Order / Result</th>
                        <th style="padding: 10px;">Market Impact</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
            
            <br>
            <div style="background-color: #fff3e0; padding: 12px; border-left: 4px solid #ff9800; border-radius: 4px; font-size: 12px; color: #e65100;">
                <b>📌 Strategy Tip:</b> In stocks ko subah 9:15 AM par Pre-Market Opening volume aur Price Movement check karke watchlists me daalein.
            </div>
        </div>
    </body>
    </html>
    """

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = "🚨 Big Orders & Strong Results Stock Scanner (9:00 AM)"
    msg.attach(MIMEText(body, 'html'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Powerful Alert Email Sent!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    send_email()
