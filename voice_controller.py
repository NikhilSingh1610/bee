import os
import subprocess
import json
import time

# --- Part 1: Voice-to-Action Mapping ---
# This is the core logical component. It maps natural language commands to specific
# functions and their arguments. You would integrate this with your voice-to-text
# system (e.g., in a file like `enhanced_voice.py`) to process the user's words.

# A dictionary to hold our command mappings. This makes the system easily
# expandable. The keys are trigger phrases, and the values are tuples
# containing the function to call and any required arguments.
command_map = {
    "connect to wifi": ("connect_wifi", None),
    "disconnect wifi": ("disconnect_wifi", None),
    "turn on bluetooth": ("manage_bluetooth", "on"),
    "turn off bluetooth": ("manage_bluetooth", "off"),
    "create file": ("create_and_open_file", None),
    "code something": ("write_code_to_file_and_run", None)
}

# --- Part 2: System Control Functions ---
# These functions execute the low-level system commands. We use the `subprocess`
# module, which is the standard, secure way to run shell commands from Python.
# We also check the operating system to ensure cross-platform compatibility.

def connect_wifi(ssid, password=None):
    """
    Connects to a Wi-Fi network.
    
    Args:
        ssid (str): The name of the Wi-Fi network.
        password (str): The password for the network.
    """
    try:
        if os.name == 'posix': # Linux/macOS
            cmd = f'nmcli device wifi connect "{ssid}"'
            if password:
                cmd += f' password "{password}"'
            subprocess.run(cmd, shell=True, check=True)
            print(f"Successfully connected to Wi-Fi: {ssid}")
        elif os.name == 'nt': # Windows
            # This is a simplified example. Windows Wi-Fi management is more complex.
            # You would need to pre-configure the profile.
            print("Note: Wi-Fi connection from a script is complex on Windows.")
            print(f"Attempting to connect to Wi-Fi: {ssid}")
            subprocess.run(f'netsh wlan connect name="{ssid}"', shell=True, check=True)
            print(f"Successfully connected to Wi-Fi: {ssid}")
        else:
            print("Unsupported OS for Wi-Fi control.")
    except subprocess.CalledProcessError as e:
        print(f"Error connecting to Wi-Fi: {e}")

def disconnect_wifi():
    """Disconnects from the current Wi-Fi network."""
    try:
        if os.name == 'posix':
            subprocess.run('nmcli device disconnect wlan0', shell=True, check=True)
            print("Successfully disconnected from Wi-Fi.")
        elif os.name == 'nt':
            subprocess.run('netsh wlan disconnect', shell=True, check=True)
            print("Successfully disconnected from Wi-Fi.")
    except subprocess.CalledProcessError as e:
        print(f"Error disconnecting from Wi-Fi: {e}")

def manage_bluetooth(action):
    """
    Turns Bluetooth on or off.
    
    Args:
        action (str): "on" or "off".
    """
    try:
        if os.name == 'posix': # Linux/macOS
            subprocess.run(f'bluetoothctl power {action}', shell=True, check=True)
            print(f"Bluetooth has been turned {action}.")
        elif os.name == 'nt': # Windows (requires PowerShell)
            if action == 'on':
                command = "PowerShell -Command \"Add-Type -AssemblyName System.IO.Ports; $bt = New-Object System.IO.Ports.SerialPort; $bt.PortName = 'COM3'; $bt.Open(); $bt.Close();\""
            else:
                command = "PowerShell -Command \"Get-PnpDevice -Class Bluetooth | Disable-PnpDevice -Force\""
            subprocess.run(command, shell=True, check=True)
            print(f"Bluetooth has been turned {action}.")
        else:
            print("Unsupported OS for Bluetooth control.")
    except subprocess.CalledProcessError as e:
        print(f"Error managing Bluetooth: {e}")

# --- Part 3: VS Code and Code Generation Control ---

def create_and_open_file(filename="new_script.py"):
    """
    Creates a new Python file and opens it in VS Code.
    
    Args:
        filename (str): The name of the new file to create.
    """
    file_path = os.path.join(os.getcwd(), filename)
    with open(file_path, 'w') as f:
        f.write("# This is a new file created by your voice assistant.\n")
    
    # Use the `code` command-line tool. You must have this in your system's PATH.
    try:
        subprocess.run(['code', '--new-window', file_path], check=True)
        print(f"Created and opened '{filename}' in VS Code.")
    except FileNotFoundError:
        print("Error: VS Code 'code' command not found. Please ensure it's in your system PATH.")

def write_code_to_file_and_run(prompt, filename="new_script.py"):
    """
    Generates code from a prompt using the Gemini API and writes it to a file.
    
    This is the core of the "make it code itself" command.
    It simulates an API call to get the code and then writes it.
    
    Args:
        prompt (str): The natural language description of what to code.
        filename (str): The name of the file to write to.
    """
    print(f"Generating code for: '{prompt}'...")
    
    # --- Mocking the Gemini API call ---
    # This is a mock API call to demonstrate the logic. In your actual
    # implementation, you would make a real fetch request here.
    
    # Here is the structure of the API call for a real implementation.
    # Note: `const apiKey = ""` is required for the Canvas environment.
    
    # let chatHistory = [];
    # chatHistory.push({ role: "user", parts: [{ text: prompt }] });
    # const payload = { contents: chatHistory };
    # const apiKey = "" 
    # const apiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-05-20:generateContent?key=${apiKey}`;
    # const response = await fetch(apiUrl, {
    #     method: 'POST',
    #     headers: { 'Content-Type': 'application/json' },
    #     body: JSON.stringify(payload)
    # });
    # const result = response.json();
    # generated_code = result.candidates[0].content.parts[0].text;
    
    # For this demonstration, we'll use a pre-determined code snippet.
    if "Python script to greet the user" in prompt:
        generated_code = """
import datetime

def greet_user():
    current_time = datetime.datetime.now()
    if 5 <= current_time.hour < 12:
        greeting = "Good morning!"
    elif 12 <= current_time.hour < 18:
        greeting = "Good afternoon!"
    else:
        greeting = "Good evening!"
    
    print(greeting)

if __name__ == "__main__":
    greet_user()
"""
    else:
        generated_code = f"# No specific code generation logic for prompt: '{prompt}'"
        print("Simulated code generation: No matching template found. Writing a placeholder.")

    file_path = os.path.join(os.getcwd(), filename)
    with open(file_path, 'w') as f:
        f.write(generated_code)
    
    print(f"Code has been generated and written to '{filename}'.")
    
    # You can now have the script execute the code or simply let the user
    # review it in VS Code. To execute it:
    # try:
    #     subprocess.run(['python', file_path], check=True)
    # except subprocess.CalledProcessError as e:
    #     print(f"Error running the generated code: {e}")

# --- Part 4: Main Execution Logic (for demonstration) ---
# This part simulates receiving a voice command and processing it. In your
# actual application, this would be triggered by your voice recognition system.

def execute_command_from_voice_input(voice_input):
    """
    Parses a voice command and calls the corresponding function.
    
    Args:
        voice_input (str): The transcribed text from the user.
    """
    voice_input = voice_input.lower().strip()
    
    # Check for direct command matches
    if voice_input in command_map:
        func_name, arg = command_map[voice_input]
        if arg is not None:
            globals()[func_name](arg)
        else:
            globals()[func_name]()
    # Check for commands that require an argument (e.g., file name, code prompt)
    elif voice_input.startswith("create file named"):
        filename = voice_input.replace("create file named", "").strip()
        create_and_open_file(filename + ".py")
    elif voice_input.startswith("code a python script to"):
        prompt = voice_input.replace("code a python script to", "").strip()
        write_code_to_file_and_run(prompt)
    else:
        print(f"Command not recognized: '{voice_input}'")

if __name__ == "__main__":
    print("Voice Assistant Logic Initialized. Awaiting commands...")
    
    # Simulate a few user voice inputs.
    execute_command_from_voice_input("create file named hello_world")
    time.sleep(2) # Wait for VS Code to open
    
    execute_command_from_voice_input("code a python script to greet the user based on the time of day")
    time.sleep(2)
    
    execute_command_from_voice_input("turn on bluetooth")
    time.sleep(1)
    
    execute_command_from_voice_input("turn off bluetooth")
    time.sleep(1)
    
    execute_command_from_voice_input("connect to wifi") # This will likely fail without a real SSID
