"""
Enhanced Modern AI Desktop Visualizer
Beautiful, animated overlay with modern design
"""
import tkinter as tk
from tkinter import ttk, font
import threading
import time
import math
from datetime import datetime

class ModernAIVisualizer:
    def __init__(self):
        self.root = None
        self.canvas = None
        self.running = False
        
        # Status variables
        self.ai_active = False
        self.listening = False
        self.speaking = False
        self.face_detected = False
        self.current_song = "No music playing"
        self.current_action = "Ready"
        
        # Animation variables
        self.pulse_angle = 0
        self.wave_offset = 0
        self.mic_level = 0
        self.gradient_offset = 0
        
        # Colors
        self.colors = {
            'bg': '#0f0f0f',
            'card_bg': '#1a1a1a',
            'accent': '#00ff88',
            'accent_glow': '#00cc66',
            'text_primary': '#ffffff',
            'text_secondary': '#cccccc',
            'text_muted': '#888888',
            'listening': '#ff6b35',
            'speaking': '#4ecdc4',
            'music': '#ffd23f'
        }
    
    def start_overlay(self):
        """Start the enhanced desktop overlay"""
        if self.running:
            return True
            
        def run_gui():
            try:
                self.root = tk.Tk()
                self.root.title("AI Assistant")
                
                # Enhanced window configuration
                window_width = 350
                window_height = 200
                screen_width = self.root.winfo_screenwidth()
                screen_height = self.root.winfo_screenheight()
                
                # Position in top-right corner with better margins
                x = screen_width - window_width - 30
                y = 30
                
                self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
                
                # Enhanced window properties
                self.root.attributes('-topmost', True)
                self.root.attributes('-alpha', 0.95)
                self.root.overrideredirect(True)  # Remove window decorations
                self.root.configure(bg=self.colors['bg'])
                
                # Create main frame with rounded corners effect
                self.main_frame = tk.Frame(
                    self.root,
                    bg=self.colors['card_bg'],
                    relief='flat',
                    bd=0
                )
                self.main_frame.pack(fill='both', expand=True, padx=8, pady=8)
                
                # Setup enhanced widgets
                self.setup_enhanced_widgets()
                
                # Start animations
                self.running = True
                self.start_animations()
                
                # Add close button functionality and multiple ways to close
                self.root.bind('<Double-Button-1>', self.toggle_minimize)
                self.root.bind('<Button-3>', self.show_context_menu)  # Right-click menu
                self.root.bind('<Escape>', self.close_gui)  # Escape key to close
                self.root.bind('<Control-q>', self.close_gui)  # Ctrl+Q to close
                
                # Add a visible close button
                self.add_close_button()
                
                # Run the GUI
                self.root.mainloop()
                
            except Exception as e:
                print(f"Enhanced visualizer error: {e}")
                self.running = False
        
        # Start GUI in separate thread
        gui_thread = threading.Thread(target=run_gui, daemon=True)
        gui_thread.start()
        
        # Wait for GUI to start
        time.sleep(1.5)
        return self.running
    
    def setup_enhanced_widgets(self):
        """Setup enhanced widgets with modern design"""
        
        # Header section with AI status
        header_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        header_frame.pack(fill='x', pady=(10, 5))
        
        # AI Icon and title
        title_frame = tk.Frame(header_frame, bg=self.colors['card_bg'])
        title_frame.pack(side='left')
        
        # Animated AI icon (will be updated via canvas)
        self.status_canvas = tk.Canvas(
            title_frame,
            width=40,
            height=40,
            bg=self.colors['card_bg'],
            highlightthickness=0
        )
        self.status_canvas.pack(side='left', padx=(0, 10))
        
        # Title and status text
        text_frame = tk.Frame(header_frame, bg=self.colors['card_bg'])
        text_frame.pack(side='left', fill='x', expand=True)
        
        self.title_label = tk.Label(
            text_frame,
            text="🤖 AI Assistant",
            font=('Segoe UI', 14, 'bold'),
            fg=self.colors['accent'],
            bg=self.colors['card_bg'],
            anchor='w'
        )
        self.title_label.pack(fill='x')
        
        self.status_label = tk.Label(
            text_frame,
            text="💤 Standby Mode",
            font=('Segoe UI', 10),
            fg=self.colors['text_secondary'],
            bg=self.colors['card_bg'],
            anchor='w'
        )
        self.status_label.pack(fill='x')
        
        # Separator line
        separator = tk.Frame(self.main_frame, height=1, bg=self.colors['accent_glow'])
        separator.pack(fill='x', pady=10)
        
        # Activity section
        activity_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        activity_frame.pack(fill='x', pady=5)
        
        # Current action with icon
        self.action_frame = tk.Frame(activity_frame, bg=self.colors['card_bg'])
        self.action_frame.pack(fill='x')
        
        self.action_label = tk.Label(
            self.action_frame,
            text="🎯 Ready for commands",
            font=('Segoe UI', 10),
            fg=self.colors['text_primary'],
            bg=self.colors['card_bg'],
            anchor='w'
        )
        self.action_label.pack(fill='x')
        
        # Music section
        music_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        music_frame.pack(fill='x', pady=5)
        
        self.music_label = tk.Label(
            music_frame,
            text="♪ No music playing",
            font=('Segoe UI', 9),
            fg=self.colors['music'],
            bg=self.colors['card_bg'],
            anchor='w'
        )
        self.music_label.pack(fill='x')
        
        # Audio visualizer canvas
        self.audio_canvas = tk.Canvas(
            self.main_frame,
            width=320,
            height=30,
            bg=self.colors['card_bg'],
            highlightthickness=0
        )
        self.audio_canvas.pack(pady=(5, 10))
        
        # Footer with time
        footer_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        footer_frame.pack(fill='x', side='bottom')
        
        self.time_label = tk.Label(
            footer_frame,
            text=datetime.now().strftime('%H:%M:%S'),
            font=('Segoe UI', 8),
            fg=self.colors['text_muted'],
            bg=self.colors['card_bg']
        )
        self.time_label.pack(side='right')
    
    def add_close_button(self):
        """Add a visible close button to the GUI"""
        close_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        close_frame.pack(fill='x', pady=(0, 5))
        
        self.close_btn = tk.Button(
            close_frame,
            text="✕",
            font=('Segoe UI', 12, 'bold'),
            fg='#ff4444',
            bg=self.colors['card_bg'],
            bd=0,
            relief='flat',
            width=3,
            command=self.close_gui,
            cursor='hand2'
        )
        self.close_btn.pack(side='right')
        
        # Add hover effects
        def on_enter(e):
            self.close_btn.config(bg='#ff4444', fg='white')
        
        def on_leave(e):
            self.close_btn.config(bg=self.colors['card_bg'], fg='#ff4444')
        
        self.close_btn.bind('<Enter>', on_enter)
        self.close_btn.bind('<Leave>', on_leave)
    
    def start_animations(self):
        """Start animation loops"""
        self.animate_status_icon()
        self.animate_audio_visualizer()
        self.update_time()
    
    def animate_status_icon(self):
        """Animate the AI status icon"""
        if not self.running or not self.status_canvas:
            return
        
        try:
            self.status_canvas.delete('all')
            
            # Create animated circle based on status
            center_x, center_y = 20, 20
            
            if self.listening:
                # Pulsing orange circle for listening
                radius = 12 + 3 * math.sin(self.pulse_angle)
                color = self.colors['listening']
                glow_color = '#ff8c5a'
            elif self.speaking:
                # Oscillating blue circle for speaking
                radius = 10 + 5 * math.sin(self.pulse_angle * 2)
                color = self.colors['speaking']
                glow_color = '#7fffff'
            elif self.ai_active:
                # Steady green circle for active
                radius = 12
                color = self.colors['accent']
                glow_color = self.colors['accent_glow']
            else:
                # Dim gray circle for standby
                radius = 8
                color = '#444444'
                glow_color = '#666666'
            
            # Draw glow effect
            for i in range(3):
                glow_radius = radius + (3 - i) * 2
                alpha_val = 0.3 - i * 0.1
                glow_outline = glow_color
                self.status_canvas.create_oval(
                    center_x - glow_radius, center_y - glow_radius,
                    center_x + glow_radius, center_y + glow_radius,
                    outline=glow_outline, width=1, fill=''
                )
            
            # Draw main circle
            self.status_canvas.create_oval(
                center_x - radius, center_y - radius,
                center_x + radius, center_y + radius,
                fill=color, outline=color, width=2
            )
            
            # Add inner dot
            inner_radius = radius * 0.4
            self.status_canvas.create_oval(
                center_x - inner_radius, center_y - inner_radius,
                center_x + inner_radius, center_y + inner_radius,
                fill='white', outline='white'
            )
            
            self.pulse_angle += 0.2
            
        except Exception as e:
            pass
        
        # Schedule next animation frame
        if self.running:
            self.root.after(50, self.animate_status_icon)
    
    def animate_audio_visualizer(self):
        """Animate the audio visualizer"""
        if not self.running or not self.audio_canvas:
            return
        
        try:
            self.audio_canvas.delete('all')
            
            if self.listening or self.speaking:
                # Draw animated waveform
                width = 320
                height = 30
                bars = 20
                bar_width = width // bars
                
                for i in range(bars):
                    # Calculate bar height with wave effect
                    wave_val = math.sin(self.wave_offset + i * 0.5)
                    if self.speaking:
                        bar_height = (height * 0.6) * abs(wave_val)
                    else:
                        bar_height = (height * 0.3) * abs(wave_val) + 2
                    
                    x1 = i * bar_width + 2
                    y1 = height - bar_height
                    x2 = (i + 1) * bar_width - 2
                    y2 = height
                    
                    color = self.colors['speaking'] if self.speaking else self.colors['listening']
                    self.audio_canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill=color, outline=color
                    )
                
                self.wave_offset += 0.3
            else:
                # Draw subtle baseline when not active
                self.audio_canvas.create_line(
                    10, 25, 310, 25,
                    fill=self.colors['text_muted'], width=1
                )
        
        except Exception as e:
            pass
        
        # Schedule next animation frame
        if self.running:
            self.root.after(80, self.animate_audio_visualizer)
    
    def update_time(self):
        """Update the time display"""
        if not self.running or not self.time_label:
            return
        
        try:
            current_time = datetime.now().strftime('%H:%M:%S')
            self.time_label.config(text=current_time)
        except Exception as e:
            pass
        
        # Schedule next update
        if self.running:
            self.root.after(1000, self.update_time)
    
    def toggle_minimize(self, event=None):
        """Toggle minimize/restore on double-click"""
        if self.root:
            if self.root.state() == 'normal':
                self.root.iconify()
            else:
                self.root.deiconify()
    
    def close_gui(self, event=None):
        """Close the GUI completely"""
        print("🔴 Closing AI Visualizer...")
        self.stop_overlay()
    
    def show_context_menu(self, event):
        """Show right-click context menu"""
        try:
            context_menu = tk.Menu(self.root, tearoff=0)
            context_menu.add_command(label="📌 Keep on Top", command=self.toggle_topmost)
            context_menu.add_command(label="📍 Minimize", command=self.toggle_minimize)
            context_menu.add_separator()
            context_menu.add_command(label="❌ Close", command=self.close_gui)
            
            context_menu.tk_popup(event.x_root, event.y_root)
        except Exception as e:
            pass
        finally:
            try:
                context_menu.grab_release()
            except:
                pass
    
    def toggle_topmost(self):
        """Toggle always on top"""
        if self.root:
            current = self.root.attributes('-topmost')
            self.root.attributes('-topmost', not current)
    
    # Status update methods (same interface as original)
    def set_ai_active(self, active):
        """Set AI active status"""
        self.ai_active = active
        if self.status_label:
            status_text = "✅ Active" if active else "💤 Standby Mode"
            self.status_label.config(text=status_text)
    
    def set_listening(self, listening):
        """Set listening status"""
        self.listening = listening
        if self.action_label:
            if listening:
                self.action_label.config(
                    text="🎤 Listening...",
                    fg=self.colors['listening']
                )
            else:
                self.action_label.config(
                    text="🎯 Ready for commands",
                    fg=self.colors['text_primary']
                )
    
    def set_speaking(self, speaking):
        """Set speaking status"""
        self.speaking = speaking
        if self.action_label:
            if speaking:
                self.action_label.config(
                    text="🗣️ Speaking...",
                    fg=self.colors['speaking']
                )
            else:
                self.action_label.config(
                    text="🎯 Ready for commands",
                    fg=self.colors['text_primary']
                )
    
    def set_current_song(self, song):
        """Set current song display"""
        self.current_song = song
        if self.music_label:
            if song and song != "No music playing":
                display_text = f"♪ {song}"
                if len(display_text) > 40:
                    display_text = display_text[:37] + "..."
                self.music_label.config(text=display_text)
            else:
                self.music_label.config(text="♪ No music playing")
    
    def set_action(self, action):
        """Set current action display"""
        self.current_action = action
        if self.action_label and not self.listening and not self.speaking:
            self.action_label.config(text=f"🎯 {action}")
    
    def stop_overlay(self):
        """Stop the overlay"""
        self.running = False
        if self.root:
            try:
                self.root.quit()
                self.root.destroy()
            except:
                pass

# Create global instance
desktop_status = ModernAIVisualizer()

# Functions for external use (same interface as original)
def start_desktop_overlay():
    """Start the desktop status overlay"""
    return desktop_status.start_overlay()

def set_ai_active(active):
    """Set AI active status"""
    desktop_status.set_ai_active(active)

def set_listening(listening):
    """Set listening status"""
    desktop_status.set_listening(listening)

def set_speaking(speaking):
    """Set speaking status"""
    desktop_status.set_speaking(speaking)

def set_current_song(song):
    """Set current song"""
    desktop_status.set_current_song(song)

def set_action(action):
    """Set current action"""
    desktop_status.set_action(action)

def stop_desktop_overlay():
    """Stop the desktop overlay"""
    desktop_status.stop_overlay()

# Compatibility aliases for main.py
def start_gui_status():
    """Alias for start_desktop_overlay (compatibility)"""
    return start_desktop_overlay()

def stop_gui_status():
    """Alias for stop_desktop_overlay (compatibility)"""
    stop_desktop_overlay()

def set_face_detected(detected):
    """Set face detection status (compatibility)"""
    # This can be implemented if needed
    pass

if __name__ == "__main__":
    # Test the visualizer
    print("Starting Enhanced AI Visualizer...")
    if start_desktop_overlay():
        print("Enhanced visualizer started successfully!")
        
        # Demo sequence
        time.sleep(2)
        set_ai_active(True)
        time.sleep(1)
        set_listening(True)
        time.sleep(2)
        set_listening(False)
        set_speaking(True)
        set_current_song("Test Song - Artist Name")
        time.sleep(2)
        set_speaking(False)
        set_action("Playing music")
        
        # Keep running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("Stopping visualizer...")
            stop_desktop_overlay()
    else:
        print("Failed to start enhanced visualizer")
