#!/usr/bin/env python3
"""
Simple test script for face registration to debug the space bar issue
"""

import cv2
import numpy as np
import mediapipe as mp
import time

def test_face_registration():
    print("Testing face registration - Press SPACE to capture, ESC to exit")
    print("Make sure to CLICK on the camera window first to give it focus!")
    
    # Initialize MediaPipe
    mp_face_detection = mp.solutions.face_detection
    mp_drawing = mp.solutions.drawing_utils
    
    face_detection = mp_face_detection.FaceDetection(
        model_selection=1, min_detection_confidence=0.7
    )
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera")
        return False
    
    # Set camera properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    captures = 0
    
    while captures < 5:
        ret, frame = cap.read()
        if not ret:
            print("Failed to read frame from camera")
            continue
        
        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Detect faces
        results = face_detection.process(rgb_frame)
        
        # Draw face detection and provide feedback
        face_detected = False
        if results.detections:
            for detection in results.detections:
                # Draw detection box
                mp_drawing.draw_detection(frame, detection)
                face_detected = True
        
        # Add text instructions on frame
        cv2.putText(frame, f"Captures: {captures}/5", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        if face_detected:
            cv2.putText(frame, "Face detected - Press SPACE to capture", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "No face detected - Position yourself in frame", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        cv2.putText(frame, "CLICK THIS WINDOW FIRST, then press SPACE", (10, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        cv2.putText(frame, "Press ESC to cancel", (10, frame.shape[0] - 10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Show the frame
        cv2.imshow('Face Registration Test', frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' ') and face_detected:  # Space to capture
            captures += 1
            print(f"Captured {captures}/5")
            
            # Visual feedback for successful capture
            cv2.putText(frame, "CAPTURED!", (frame.shape[1]//2 - 80, frame.shape[0]//2), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
            cv2.imshow('Face Registration Test', frame)
            cv2.waitKey(500)  # Show capture feedback for 500ms
            
        elif key == 32:  # Space bar key code
            print(f"Space bar detected! (Key code: {key})")
            if not face_detected:
                print("But no face detected - position yourself in the frame")
                
        elif key == 27:  # ESC to cancel
            print("Registration cancelled by user")
            break
        elif key != 255:  # Any other key pressed
            print(f"Key pressed: {key} (expected space=32 or ESC=27)")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    if captures == 5:
        print("✓ Test completed successfully!")
        return True
    else:
        print(f"✗ Test incomplete - only captured {captures}/5 photos")
        return False

if __name__ == "__main__":
    print("="*50)
    print("FACE REGISTRATION TEST")
    print("="*50)
    print()
    print("Instructions:")
    print("1. When the camera window opens, CLICK on it to give it focus")
    print("2. Position your face in the frame")
    print("3. Press the SPACE BAR to capture (you'll see 'CAPTURED!' appear)")
    print("4. Repeat until you have 5 captures")
    print("5. Press ESC to exit")
    print()
    print("If space bar still doesn't work:")
    print("- Make sure the camera window is the active window (click on it)")
    print("- Try pressing space bar multiple times")
    print("- Check if your keyboard is working properly")
    print()
    
    test_face_registration()
