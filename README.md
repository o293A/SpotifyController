# 🎵 Spotify Controller

A minimal, always-on-top Spotify controller with visual status indicator and global keyboard control.

## ✨ Features

- **Visual Status Indicator**: Color-coded circle shows playback state
  - 🟢 **Green**: Currently playing
  - 🔴 **Red**: Paused
  - ⚫ **Gray**: No active playback or disconnected
- **Customizable Size**: Choose circle size (20-200px) with live preview
- **Transparent Window**: Only the circle is visible, no background box
- **Dark Mode Configuration**: Clean, Spotify-themed setup interface
- **Global Hotkey**: Press `²` key anywhere to toggle play/pause
- **Always On Top**: Stays visible over all other windows
- **Draggable**: Left-click and drag to reposition
- **Auto-Updates**: Status refreshes every 2 seconds

## 📦 Installation

### Requirements
```bash
pip install spotipy pynput
```

### Spotify API Setup

1. **Create Spotify App**:
   - Go to https://developer.spotify.com/dashboard
   - Click "Create an App"
   - Fill in app name and description
   - Accept terms and create

2. **Get Credentials**:
   - Click on your new app
   - Copy the **Client ID**
   - Click "Show Client Secret" and copy it
   - Click "Edit Settings"
   - Add `http://localhost:8888/callback` to Redirect URIs
   - Click "Save"

3. **Configure the Script**:
   Edit `SpotifyController.py` and add your credentials:
   ```python
   CLIENT_ID = "your_client_id_here"
   CLIENT_SECRET = "your_client_secret_here"
   REDIRECT_URI = "http://localhost:8888/callback"
   ```

## 🚀 Usage

### Launch
```bash
python SpotifyController.py
```

### Configuration Window
1. On first launch, a dark-themed configuration window appears
2. Use the slider to adjust circle size (20-200px)
3. Watch the live preview update in real-time
4. Press **Enter** or click **Confirm** to launch

### First Run
1. After configuration, browser opens for Spotify authorization
2. Log in to Spotify and click "Agree"
3. Browser will redirect to localhost (may show error - this is normal)
4. Copy the entire URL from browser
5. Paste into terminal and press Enter

### Controls
- **Toggle Play/Pause**: Press `²` key (anywhere on system)
- **Move Window**: Left-click and drag the circle
- **Close**: Right-click on the circle

## 🎨 Status Colors

| Color | Meaning |
|-------|---------|
| 🟢 Green | Music is playing |
| 🔴 Red | Music is paused |
| ⚫ Gray | No active playback / Not connected |

### Configuration Preview Colors
| Color | Meaning |
|-------|---------|
| 🟢 Green (#1db954) | Normal size (fits in preview) |
| 🟠 Orange (#ff9800) | Large size (preview limited) |

## 🔧 Technical Details

- **Framework**: Tkinter for GUI
- **API**: Spotipy (Spotify Web API wrapper)
- **Hotkey**: pynput for global keyboard listener
- **Window**: Borderless, transparent, always-on-top
- **Size Range**: 20-200px (customizable)
- **Update Rate**: 2-second polling for status
- **Transparency**: Black background is fully transparent

## ⚠️ Troubleshooting

### "Connection error" or gray circle
- Ensure Spotify app is open and playing
- Check internet connection
- Verify API credentials are correct
- Re-authorize by deleting `.cache` file and restarting

### Hotkey not working
- Ensure script has keyboard input permissions
- On macOS: System Preferences → Security & Privacy → Privacy → Accessibility
- Try restarting the application

### Browser doesn't redirect
- Manually copy the URL from browser address bar
- Paste entire URL into terminal
- URL should start with `http://localhost:8888/callback?code=...`

### "Invalid redirect URI"
- Ensure redirect URI in code matches Spotify app settings
- Must be exactly: `http://localhost:8888/callback`

### Circle has black box around it
- This should not occur with the transparent window feature
- If you see a black background, check your OS transparency support
- Windows: Ensure you're not using a basic theme

## 📝 Notes

- **Spotify Premium**: Not required, works with free accounts
- **Active Session**: Spotify must be playing on some device
- **Multiple Devices**: Controls the currently active device
- **Permissions**: First run requires browser authorization
- **Token**: Cached in `.cache` file for future runs
- **Configuration**: Size preference is set once per launch

## 🔐 Security

- Keep your `CLIENT_SECRET` private
- Don't commit credentials to version control
- `.cache` file contains access token - keep it secure

## 🆕 Changelog

### Version 2.0
- Added customizable circle size (20-200px)
- Implemented live preview in configuration window
- Created dark mode setup interface
- Made window fully transparent (no black box)
- Added Enter key shortcut for confirmation

### Version 1.0
- Initial release
- Basic play/pause control
- Fixed 60x60px window

---

**Version**: 2.0  
**Python**: 3.7+  
**Dependencies**: spotipy, pynput  
**Platform**: Windows, macOS, Linux  
**Made by**: Loïs Beeckmans & Claude AI