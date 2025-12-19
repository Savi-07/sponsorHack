# 🤖 Google Meet Bot - MVP

> Automate Google Meet bot entries with ease. Creates multiple entries in a single Chrome window with camera and mic disabled.

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Releases](https://img.shields.io/github/v/release/your-username/gmeet-bot-mvp)](../../releases)
[![Downloads](https://img.shields.io/github/downloads/your-username/gmeet-bot-mvp/total)](../../releases)

## ✨ Features

- **🪟 Single Window, Multiple Tabs**: All bots open in separate tabs of ONE Chrome window (lightweight)
- **🔇 Camera & Mic Disabled**: All entries join with camera and microphone OFF
- **🕵️ Incognito Mode**: Bypasses Google ID requirement for joining
- **⚡ Easy to Use**: Simple console interface
- **📦 Standalone .exe**: No Python installation needed to run
- **🔧 Customizable**: Easily modify names, wait times, and browser settings

## 📋 Requirements

- **Python 3.7+** (for running from source)
- **Google Chrome** (latest version)
- **Windows/Mac/Linux** with at least 2GB RAM
- **.exe users**: No additional requirements

## 🚀 Quick Start

### Option 1: Download .exe (No Python needed)

1. Go to [Releases](../../releases)
2. Download the latest `meet_bot.exe`
3. Double-click to run
4. Follow the prompts:
   - Paste your Google Meet link
   - Enter comma-separated names
   - Sit back and relax! 🎉

### Option 2: Run from Source

```bash
# 1. Clone the repository
git clone https://github.com/your-username/gmeet-bot-mvp.git
cd gmeet-bot-mvp

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the script
python meet_bot.py
```

Follow the prompts:
1. Paste your Google Meet link
2. Enter comma-separated names (e.g., `Alice, Bob, Charlie`)
3. The bots will open in separate tabs
4. **Manually admit each bot** in the Google Meet interface

## 📦 Build Your Own .exe

Want to customize and create your own executable?

```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Build the .exe
pyinstaller --onefile meet_bot.py

# 3. Find your executable
# Look in the 'dist/' folder for 'meet_bot.exe'
```

**Build Options:**
```bash
# With custom icon
pyinstaller --onefile --icon=icon.ico meet_bot.py

# Without console window
pyinstaller --onefile --windowed meet_bot.py

# Both
pyinstaller --onefile --windowed --icon=icon.ico meet_bot.py
```

## 💡 Usage Example

```
Paste GMeet Link: https://meet.google.com/abc-defg-hij
Enter names (comma separated): John, Alice, Bob, Charlie
```

This launches 4 tabs in a single Chrome window, all attempting to join with those names and camera/mic disabled.

## ⚙️ Customization

### Change Wait Time

Edit `meet_bot.py` and modify the wait_time parameter:

```python
launch_bot_in_tab(shared_driver, target_link, user_name, wait_time=15)  # seconds
```

### Enable Camera or Microphone

In `create_shared_driver()`, change the media settings:

```python
prefs = {
    "profile.default_content_setting_values.media_stream_mic": 1,      # 1 = Allow
    "profile.default_content_setting_values.media_stream_camera": 1,   # 1 = Allow
    "profile.default_content_settings.popups": 0
}
```

### Add Browser Options

```python
options.add_argument("--start-maximized")
options.add_argument("--disable-notifications")
```

## ⚠️ Important Notes

### Hardware Requirements
| Bots | Recommendation |
|------|-----------------|
| 5-10 | Any modern laptop |
| 10-15 | Standard laptop (4GB+ RAM) |
| 20+ | Higher-end system or desktop |

### Limitations
- ✋ **Manual Admission Required**: The host must approve each bot entry
- 🔍 **Google Detection**: May trigger Google's security measures if overused
- 🌐 **Chrome Dependency**: Requires Chrome browser
- ⏱️ **.exe startup**: First launch takes longer (Python extraction ~30 seconds)

## 📊 Track Downloads

Check how many people are using this tool:

```bash
python track_downloads.py
```

This generates a `download_stats.json` with detailed statistics about .exe downloads.

## 🔧 Troubleshooting

### "Chrome is not installed"
Download from: https://www.google.com/chrome/

### "undetected-chromedriver not found"
```bash
pip install undetected-chromedriver
```

### "Bot doesn't find the join button"
1. Increase wait time in the code
2. Update libraries: `pip install --upgrade undetected-chromedriver selenium`
3. Check if Google Meet updated their interface

### "System freezes with many bots"
Reduce the number of simultaneous bots (each uses ~100-200MB RAM)

### ".exe takes a long time to start"
This is normal! PyInstaller bundles Python and dependencies (~300MB). First launch extracts everything.

## 📁 Project Structure

```
gmeet-bot-mvp/
├── meet_bot.py                 # Main script
├── track_downloads.py          # Download tracker
├── requirements.txt            # Python dependencies
├── README_GITHUB.md           # This file
├── dist/
│   └── meet_bot.exe           # Standalone executable
└── build/                      # Build artifacts
```

## 📝 Configuration

Before uploading, update these in `track_downloads.py`:

```python
GITHUB_REPO = "your-username/gmeet-bot-mvp"  # Your GitHub path
```

## 🤝 Contributing

Found a bug or have a suggestion? 
1. [Open an Issue](../../issues)
2. [Submit a Pull Request](../../pulls)

## ⚖️ Disclaimer

**For educational purposes only.** Use responsibly:
- ✅ Use on meetings you own or have permission for
- ❌ Don't spam or disrupt public meetings
- ⚠️ Be aware of Google Meet's Terms of Service
- 🏛️ Check local regulations regarding automation

## 📄 License

This project is open source under the MIT License. See [LICENSE](LICENSE) file for details.

---

## 🚀 Getting Started Checklist

- [ ] Install Python 3.7+ (if running from source)
- [ ] Install Google Chrome
- [ ] Clone/download this repository
- [ ] Run `pip install -r requirements.txt`
- [ ] Test with `python meet_bot.py`
- [ ] (Optional) Build .exe with PyInstaller
- [ ] Upload to GitHub Releases
- [ ] Share the link! 🎉

---

**Last Updated:** December 2024  
**Status:** ✅ Active & Maintained

