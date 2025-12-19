import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import sys
from pathlib import Path

# Global driver instance - shared across all tabs
shared_driver = None

def create_shared_driver():
    """Create a single Chrome instance to be reused for all tabs"""
    global shared_driver
    
    options = uc.ChromeOptions()
    options.add_argument("--incognito")
    
    # Disable camera and microphone explicitly - Multiple methods
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-device-discovery-notifications")
    
    # Disable audio and video
    options.add_argument("--disable-media-session-api")
    
    # Block camera and microphone at OS level
    prefs = {
        "profile.default_content_setting_values.media_stream_mic": 2,  # 2 = Block
        "profile.default_content_setting_values.media_stream_camera": 2,  # 2 = Block
        "profile.default_content_settings.popups": 0,
        "profile.managed_default_content_settings.media_stream_mic": 2,
        "profile.managed_default_content_settings.media_stream_camera": 2
    }
    options.add_experimental_option("prefs", prefs)
    
    # Disable notifications
    options.add_argument("--disable-notifications")
    
    # Additional security - disable various features that might access media
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-plugins")
    
    print("[*] Creating shared Chrome instance with camera & mic disabled...")
    shared_driver = uc.Chrome(options=options)
    
    # Set preferences via JavaScript after browser starts
    time.sleep(1)
    try:
        # Disable getUserMedia
        script = """
        navigator.mediaDevices.getUserMedia = function() {
            return Promise.reject(new Error('Camera access denied'));
        };
        """
        shared_driver.execute_script(script)
    except:
        pass
    
    return shared_driver

def launch_bot_in_tab(driver, link, name, wait_time=10):
    """
    Launch a bot in a new tab of the shared Chrome window
    
    Args:
        driver: Shared Chrome driver instance
        link: Google Meet link
        name: Name to join with
        wait_time: Time to wait for page elements to load
    """
    try:
        # Open new tab
        driver.execute_script("window.open('');")
        # Switch to the new tab
        driver.switch_to.window(driver.window_handles[-1])
        
        print(f"[*] Opening tab for: {name}")
        
        # Disable media before loading the page
        disable_media_script = """
        Object.defineProperty(navigator, 'mediaDevices', {
            value: {
                getUserMedia: () => Promise.reject(new Error('Media access blocked')),
                enumerateDevices: () => Promise.resolve([])
            },
            writable: false
        });
        """
        driver.execute_script(disable_media_script)
        
        driver.get(link)
        
        # Wait for the page elements to load
        time.sleep(wait_time)
        
        try:
            # Find the name input field and type the name
            print(f"[*] Typing name: {name}")
            name_field = driver.find_element(By.XPATH, '//input[@type="text"]')
            name_field.clear()
            name_field.send_keys(name)
            time.sleep(1)
            
            # Click the 'Ask to join' button
            # Multiple possible XPaths since Google changes them occasionally
            join_btn = None
            xpaths_to_try = [
                "//span[contains(text(), 'Ask to join')]",
                "//button[contains(text(), 'Ask to join')]",
                "//div[contains(text(), 'Ask to join')]"
            ]
            
            for xpath in xpaths_to_try:
                try:
                    join_btn = driver.find_element(By.XPATH, xpath)
                    break
                except:
                    continue
            
            if join_btn:
                print(f"[✓] Found join button, clicking...")
                join_btn.click()
                time.sleep(2)
                print(f"[✓] Successfully sent join request for: {name}")
            else:
                print(f"[!] Could not find 'Ask to join' button for {name}")
                
        except Exception as e:
            print(f"[!] Failed to join for {name}. Error: {e}")
            
    except Exception as e:
        print(f"[!] Error launching bot for {name}: {e}")

def main():
    """Main function to run the bot"""
    global shared_driver
    
    print("\n" + "="*50)
    print("  Google Meet Bot - MVP (Tab-Based)")
    print("="*50 + "\n")
    
    try:
        # Get user input
        target_link = input("Paste GMeet Link: ").strip()
        
        if not target_link:
            print("[!] Error: Link cannot be empty")
            return
        
        names_input = input("Enter names (comma separated): ").strip()
        
        if not names_input:
            print("[!] Error: Names cannot be empty")
            return
        
        name_list = [n.strip() for n in names_input.split(",")]
        name_list = [n for n in name_list if n]  # Remove empty strings
        
        if not name_list:
            print("[!] Error: No valid names provided")
            return
        
        print(f"\n[*] Starting {len(name_list)} bot entries in separate tabs...")
        print("[*] All entries will open in a SINGLE Chrome window")
        print("[*] Camera and microphone are DISABLED for all entries")
        print("[*] Please admit each bot when prompted by Google Meet\n")
        
        # Create single shared Chrome instance
        shared_driver = create_shared_driver()
        time.sleep(2)
        
        # Open a new tab for each user
        for i, user_name in enumerate(name_list, 1):
            print(f"\n[{i}/{len(name_list)}] Opening tab for: {user_name}")
            launch_bot_in_tab(shared_driver, target_link, user_name)
            if i < len(name_list):
                time.sleep(2)  # Slight delay between tab launches
        
        print("\n" + "="*50)
        print("All bot entries launched in tabs!")
        print("="*50)
        print("\n[*] Chrome window will remain open with all tabs active")
        input("Press Enter to close Chrome and exit...")
        
        # Close the shared driver
        shared_driver.quit()
        
    except KeyboardInterrupt:
        print("\n[!] Script interrupted by user")
        if shared_driver:
            shared_driver.quit()
    except Exception as e:
        print(f"\n[!] Unexpected error: {e}")
        if shared_driver:
            shared_driver.quit()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
