"""
GUI Style Manager - Switch between different AI visualizer styles
"""
import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os
from pathlib import Path

class GUIStyleManager:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AI Visualizer Style Manager")
        self.root.geometry("400x300")
        self.root.configure(bg='#2b2b2b')
        
        # Available styles
        self.styles = {
            "Enhanced Modern": {
                "file": "enhanced_visualizer.py",
                "description": "Modern design with animations, gradients, and smooth effects",
                "features": ["🎨 Modern dark theme", "🎭 Smooth animations", "📊 Audio visualizer", "🕒 Real-time clock"]
            },
            "Simple Classic": {
                "file": "desktop_visualizer_backup.py", 
                "description": "Simple, lightweight overlay with basic functionality",
                "features": ["⚡ Lightweight", "🔋 Low resource usage", "📝 Basic status display", "🎯 Essential features only"]
            }
        }
        
        self.setup_gui()
    
    def setup_gui(self):
        """Setup the GUI style manager interface"""
        
        # Title
        title = tk.Label(
            self.root,
            text="🎨 AI Visualizer Style Manager",
            font=('Segoe UI', 16, 'bold'),
            fg='#00ff88',
            bg='#2b2b2b'
        )
        title.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(
            self.root,
            text="Choose your preferred AI visualizer style:",
            font=('Segoe UI', 10),
            fg='#ffffff',
            bg='#2b2b2b'
        )
        instructions.pack(pady=(0, 10))
        
        # Style selection frame
        selection_frame = tk.Frame(self.root, bg='#2b2b2b')
        selection_frame.pack(fill='x', padx=20, pady=10)
        
        for style_name, style_info in self.styles.items():
            self.create_style_option(selection_frame, style_name, style_info)
        
        # Apply button
        apply_btn = tk.Button(
            self.root,
            text="🚀 Apply Selected Style",
            font=('Segoe UI', 12, 'bold'),
            bg='#00ff88',
            fg='#000000',
            command=self.apply_style,
            padx=20,
            pady=10
        )
        apply_btn.pack(pady=20)
        
        # Current status
        self.status_label = tk.Label(
            self.root,
            text="Current: Enhanced Modern (Active)",
            font=('Segoe UI', 9),
            fg='#cccccc',
            bg='#2b2b2b'
        )
        self.status_label.pack(pady=(0, 10))
        
        # Selected style
        self.selected_style = tk.StringVar(value="Enhanced Modern")
    
    def create_style_option(self, parent, style_name, style_info):
        """Create a style selection option"""
        
        # Style frame
        style_frame = tk.Frame(parent, bg='#3a3a3a', relief='raised', bd=1)
        style_frame.pack(fill='x', pady=5)
        
        # Radio button and title
        header_frame = tk.Frame(style_frame, bg='#3a3a3a')
        header_frame.pack(fill='x', padx=10, pady=(10, 5))
        
        radio = tk.Radiobutton(
            header_frame,
            text=style_name,
            variable=self.selected_style,
            value=style_name,
            font=('Segoe UI', 12, 'bold'),
            fg='#ffffff',
            bg='#3a3a3a',
            selectcolor='#1a1a1a',
            activebackground='#3a3a3a',
            activeforeground='#00ff88'
        )
        radio.pack(side='left')
        
        # Description
        desc_label = tk.Label(
            style_frame,
            text=style_info['description'],
            font=('Segoe UI', 9),
            fg='#cccccc',
            bg='#3a3a3a',
            wraplength=350,
            justify='left'
        )
        desc_label.pack(fill='x', padx=15, pady=(0, 5))
        
        # Features
        features_text = " • ".join(style_info['features'])
        features_label = tk.Label(
            style_frame,
            text=features_text,
            font=('Segoe UI', 8),
            fg='#88ccff',
            bg='#3a3a3a',
            wraplength=350,
            justify='left'
        )
        features_label.pack(fill='x', padx=15, pady=(0, 10))
    
    def apply_style(self):
        """Apply the selected style"""
        selected = self.selected_style.get()
        style_info = self.styles[selected]
        source_file = style_info['file']
        
        try:
            # Check if source file exists
            if not os.path.exists(source_file):
                messagebox.showerror("Error", f"Style file {source_file} not found!")
                return
            
            # Stop current AI system
            try:
                subprocess.run("taskkill /f /im python.exe", shell=True, capture_output=True)
            except:
                pass
            
            # Copy the selected style to desktop_visualizer.py
            import shutil
            shutil.copy2(source_file, "desktop_visualizer.py")
            
            # Update status
            self.status_label.config(text=f"Current: {selected} (Applied)")
            
            # Show success message
            messagebox.showinfo(
                "Style Applied", 
                f"✅ {selected} style has been applied!\n\n"
                "The new style will be active when you restart the AI system.\n\n"
                "Features:\n" + "\n".join(style_info['features'])
            )
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply style: {str(e)}")
    
    def run(self):
        """Run the GUI manager"""
        self.root.mainloop()

if __name__ == "__main__":
    # Change to the bee directory
    bee_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
    if bee_dir.exists():
        os.chdir(bee_dir)
    
    print("🎨 Starting GUI Style Manager...")
    manager = GUIStyleManager()
    manager.run()
