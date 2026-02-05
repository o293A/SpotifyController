import tkinter as tk
from pynput import keyboard
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import threading
import time

class ConfigWindow:
    def __init__(self, on_confirm):
        self.on_confirm = on_confirm
        self.size_value = None
        self.window = tk.Tk()
        self.window.title("Spotify Controller Configuration")
        self.window.geometry("400x450")
        self.window.configure(bg='#1e1e1e')
        self.window.resizable(False, False)
        
        # Title
        title = tk.Label(
            self.window, 
            text="Circle Size",
            font=('Arial', 14, 'bold'),
            bg='#1e1e1e',
            fg='white'
        )
        title.pack(pady=20)
        
        # Canvas for circle preview
        self.preview_canvas = tk.Canvas(
            self.window,
            width=200,
            height=200,
            bg='#1e1e1e',
            highlightthickness=0
        )
        self.preview_canvas.pack(pady=10)
        
        # Preview circle (initially 60px)
        self.preview_circle = self.preview_canvas.create_oval(
            70, 70, 130, 130,
            fill='#1db954',
            outline=''
        )
        
        # Frame for slider
        slider_frame = tk.Frame(self.window, bg='#1e1e1e')
        slider_frame.pack(pady=10)
        
        # Size label
        self.value_label = tk.Label(
            slider_frame,
            text="60 px",
            font=('Arial', 12),
            bg='#1e1e1e',
            fg='#1db954'
        )
        self.value_label.pack()
        
        # Slider with extended range
        self.slider = tk.Scale(
            slider_frame,
            from_=20,
            to=200,
            orient=tk.HORIZONTAL,
            length=300,
            bg='#2e2e2e',
            fg='white',
            highlightthickness=0,
            troughcolor='#3e3e3e',
            activebackground='#1db954',
            command=self.update_preview
        )
        self.slider.set(60)
        self.slider.pack(pady=10)
        
        # Confirm button
        confirm_btn = tk.Button(
            self.window,
            text="Confirm (Enter)",
            font=('Arial', 11, 'bold'),
            bg='#1db954',
            fg='white',
            activebackground='#1ed760',
            activeforeground='white',
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.confirm
        )
        confirm_btn.pack(pady=20)
        
        # Bind Enter key
        self.window.bind('<Return>', lambda e: self.confirm())
        
    def update_preview(self, value):
        """Updates the label and circle preview"""
        size = int(value)
        self.value_label.config(text=f"{size} px")
        
        # Calculate position to center the circle
        center = 100  # Canvas center (200/2)
        radius = size / 2
        
        # Limit maximum displayed size to fit in canvas
        display_radius = min(radius, 95)
        
        x1 = center - display_radius
        y1 = center - display_radius
        x2 = center + display_radius
        y2 = center + display_radius
        
        # Update circle
        self.preview_canvas.coords(self.preview_circle, x1, y1, x2, y2)
        
        # Change color if too large for preview
        if radius > 95:
            self.preview_canvas.itemconfig(self.preview_circle, fill='#ff9800')
        else:
            self.preview_canvas.itemconfig(self.preview_circle, fill='#1db954')
    
    def confirm(self):
        self.size_value = self.slider.get()
        self.window.quit()  # Use quit() instead of destroy()
        self.window.destroy()
    
    def run(self):
        self.window.mainloop()
        return self.size_value

class SpotifyController:
    def __init__(self, size=60):
        self.size = size
        self.window = tk.Tk()
        self.window.title("Spotify")
        self.window.geometry(f"{size}x{size}")
        self.window.resizable(False, False)
        
        # Remove title bar
        self.window.overrideredirect(True)
        
        # Always on top
        self.window.attributes('-topmost', True)
        
        # Make window transparent (black background becomes invisible)
        self.window.attributes('-transparentcolor', 'black')
        
        # Spotify configuration
        self.sp = None
        
        # Canvas to draw the circle with transparent background
        self.canvas = tk.Canvas(
            self.window, 
            width=size, 
            height=size, 
            bg='black',  # Will be transparent
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Draw the circle (initially gray) - adjust size according to parameter
        margin = 5
        self.circle = self.canvas.create_oval(
            margin, margin, 
            size-margin, size-margin, 
            fill='gray', 
            outline=''
        )
        
        # Setup Spotify
        self.setup_spotify()
        
        # Start keyboard listener
        self.listener = keyboard.Listener(on_press=self.on_key_press)
        self.listener.start()
        
        # Allow window dragging
        self.canvas.bind('<Button-1>', self.start_move)
        self.canvas.bind('<B1-Motion>', self.on_move)
        
        # Right-click to close
        self.canvas.bind('<Button-3>', lambda e: self.close_app())
        
        # Start status update
        self.update_status()
        
    def start_move(self, event):
        self.x = event.x
        self.y = event.y
    
    def on_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.window.winfo_x() + deltax
        y = self.window.winfo_y() + deltay
        self.window.geometry(f"+{x}+{y}")
        
    def setup_spotify(self):
        """Configure Spotify API connection"""
        try:
            CLIENT_ID = ""
            CLIENT_SECRET = ""
            REDIRECT_URI = ""
            
            scope = "user-modify-playback-state user-read-playback-state"
            
            self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
                client_id=CLIENT_ID,
                client_secret=CLIENT_SECRET,
                redirect_uri=REDIRECT_URI,
                scope=scope,
                open_browser=True
            ))
            
            # Test connection
            self.sp.current_playback()
            
        except Exception as e:
            print(f"Connection error: {e}")
            self.sp = None
    
    def update_status(self):
        """Updates circle color according to playback state"""
        if self.sp is not None:
            try:
                playback = self.sp.current_playback()
                
                if playback is None:
                    # No playback
                    self.canvas.itemconfig(self.circle, fill='gray')
                elif playback['is_playing']:
                    # Playing - green
                    self.canvas.itemconfig(self.circle, fill='#00ff00')
                else:
                    # Paused - red
                    self.canvas.itemconfig(self.circle, fill='#ff0000')
            except Exception as e:
                # Error - gray
                self.canvas.itemconfig(self.circle, fill='gray')
        
        # Update every 2 seconds
        self.window.after(2000, self.update_status)
    
    def on_key_press(self, key):
        try:
            if hasattr(key, 'char') and key.char == '²':
                self.toggle_playback()
        except AttributeError:
            pass
    
    def toggle_playback(self):
        """Pauses or resumes playback on Spotify"""
        if self.sp is None:
            return
        
        try:
            playback = self.sp.current_playback()
            
            if playback is not None:
                if playback['is_playing']:
                    self.sp.pause_playback()
                    self.canvas.itemconfig(self.circle, fill='#ff0000')
                else:
                    self.sp.start_playback()
                    self.canvas.itemconfig(self.circle, fill='#00ff00')
        except Exception as e:
            print(f"Toggle error: {e}")
    
    def close_app(self):
        """Cleanly closes the application"""
        self.listener.stop()
        self.window.destroy()
    
    def run(self):
        """Launches the application"""
        self.window.mainloop()

if __name__ == "__main__":
    print("=== Spotify Controller ===")
    print("Configuring circle size...")
    
    config = ConfigWindow(None)
    size = config.run()
    
    if size is not None:
        print(f"Launching with size: {size}px")
        app = SpotifyController(size)
        app.run()
    else:
        print("Configuration cancelled")