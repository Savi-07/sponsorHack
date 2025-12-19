# Google Meet Bot - MVP Guide

<!-- DOWNLOAD_STATS_START -->
## 📊 Downloads
![Total Downloads](https://img.shields.io/badge/Total%20Downloads-0-blue)
![Latest Release](https://img.shields.io/badge/Latest%20Release-v1.0.0-green)
<!-- DOWNLOAD_STATS_END -->

## Overview
This is a Minimum Viable Product (MVP) that creates fake entries in Google Meet using Python and Selenium. It opens multiple tabs in a **single Chrome window** in incognito mode (bypassing the Google ID requirement) and automatically joins a meeting with specified names. **Camera and microphone are disabled for all entries.**

## Prerequisites
- **Python 3.7+** installed on your system
- **Google Chrome** browser installed
- Windows/Mac/Linux with at least 2GB RAM (4GB+ recommended for multiple instances)

## Installation & Setup

### Step 1: Install Python Dependencies

Open Command Prompt (or PowerShell) and navigate to this folder:

```bash
cd path\to\gmeet-bot-mvp
```

Then install the required libraries:

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install undetected-chromedriver selenium
```

### Step 2: Test the Script

Before creating the .exe, test the script to make sure everything works:

```bash
python meet_bot.py
```

Follow the prompts:
1. Paste your Google Meet link
2. Enter comma-separated names (e.g., `Alice, Bob, Charlie`)
3. The bots will open in separate tabs of a single Chrome window
4. Camera and microphone will be disabled for all entries
5. **You (or the host) must manually click "Admit" for each bot in the Google Meet interface**

## Creating the .exe File

### Step 1: Install PyInstaller

```bash
pip install pyinstaller
```

### Step 2: Build the Executable

In the command prompt/PowerShell, run:

```bash
pyinstaller --onefile meet_bot.py
```

**Options explained:**
- `--onefile` creates a single .exe file instead of multiple files
- Other useful options:
  - `--icon=icon.ico` - Add a custom icon
  - `--windowed` - Hide the console window (optional)
  - `--add-data "path:."` - Include additional files if needed

### Step 3: Find Your .exe

The generated executable will be in the `dist/` folder:

```
gmeet-bot-mvp/
├── dist/
│   └── meet_bot.exe  ← Your application
├── build/
├── meet_bot.spec
├── meet_bot.py
└── requirements.txt
```

### Step 4: Run the .exe

Double-click `meet_bot.exe` to run the application. It will:
1. Open a command window
2. Ask for the Google Meet link
3. Ask for comma-separated names
4. Launch a single Chrome window with multiple tabs for each bot
5. Camera and microphone will be off for all entries

## Usage

### Example:

```
Paste GMeet Link: https://meet.google.com/abc-defg-hij
Enter names (comma separated): John, Alice, Bob, Charlie
```

This will launch 4 tabs in a single Chrome window trying to join the meeting with those names. All entries will have camera and microphone disabled.

## Important Features ✨

- **Single Window, Multiple Tabs**: All bots open in separate tabs of ONE Chrome window (much lighter on resources)
- **Camera & Mic Disabled**: All entries have camera and microphone explicitly disabled
- **Incognito Mode**: Bypasses Google ID requirement
- **Easy to Use**: Simple console interface
- **Standalone .exe**: No Python needed to run

## Important Limitations ⚠️

1. **Hardware Requirements** (IMPROVED with tab-based approach):
   - 10-15 bots: Recommended for standard laptops
   - 20+ bots: May cause RAM issues on lower-end systems
   - Much lighter than multiple window approach

2. **Manual Admission Required**: Since bots join as incognito guests:
   - The meeting host must manually click "Admit" for each bot
   - You cannot automate the admission process
   - If the host rejects a bot, it will fail to join

3. **Google Detection**: 
   - `undetected-chromedriver` helps, but Google may still detect unusual activity
   - Use responsibly and moderately

4. **Chrome Compatibility**:
   - Requires Chrome to be installed on the system
   - May need to update Chrome periodically

## Customization

### Change Wait Time
Edit `meet_bot.py` and modify the `launch_bot_in_tab()` call in the main function:

```python
launch_bot_in_tab(shared_driver, target_link, user_name, wait_time=15)  # Wait 15 seconds instead of 10
```

### Enable Camera or Microphone
If you want to enable camera/microphone for specific entries, modify the prefs in `create_shared_driver()`:

```python
prefs = {
    "profile.default_content_setting_values.media_stream_mic": 1,  # 1 = Allow (was 2 = Block)
    "profile.default_content_setting_values.media_stream_camera": 1,  # 1 = Allow (was 2 = Block)
    "profile.default_content_settings.popups": 0
}
```

### Add More Browser Options
In `create_shared_driver()`, add to the `options`:

```python
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")
```

### Hide Console Window (for .exe)
When building the .exe, add the `--windowed` flag:

```bash
pyinstaller --onefile --windowed meet_bot.py
```

## Troubleshooting

### "undetected-chromedriver not found"
```bash
pip install undetected-chromedriver
```

### "Chrome is not installed"
Install Google Chrome from: https://www.google.com/chrome/

### "Bot doesn't find the join button"
Google Meet's HTML changes frequently. Try:
1. Wait longer before clicking: Increase `wait_time` parameter
2. Update the libraries: `pip install --upgrade undetected-chromedriver selenium`

### "System freezes with multiple bots"
Reduce the number of bots. Each bot uses ~100-200MB RAM.

### ".exe takes a long time to start"
- This is normal; PyInstaller bundles Python and all dependencies
- On first run, it extracts everything (~200MB+)
- Subsequent runs are faster

## Disclaimer

This tool is for **educational purposes only**. Use responsibly:
- Use only on meetings you own or have explicit permission for
- Don't spam or disrupt public meetings
- Be aware of terms of service and local regulations

## License

Open source - feel free to modify and distribute.

---

**Need Help?**
- Check that Chrome is fully updated
- Ensure you're using the latest Python version
- Test with 2-3 bots first before scaling up
