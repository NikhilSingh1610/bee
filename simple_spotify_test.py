
    
        
import subprocess
import time

def test_spotify_direct():
    song = "Raha Hai Na Tu"
    print(f"🎵 Trying to play: {song}")
    
    try:
        # Start Spotify if not running
        subprocess.run(['powershell', '-Command', 
                       'if (-not (Get-Process spotify -ErrorAction SilentlyContinue)) { Start-Process "spotify.exe" }'], 
                      capture_output=True)
        time.sleep(4)
        
        # Focus Spotify
        subprocess.run(['powershell', '-Command',
                       'Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }'],
                      capture_output=True)
        time.sleep(1.5)
        
        # Open search bar
        subprocess.run(['powershell', '-Command',
                       'Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait("^l")'],
                      capture_output=True)
        time.sleep(0.6)
        
        # Select all and type song
        subprocess.run(['powershell', '-Command',
                       'Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait("^a")'],
                      capture_output=True)
        time.sleep(0.4)
        
        subprocess.run(['powershell', '-Command',
                       f'Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait("{song}")'],
                      capture_output=True)
        time.sleep(2.5)
        
        # Press ENTER to select first result
        subprocess.run(['powershell', '-Command',
                       'Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait("{{ENTER}}")'],
                      capture_output=True)
        time.sleep(3)
        
        # Optional: Backup - press space to play/pause
        subprocess.run(['powershell', '-Command',
                       'Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(" ")'],
                      capture_output=True)
        
        print("✅ Automation completed. Check if song is playing.")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_spotify_direct()
