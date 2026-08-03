import os
import smtplib
import urllib.parse
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import feedparser  # Iske liye requirements.txt mein feedparser add karein

SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD")
RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL")


def fetch_stock_updates():
  """Google News RSS Feed se Indian Stock Market ki LIVE news fetch karta hai."""
  query = "Indian stock market order win OR quarterly results"
  encoded_query = urllib.parse.quote(query)
  rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-IN&gl=IN&ceid=IN:en"

  feed = feedparser.parse(rss_url)

  stocks_alert = []
  # Sirf top 5 latest news nikalenge
  for entry in feed.entries[:5]:
    stocks_alert.append({
        "title": entry.title,
        "link": entry.link,
        "published": getattr(entry, "published", "Recently"),
    })

  return stocks_alert


def send_email():
  stocks = fetch_stock_updates()

  if not stocks:
    print("Koi new updates nahi mili.")
    return

  rows = ""
  for s in stocks:
    rows += f"""
        <tr style="border-bottom: 1px solid #ddd;">
            <td style="padding: 10px; font-weight: bold; color: #1a237e;">
                <a href="{s['link']}" target="_blank" style="text-decoration: none; color: #1a237e;">{s['title']}</a>
            </td>
            <td style="padding: 10px; color: #666; font-size: 12px;">{s['published']}</td>
        </tr>
        """

  body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: #f4f6f9; padding: 20px;">
        <div style="max-width: 650px; background: white; margin: auto; padding: 20px; border-radius: 8px;">
            <h2 style="color: #0d47a1; margin-bottom: 5px;">🔥 LIVE High-Impact Stock News</h2>
            <p style="color: #666; font-size: 13px;">Latest Market Updates & Big Deals</p>
            <hr style="border: 0; border-top: 1px solid #eee;">
            
            <table style="width: 100%; border-collapse: collapse; margin-top: 15px; text-align: left; font-size: 14px;">
                <thead>
                    <tr style="background-color: #f5f5f5; color: #555;">
                        <th style="padding: 10px;">News Title</th>
                        <th style="padding: 10px;">Time</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """

  msg = MIMEMultipart()
  msg['From'] = SENDER_EMAIL
  msg['To'] = RECEIVER_EMAIL
  msg['Subject'] = '🚨 Live Stock Market News & Order Wins'
  msg.attach(MIMEText(body, 'html'))

  try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(SENDER_EMAIL, EMAIL_PASSWORD)
    server.send_message(msg)
    server.quit()
    print('Live News Alert Email Sent!')
  except Exception as e:
    print(f'Error: {e}')


if __name__ == '__main__':
  send_email()
