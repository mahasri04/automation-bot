from gmail_auth import gmail_authenticate
from scraper import get_jobs
import config

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

import base64
import sqlite3
import schedule
import time
import logging
import requests

# Setup logging
logging.basicConfig(
    filename=config.LOG_FILE,
    level=getattr(logging, config.LOG_LEVEL),
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Also log to console
console = logging.StreamHandler()
console.setLevel(logging.INFO)
logging.getLogger('').addHandler(console)

logger = logging.getLogger(__name__)

service = gmail_authenticate()

# Initialize database with improved schema
conn = sqlite3.connect(config.DATABASE_NAME)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sent_jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL,
    company TEXT,
    source_url TEXT,
    query TEXT,
    sent_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(email, company)
)
""")

conn.commit()
logger.info("Database initialized successfully")

def already_sent(email, company="Unknown"):
    """Check if we've already sent an email to this address for this company"""
    cursor.execute(
        "SELECT * FROM sent_jobs WHERE email=? AND company=?",
        (email, company)
    )
    return cursor.fetchone() is not None

def mark_sent(email, company, source_url="", query=""):
    """Mark an email as sent in the database"""
    try:
        cursor.execute(
            "INSERT INTO sent_jobs(email, company, source_url, query) VALUES(?, ?, ?, ?)",
            (email, company, source_url, query)
        )
        conn.commit()
        logger.info(f"Marked as sent: {email} ({company})")
    except sqlite3.IntegrityError:
        logger.warning(f"Email {email} for {company} already exists in database")

def send_telegram_notification(message):
    """Send notification to Telegram"""
    if not config.TELEGRAM_BOT_TOKEN or not config.TELEGRAM_CHAT_ID:
        return
    
    try:
        url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/sendMessage"
        data = {
            "chat_id": config.TELEGRAM_CHAT_ID,
            "text": message,
            "parse_mode": "HTML"
        }
        requests.post(url, data=data, timeout=10)
        logger.info("Telegram notification sent")
    except Exception as e:
        logger.error(f"Failed to send Telegram notification: {e}")

def extract_company_name(source_url):
    """Extract company name from URL"""
    try:
        # Extract domain name
        from urllib.parse import urlparse
        domain = urlparse(source_url).netloc
        # Remove www. and common TLDs
        company = domain.replace('www.', '').split('.')[0]
        return company.title()
    except:
        return "Unknown"

def send_email(to_email, company, source_url=""):
    """Send internship application email with resume attachment"""
    
    subject = f"Application for Internship - Maha Sri S"

    body = f"""
Dear Hiring Team,

I am Maha Sri S from Coimbatore Institute of Technology pursuing 4th year Integrated M.Sc.

I have hands-on experience in:
- AI/ML & Machine Learning
- RAG Systems & Generative AI
- AWS, Azure & Cloud Deployment
- Kubernetes & DevOps
- Backend APIs & Python Development

I am actively seeking internship opportunities to apply my skills and contribute to innovative projects.

Please find my resume attached for your consideration.

Best regards,
Maha Sri S
mahasrinavin@gmail.com
"""

    message = MIMEMultipart()

    message['to'] = to_email
    message['subject'] = subject

    message.attach(MIMEText(body, 'plain'))

    filename = "resume.pdf"

    try:
        with open(filename, "rb") as attachment:

            part = MIMEBase(
                'application',
                'octet-stream'
            )

            part.set_payload(
                attachment.read()
            )

        encoders.encode_base64(part)

        part.add_header(
            'Content-Disposition',
            f'attachment; filename={filename}'
        )

        message.attach(part)

        raw = base64.urlsafe_b64encode(
            message.as_bytes()
        ).decode()

        send_message = {
            'raw': raw
        }

        service.users().messages().send(
            userId='me',
            body=send_message
        ).execute()

        logger.info(f"✅ Email sent successfully to {to_email} ({company})")
        print(f"✅ Email sent successfully to {to_email} ({company})")
        return True

    except FileNotFoundError:
        logger.error(f"❌ Error: resume.pdf not found")
        print(f"❌ Error: resume.pdf not found")
        return False
    except Exception as e:
        logger.error(f"❌ Error sending email to {to_email}: {e}")
        print(f"❌ Error sending email to {to_email}: {e}")
        return False

def process_jobs():
    """Main function to scrape jobs and send emails"""
    
    logger.info("="*50)
    logger.info("🤖 Starting Internship Bot...")
    logger.info("="*50)
    
    print("\n" + "="*50)
    print("🤖 Starting Internship Bot...")
    print("="*50 + "\n")
    
    # Get jobs from scraper
    jobs = get_jobs()
    
    if not jobs:
        logger.warning("⚠️  No jobs found. Will try again later.")
        print("⚠️  No jobs found. Will try again later.")
        return
    
    sent_count = 0
    skipped_count = 0
    companies_applied = []
    
    for job in jobs[:config.MAX_EMAILS_PER_RUN]:  # Limit emails per run
        email = job['email']
        source_url = job.get('source', '')
        query = job.get('query', '')
        
        # Extract company name from URL
        company = extract_company_name(source_url)
        
        # Skip if already sent to this email/company combination
        if already_sent(email, company):
            logger.info(f"⏭️  Skipping {email} ({company}) - already sent")
            print(f"⏭️  Skipping {email} ({company}) - already sent")
            skipped_count += 1
            continue
        
        # Send email
        if send_email(email, company, source_url):
            mark_sent(email, company, source_url, query)
            sent_count += 1
            companies_applied.append(f"{company} ({email})")
            
            # Add delay to avoid rate limiting
            time.sleep(config.DELAY_BETWEEN_EMAILS)
    
    # Summary
    summary = f"""
📊 Summary:
   ✅ Sent: {sent_count}
   ⏭️  Skipped: {skipped_count}
   📧 Total processed: {len(jobs[:config.MAX_EMAILS_PER_RUN])}
"""
    
    logger.info(summary)
    print("\n" + "="*50)
    print(summary)
    print("="*50 + "\n")
    
    # Send Telegram notification
    if sent_count > 0:
        telegram_message = f"""
🤖 <b>Internship Bot Report</b>

✅ <b>Sent:</b> {sent_count} applications
⏭️ <b>Skipped:</b> {skipped_count}

<b>Companies Applied:</b>
{chr(10).join(['• ' + c for c in companies_applied[:10]])}
{f'... and {len(companies_applied)-10} more' if len(companies_applied) > 10 else ''}
"""
        send_telegram_notification(telegram_message)

# Schedule the job to run daily at configured time
schedule.every().day.at(config.SCHEDULE_TIME).do(process_jobs)

logger.info("🚀 Internship Bot is running...")
logger.info(f"⏰ Will search and send emails daily at {config.SCHEDULE_TIME}")
logger.info(f"📧 Max emails per run: {config.MAX_EMAILS_PER_RUN}")

print("🚀 Internship Bot is running...")
print(f"⏰ Will search and send emails daily at {config.SCHEDULE_TIME}")
print(f"📧 Max emails per run: {config.MAX_EMAILS_PER_RUN}")
print("Press Ctrl+C to stop\n")

# Run once immediately on startup (optional - comment out if you don't want this)
# process_jobs()

# Keep the script running
while True:
    schedule.run_pending()
    time.sleep(60)

# Made with Bob
