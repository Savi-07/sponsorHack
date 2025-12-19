"""
GitHub Release Download Tracker
Tracks the number of downloads for .exe files from GitHub releases
and automatically updates README.md with download statistics
"""

import requests
import json
import re
from datetime import datetime
from pathlib import Path

# Configuration
GITHUB_REPO = "your-username/gmeet-bot-mvp"  # Update this with your GitHub username/repo
GITHUB_API_URL = f"https://api.github.com/repos/{GITHUB_REPO}/releases"
STATS_FILE = "download_stats.json"
README_FILE = "README.md"


def fetch_download_counts():
    """Fetch download counts from GitHub API"""
    try:
        headers = {
            "Accept": "application/vnd.github.v3+json",
        }
        
        # Optional: Add GitHub token for higher rate limits
        # headers["Authorization"] = "token YOUR_GITHUB_TOKEN"
        
        response = requests.get(GITHUB_API_URL, headers=headers, timeout=10)
        response.raise_for_status()
        
        releases = response.json()
        
        download_data = {
            "timestamp": datetime.now().isoformat(),
            "total_downloads": 0,
            "releases": []
        }
        
        for release in releases:
            release_info = {
                "tag": release["tag_name"],
                "name": release["name"],
                "published_at": release["published_at"],
                "exe_downloads": 0,
                "assets": []
            }
            
            for asset in release["assets"]:
                if asset["name"].endswith(".exe"):
                    asset_info = {
                        "name": asset["name"],
                        "downloads": asset["download_count"],
                        "size_mb": round(asset["size"] / (1024 * 1024), 2),
                        "url": asset["browser_download_url"]
                    }
                    release_info["assets"].append(asset_info)
                    release_info["exe_downloads"] += asset["download_count"]
                    download_data["total_downloads"] += asset["download_count"]
            
            if release_info["assets"]:  # Only include releases with .exe files
                download_data["releases"].append(release_info)
        
        return download_data
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from GitHub API: {e}")
        return None


def save_stats(data):
    """Save statistics to JSON file"""
    try:
        with open(STATS_FILE, "w") as f:
            json.dump(data, f, indent=2)
        print(f"✓ Download stats saved to {STATS_FILE}")
    except IOError as e:
        print(f"Error saving stats: {e}")


def update_readme(data):
    """Update README.md with download statistics"""
    try:
        with open(README_FILE, "r", encoding="utf-8") as f:
            readme_content = f.read()
        
        # Extract data for badges
        total_downloads = data['total_downloads']
        latest_release = data['releases'][0] if data['releases'] else None
        latest_tag = latest_release['tag'] if latest_release else "v1.0.0"
        
        # Create new stats section
        stats_section = f"""<!-- DOWNLOAD_STATS_START -->
## 📊 Downloads
![Total Downloads](https://img.shields.io/badge/Total%20Downloads-{total_downloads}-blue)
![Latest Release](https://img.shields.io/badge/Latest%20Release-{latest_tag}-green)

**Last Updated:** {datetime.now().strftime('%B %d, %Y at %H:%M UTC')}
<!-- DOWNLOAD_STATS_END -->"""
        
        # Replace the stats section
        pattern = r"<!-- DOWNLOAD_STATS_START -->.*?<!-- DOWNLOAD_STATS_END -->"
        new_readme = re.sub(pattern, stats_section, readme_content, flags=re.DOTALL)
        
        # If no existing section, add after title
        if new_readme == readme_content:
            new_readme = re.sub(
                r"(# [^\n]+\n)",
                r"\1\n" + stats_section + "\n",
                readme_content,
                count=1
            )
        
        with open(README_FILE, "w", encoding="utf-8") as f:
            f.write(new_readme)
        
        print(f"✓ README.md updated with download statistics")
        return True
    
    except Exception as e:
        print(f"Warning: Could not update README.md: {e}")
        return False


def display_stats(data):
    """Display download statistics in a readable format"""
    if not data:
        print("No data available")
        return
    
    print("\n" + "="*60)
    print("📊 GOOGLE MEET BOT - DOWNLOAD STATISTICS")
    print("="*60)
    print(f"Last Updated: {data['timestamp']}")
    print(f"Total Downloads (All .exe files): {data['total_downloads']:,}")
    print("="*60)
    
    for release in data.get("releases", []):
        print(f"\n📦 Release: {release['name']} ({release['tag']})")
        print(f"   Published: {release['published_at'][:10]}")
        print(f"   Total Downloads: {release['exe_downloads']:,}")
        
        for asset in release["assets"]:
            print(f"   ├─ {asset['name']}")
            print(f"   │  Downloads: {asset['downloads']:,}")
            print(f"   │  Size: {asset['size_mb']} MB")


def main():
    """Main function"""
    print("🔄 Fetching download statistics from GitHub...")
    
    data = fetch_download_counts()
    
    if data:
        display_stats(data)
        save_stats(data)
        
        # Update README with stats
        print("📝 Updating README.md...")
        update_readme(data)
        
        print("\n✓ All done!")
    else:
        print("Failed to fetch statistics")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
