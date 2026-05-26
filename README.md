# 🤖 Gmail Internship Automation Bot - Advanced Edition

Fully automated bot that **dynamically searches for internships** across multiple locations, **extracts company emails**, and **sends personalized applications** with your resume via Gmail API. Runs 24/7 on Render.

## 🎯 What It Does

```
Render Server (Daily at 9 AM)
        ↓
Dynamic Google Search
  (Bangalore, Chennai, Coimbatore, Remote)
        ↓
Extract Career Pages & HR Emails
        ↓
Filter & Deduplicate
        ↓
Generate Personalized Email
        ↓
Attach Resume (PDF)
        ↓
Send via Gmail API
        ↓
Store in SQLite Database
```

## ✨ Features

- ✅ **Dynamic Job Search** - Google search for internships across multiple locations
- ✅ **Multi-Location Support** - Bangalore, Chennai, Coimbatore, Remote
- ✅ **Multi-Role Search** - AI/ML, DevOps, Backend, GenAI, Cloud internships
- ✅ **Smart Email Extraction** - Prioritizes HR, careers, recruitment emails
- ✅ **Intelligent Filtering** - Blocks spam, noreply, and invalid emails
- ✅ **Deduplication** - SQLite database tracks sent applications
- ✅ **Rate Limiting** - Configurable delays to avoid spam flags
- ✅ **Gmail API Integration** - OAuth2 authentication
- ✅ **Resume Attachment** - Automatically attaches your PDF resume
- ✅ **Daily Scheduling** - Runs at configurable time
- ✅ **Cloud Deployment** - Runs 24/7 on Render

## ⚠️ IMPORTANT WARNINGS

### 🚨 Scraping Limitations

**Google may block your requests if:**
- Too many requests in short time
- Requests from same IP repeatedly
- No delays between requests

**Current implementation uses basic scraping which may:**
- Get blocked by Google
- Return limited results
- Miss some job listings

### 🔒 Better Alternatives (Recommended)

For production use, consider these APIs:

1. **[Serper API](https://serper.dev)** - $50/month for 5000 searches
   - More reliable than scraping
   - No blocking issues
   - Better results

2. **[SerpAPI](https://serpapi.com)** - $50/month for 5000 searches
   - Google search API
   - JSON results
   - Easy integration

3. **[Bright Data](https://brightdata.com)** - Enterprise scraping
   - Rotating proxies
   - No blocks
   - Professional solution

### 📧 Gmail Sending Limits

**Free Gmail accounts:**
- 500 emails per day maximum
- May flag as spam if too many at once
- Need delays between sends

**Recommendations:**
- Start with 20-30 emails per day
- Increase gradually
- Monitor spam reports
- Use professional email content

### ⚖️ Legal & Ethical Considerations

**DO:**
- ✅ Only apply to relevant positions
- ✅ Personalize your applications
- ✅ Respect company preferences
- ✅ Follow up professionally

**DON'T:**
- ❌ Mass spam companies
- ❌ Apply to irrelevant positions
- ❌ Ignore opt-out requests
- ❌ Violate terms of service

## 📁 Project Structure

```
internship_bot/
│
├── app.py                 # Main bot with scheduling & email sending
├── scraper.py            # Dynamic job scraper (Google search)
├── gmail_auth.py         # Gmail OAuth2 authentication
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── credentials.json      # Google OAuth credentials (SECRET)
├── token.pickle         # Auth token (SECRET)
├── resume.pdf           # Your resume
├── sent_jobs.db         # SQLite database (auto-created)
├── .gitignore           # Protects sensitive files
└── README.md            # This file
```

## 🚀 Setup Instructions

### Step 1: Enable Gmail API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable **Gmail API**
4. Go to **Credentials** → **Create Credentials** → **OAuth 2.0 Client ID**
5. Application type: **Desktop app**
6. Download credentials as `credentials.json`
7. Place `credentials.json` in the project root

### Step 2: Install Dependencies

```bash
cd internship_bot
pip install -r requirements.txt
```

### Step 3: Authenticate Gmail (REQUIRED ONCE)

**⚠️ You MUST do this step locally before deploying to Render**

```bash
python gmail_auth.py
```

This will:
- Open browser for Gmail login
- Ask for permissions to send emails
- Create `token.pickle` file (contains auth token)

**Login with:** `mahasrinavin@gmail.com`

### Step 4: Add Your Resume

Replace the placeholder `resume.pdf` with your actual resume:

```bash
# Delete placeholder
rm resume.pdf

# Add your resume (must be named resume.pdf)
cp /path/to/your/resume.pdf resume.pdf
```

### Step 5: Customize Configuration

Edit `config.py` to adjust settings:

```python
MAX_EMAILS_PER_RUN = 50  # Start with 20-30 for safety
DELAY_BETWEEN_EMAILS = 3  # Seconds between emails
SCHEDULE_TIME = "09:00"  # When to run daily
```

### Step 6: Customize Email Content

Edit `app.py` to personalize your application:

```python
subject = f"Application for Internship - YOUR NAME"

body = f"""
Dear Hiring Team,

I am YOUR NAME from YOUR COLLEGE pursuing YOUR DEGREE.

I have hands-on experience in:
- YOUR SKILLS
- YOUR TECHNOLOGIES
- YOUR EXPERTISE

Please find my resume attached for your consideration.

Best regards,
YOUR NAME
YOUR EMAIL
"""
```

### Step 7: Customize Search Queries

Edit `scraper.py` to target specific roles/locations:

```python
SEARCH_QUERIES = [
    "AI internship Bangalore careers email",
    "Machine Learning internship Chennai HR email",
    # Add more queries
]
```

### Step 8: Test Locally (IMPORTANT)

```bash
python app.py
```

**Monitor the output:**
- Check if emails are being found
- Verify email quality
- Ensure no errors
- Test with small batch first

Press `Ctrl+C` to stop.

## 🌐 Deploy to Render

### Step 1: Push to GitHub

```bash
cd internship_bot
git init
git add .
git commit -m "Initial commit - Internship automation bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/internship_bot.git
git push -u origin main
```

**⚠️ IMPORTANT:** The `.gitignore` file ensures `credentials.json` and `token.pickle` are NOT pushed to GitHub.

### Step 2: Create Render Account

1. Go to [Render](https://render.com)
2. Sign up with GitHub
3. Authorize Render to access your repositories

### Step 3: Create Background Worker

1. Click **New +** → **Background Worker**
2. Connect your GitHub repository: `internship_bot`
3. Configure:
   - **Name:** `internship-bot`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`

### Step 4: Add Secret Files

**⚠️ CRITICAL STEP:** Upload sensitive files as Render secrets

1. In Render dashboard, go to your service
2. Navigate to **Environment** → **Secret Files**
3. Add two secret files:

   **File 1: credentials.json**
   - Click **Add Secret File**
   - Filename: `credentials.json`
   - Contents: Paste your entire `credentials.json` content

   **File 2: token.pickle**
   - Click **Add Secret File**
   - Filename: `token.pickle`
   - Contents: Upload your `token.pickle` file (binary)

### Step 5: Add Environment Variables (Optional)

For advanced features, add these environment variables:

- `SERPER_API_KEY` - For Serper API (recommended)
- `OPENAI_API_KEY` - For AI-generated emails (future feature)

### Step 6: Deploy

1. Click **Create Background Worker**
2. Wait for deployment to complete
3. Check logs to verify it's running

## 📊 Monitoring

### View Logs

In Render dashboard:
- Go to your service
- Click **Logs** tab
- You should see:
  ```
  🚀 Internship Bot is running...
  ⏰ Will search and send emails daily at 09:00
  📧 Max emails per run: 50
  ```

### Check Email Sending

After scheduled time, check logs for:
```
🔍 Starting Dynamic Job Search...
🔎 Searching: AI internship Bangalore careers email
   Found 10 links
   📄 Checking: https://company.com/careers...
      ✅ Found: hr@company.com
📊 Summary:
   ✅ Sent: 15
   ⏭️  Skipped: 5
   📧 Total processed: 20
```

### Database

The bot automatically creates `sent_jobs.db` to track sent applications:

```sql
CREATE TABLE sent_jobs (
    email TEXT UNIQUE,
    company TEXT,
    sent_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

View sent emails:
```bash
sqlite3 sent_jobs.db "SELECT * FROM sent_jobs ORDER BY sent_date DESC LIMIT 10;"
```

## 🔄 Updating the Bot

### Update Email Content

```bash
# Edit app.py locally
nano app.py

# Commit and push
git add app.py
git commit -m "Update email content"
git push
```

Render auto-deploys the changes.

### Update Search Queries

```bash
# Edit scraper.py
nano scraper.py

# Commit and push
git add scraper.py
git commit -m "Add more search queries"
git push
```

### Update Configuration

```bash
# Edit config.py
nano config.py

# Commit and push
git add config.py
git commit -m "Update configuration"
git push
```

## ⚙️ Configuration Options

### config.py Settings

```python
# Email limits
MAX_EMAILS_PER_RUN = 50  # Max emails per run
DELAY_BETWEEN_EMAILS = 3  # Seconds between emails

# Scraping settings
MAX_LINKS_PER_QUERY = 10  # Links to check per query
REQUEST_TIMEOUT = 10  # Page load timeout
DELAY_BETWEEN_REQUESTS = 2  # Delay between page requests
DELAY_BETWEEN_QUERIES = 3  # Delay between search queries

# Schedule
SCHEDULE_TIME = "09:00"  # Daily run time (24-hour format)
```

### Customize Search Locations

Edit `scraper.py`:

```python
SEARCH_QUERIES = [
    # Add your preferred locations
    "AI internship Mumbai careers email",
    "ML internship Pune HR email",
    "DevOps internship Hyderabad careers",
]
```

### Customize Job Roles

Edit `scraper.py`:

```python
SEARCH_QUERIES = [
    # Add your target roles
    "Data Science internship Bangalore",
    "Full Stack internship Chennai",
    "Mobile Developer internship Coimbatore",
]
```

## 🐛 Troubleshooting

### "Import could not be resolved" errors

These are IDE warnings. The packages will be installed on Render via `requirements.txt`.

### Google blocking requests

**Symptoms:**
- No results found
- Connection errors
- Empty email lists

**Solutions:**
1. Increase delays in `config.py`
2. Use Serper API (recommended)
3. Add rotating proxies
4. Reduce search frequency

### Authentication errors

- Ensure `token.pickle` was created locally first
- Verify both `credentials.json` and `token.pickle` are uploaded to Render
- Check that Gmail API is enabled in Google Cloud Console
- Regenerate token if expired

### No emails found

- Check if search queries are too specific
- Try broader search terms
- Verify Google isn't blocking requests
- Test scraper locally first
- Consider using Serper API

### Email not sending

- Check Render logs for errors
- Verify Gmail account permissions
- Ensure OAuth2 consent screen is configured
- Check Gmail sending limits (500/day max)
- Verify resume.pdf exists

### Bot stops running

- Check Render service status
- Review logs for Python errors
- Verify all dependencies are in `requirements.txt`
- Ensure Render plan supports background workers
- Check for memory/CPU limits

### Emails marked as spam

**Reduce spam risk:**
- Send fewer emails per day
- Add more delays between sends
- Personalize email content
- Use professional language
- Avoid spam trigger words
- Warm up your account gradually

## 📈 Advanced Features

### Option 1: Use Serper API (Recommended)

1. Sign up at [Serper.dev](https://serper.dev)
2. Get API key
3. Add to Render environment variables: `SERPER_API_KEY`
4. Update `scraper.py` to use Serper API

### Option 2: Add AI-Generated Emails

1. Sign up at [OpenAI](https://platform.openai.com)
2. Get API key
3. Add to Render environment variables: `OPENAI_API_KEY`
4. Update `app.py` to generate personalized emails

### Option 3: Add More Job Sources

Edit `scraper.py` to add:
- LinkedIn Jobs API
- Naukri API
- Indeed API
- Company career pages directly

### Option 4: Add Email Tracking

Track email opens and clicks:
- Use email tracking pixels
- Add UTM parameters to links
- Monitor engagement

## 🔒 Security Best Practices

1. **Never commit secrets** - Use `.gitignore`
2. **Use environment variables** - For API keys
3. **Rotate credentials** - Periodically update tokens
4. **Monitor logs** - Check for suspicious activity
5. **Limit permissions** - Only grant necessary Gmail scopes
6. **Use 2FA** - On your Gmail account
7. **Backup database** - Regularly backup `sent_jobs.db`

## 📝 Best Practices

### Email Content

- ✅ Professional tone
- ✅ Concise and clear
- ✅ Highlight relevant skills
- ✅ Include contact information
- ✅ Proofread carefully

### Application Strategy

- ✅ Target relevant positions only
- ✅ Research companies first
- ✅ Customize for each role
- ✅ Follow up appropriately
- ✅ Track responses

### Technical

- ✅ Test locally first
- ✅ Start with small batches
- ✅ Monitor logs regularly
- ✅ Update resume frequently
- ✅ Keep dependencies updated

## 📧 Contact

For issues or questions:
- Email: mahasrinavin@gmail.com
- GitHub: [Your GitHub Profile]

## 📄 License

MIT License - Feel free to modify and use for your needs.

## 🙏 Acknowledgments

- Google Gmail API
- BeautifulSoup for web scraping
- Render for hosting
- Python community

---

**⚠️ DISCLAIMER:** This bot is for educational purposes. Use responsibly and ethically. Respect company policies and email best practices. The authors are not responsible for misuse or violations of terms of service.

**Happy Job Hunting! 🎯**
