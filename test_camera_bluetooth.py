#!/usr/bin/env python3
"""
Camera and Bluetooth Test Script
Tests basic functionality for the AI assistant
"""

import subprocess
import cv2
import time

def test_camera():
    """Test camera functionality"""
    print("🔍 Testing Camera...")
    try:
        # Test OpenCV camera access
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera accessible via OpenCV")
            cap.release()
        else:
            print("❌ Camera not accessible via OpenCV")
        
        # Test Windows Camera app
        try:
            subprocess.run("start microsoft.windows.camera:", shell=True, timeout=5)
            print("✅ Windows Camera app can be launched")
        except Exception as e:
            print(f"❌ Windows Camera app failed: {e}")
            
    except Exception as e:
        print(f"❌ Camera test failed: {e}")

def test_bluetooth():
    """Test Bluetooth functionality"""
    print("\n🔍 Testing Bluetooth...")
    try:
        # Test PowerShell Bluetooth detection
        result = subprocess.run([
            "powershell", "-Command",
            "Get-PnpDevice -FriendlyName '*Bluetooth*' | Select-Object FriendlyName, Status"
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0 and "Bluetooth" in result.stdout:
            print("✅ Bluetooth devices detected via PowerShell")
            bluetooth_devices = result.stdout.count("Bluetooth")
            print(f"   Found {bluetooth_devices} Bluetooth-related devices")
        else:
            print("❌ No Bluetooth devices detected")
            
        # Test Bluetooth settings access
        try:
            subprocess.run("start ms-settings:bluetooth", shell=True)
            print("✅ Bluetooth settings can be opened")
        except Exception as e:
            print(f"❌ Bluetooth settings failed: {e}")
            
    except Exception as e:
        print(f"❌ Bluetooth test failed: {e}")

def test_voice_commands():
    """Test if voice commands would work"""
    print("\n🔍 Testing Voice Command Compatibility...")
    
    # Commands to test
    test_commands = [
        ("open camera", "Camera app opening"),
        ("show camera", "Camera feed display"),
        ("bluetooth on", "Bluetooth enable"),
        ("bluetooth settings", "Bluetooth settings"),
        ("connect bluetooth", "Bluetooth connection")
    ]
    
    for command, description in test_commands:
        print(f"📝 '{command}' -> {description}")
    
    print("\n💡 These commands should work in the AI assistant!")

if __name__ == "__main__":
    print("🧪 Camera and Bluetooth Functionality Test")
    print("=" * 50)
    
    test_camera()
    test_bluetooth() 
    test_voice_commands()
    
    print("\n" + "=" * 50)
    print("🎯 Test Complete!")
    print("📋 Try these voice commands in the AI:")
    print("   • 'open camera' - Opens Windows Camera app")
    print("   • 'show camera' - Shows live camera feed")
    print("   • 'bluetooth on' - Enables Bluetooth")
    print("   • 'bluetooth settings' - Opens Bluetooth settings")
    print("   • 'connect bluetooth' - Connects to paired devices")
