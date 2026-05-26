import requests
from bs4 import BeautifulSoup
import re
import time
import config

# Generate search queries dynamically from config
def generate_search_queries():
    """Generate search queries from TARGET_LOCATIONS and TARGET_ROLES"""
    queries = []
    
    for location in config.TARGET_LOCATIONS:
        for role in config.TARGET_ROLES:
            # Basic search
            queries.append(f"{role} {location} careers email")
            queries.append(f"{role} {location} HR email")
    
    # Add career page searches
    for location in config.TARGET_LOCATIONS:
        queries.append(f"site:careers.*.com internship {location}")
        queries.append(f"site:jobs.*.com internship {location}")
    
    return queries

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

EMAIL_REGEX = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

def valid_email(email):
    """Check if email is valid and not in blocked list"""
    email_lower = email.lower()
    
    # Check against blocked keywords from config
    for keyword in config.BLOCKED_KEYWORDS:
        if keyword in email_lower:
            return False
    
    # Check for image extensions
    if any(ext in email_lower for ext in ['.png', '.jpg', '.jpeg', '.gif', '.svg']):
        return False
    
    # Check for test/example domains
    if any(domain in email_lower for domain in ['example.com', 'test.com', 'sample.com']):
        return False
    
    return True

def extract_emails(text):
    """Extract and filter email addresses from text"""
    
    emails = re.findall(EMAIL_REGEX, text)
    
    cleaned = []
    
    for email in emails:
        # Skip invalid emails
        if not valid_email(email):
            continue
        
        email_lower = email.lower()
        
        # Prioritize HR, careers, recruitment emails
        if any(keyword in email_lower for keyword in ['hr', 'careers', 'recruitment', 'jobs', 'talent', 'hiring']):
            cleaned.insert(0, email)  # Add to front
        else:
            cleaned.append(email)
    
    return list(dict.fromkeys(cleaned))  # Remove duplicates while preserving order

def search_google(query):
    """Search Google and extract result URLs"""
    
    try:
        url = f"https://www.google.com/search?q={query}"
        
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=config.REQUEST_TIMEOUT
        )
        
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )
        
        links = []
        
        for a in soup.find_all("a", href=True):
            href = a.get("href")
            
            if href and "/url?q=" in href:
                link = href.split("/url?q=")[1].split("&")[0]
                
                # Filter out Google's own links
                if "google.com" not in link and "youtube.com" not in link:
                    links.append(link)
        
        return list(dict.fromkeys(links))  # Remove duplicates
    
    except Exception as e:
        print(f"Error searching Google for '{query}': {e}")
        return []

def scrape_page(url):
    """Scrape a webpage and extract emails"""
    
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=config.REQUEST_TIMEOUT
        )
        
        text = response.text
        
        emails = extract_emails(text)
        
        return emails
    
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return []

def get_jobs():
    """Main function to search and extract job emails"""
    
    jobs = []
    visited_emails = set()
    visited_urls = set()
    
    print("\n" + "="*60)
    print("🔍 Starting Dynamic Job Search...")
    print("="*60 + "\n")
    
    # Generate queries from config
    search_queries = generate_search_queries()
    
    print(f"📋 Generated {len(search_queries)} search queries")
    print(f"📍 Locations: {', '.join(config.TARGET_LOCATIONS)}")
    print(f"💼 Roles: {', '.join(config.TARGET_ROLES[:3])}... (+{len(config.TARGET_ROLES)-3} more)")
    print()
    
    for query in search_queries:
        print(f"🔎 Searching: {query}")
        
        # Search Google for this query
        links = search_google(query)
        
        print(f"   Found {len(links)} links")
        
        # Scrape top N results (from config)
        for link in links[:config.MAX_LINKS_PER_QUERY]:
            
            # Skip if already visited
            if link in visited_urls:
                continue
            
            visited_urls.add(link)
            
            print(f"   📄 Checking: {link[:60]}...")
            
            # Extract emails from page
            emails = scrape_page(link)
            
            for email in emails:
                if email not in visited_emails:
                    visited_emails.add(email)
                    
                    jobs.append({
                        "email": email,
                        "source": link,
                        "query": query
                    })
                    
                    print(f"      ✅ Found: {email}")
            
            # Rate limiting to avoid being blocked
            time.sleep(config.DELAY_BETWEEN_REQUESTS)
        
        # Delay between queries
        time.sleep(config.DELAY_BETWEEN_QUERIES)
    
    print("\n" + "="*60)
    print(f"✅ Search Complete! Found {len(jobs)} unique emails")
    print("="*60 + "\n")
    
    return jobs

# For testing
if __name__ == "__main__":
    print("Testing scraper...")
    jobs = get_jobs()
    
    print("\n📊 Results:")
    for i, job in enumerate(jobs[:10], 1):  # Show first 10
        print(f"{i}. {job['email']}")
        print(f"   Source: {job['source'][:60]}...")
        print(f"   Query: {job['query']}")
        print()

# Made with Bob
