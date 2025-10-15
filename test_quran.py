#!/usr/bin/env python3
"""
Test script for Quran Reader App
"""

import tkinter as tk
from quran import QuranApp

def test_app():
    """Test the Quran app"""
    try:
        root = tk.Tk()
        app = QuranApp(root)
        print("✅ App initialized successfully!")
        
        # Test basic functionality
        print(f"✅ Current page: {app.current_page}")
        print(f"✅ User profile: {app.user_profile['username']}")
        print(f"✅ Viewing time required: {app.viewing_time_required} seconds")
        print(f"✅ Online sync enabled: {app.online_sync_enabled}")
        
        # Close the app
        root.destroy()
        print("✅ App closed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_app()
