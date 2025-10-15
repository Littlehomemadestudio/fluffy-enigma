# Quran Reader Pro - Advanced Islamic Study Platform

A modern, feature-rich Quran reading application with advanced functionality for Islamic study and daily reading habits.

## 🌟 Features

### 📖 Reading Experience
- **Page-based Navigation**: Navigate through Quran pages with your downloaded page images
- **Dual View Mode**: Toggle between page view (images) and text view (Arabic + translation)
- **High-Quality Display**: Automatic image resizing and optimization for optimal viewing
- **Smart Navigation**: Previous/Next page navigation with keyboard shortcuts

### 🎯 Progress Tracking
- **Reading Timer**: Track your daily reading time with start/pause functionality
- **Streak Counter**: Maintain daily reading streaks with visual indicators
- **Points System**: Earn points for reading progress and achievements
- **Daily Goals**: Set and track daily reading goals (10-120 minutes)
- **Progress Bar**: Visual progress tracking through the Quran

### 📝 Study Tools
- **Bookmarks**: Save favorite pages for quick access
- **Notes System**: Add personal notes to any page
- **Search Functionality**: Search through Quran content (text mode)
- **Surah Navigation**: Quick jump to any Surah

### 🏆 Gamification
- **Achievements**: Unlock achievements for milestones
- **Leaderboards**: Track your reading statistics
- **Rewards**: Earn points for consistent reading

### ⚙️ Customization
- **Dark/Light Theme**: Choose your preferred theme
- **Font Size Control**: Adjustable text size (12-24px)
- **Display Options**: Toggle Arabic text and translation visibility
- **Settings Panel**: Comprehensive customization options

## 📁 Setup Instructions

### Prerequisites
- Python 3.7 or higher
- Quran page images in the specified directory

### Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Prepare Quran Pages**:
   - Place your Quran page images in: `C:\Users\Littl\Downloads\quranpages\114`
   - Name format: `page001.jpg`, `page002.jpg`, etc. (3-digit zero-padded)

3. **Run the Application**:
   ```bash
   python quran.py
   ```

## 🗂️ File Structure

```
quran.py              # Main application file
requirements.txt      # Python dependencies
user_data.json        # User progress and settings (auto-generated)
quran_app.db         # Database for extended features (auto-generated)
README.md            # This file
```

## 🎮 How to Use

### Basic Navigation
- **Next Page**: Click "Next" button or use keyboard shortcuts
- **Previous Page**: Click "Previous" button
- **Page View Toggle**: Switch between image and text views
- **Quick Jump**: Use the Surah dropdown in the sidebar

### Reading Timer
1. Click "Start" to begin timing your reading session
2. Click "Pause" to pause the timer
3. Timer automatically awards points every 5 minutes
4. Daily goal progress is tracked in the status bar

### Bookmarks & Notes
1. **Bookmark**: Click the bookmark button on any page
2. **Add Notes**: Click "Add Note" and type your thoughts
3. **Access Bookmarks**: Use the bookmarks panel or "Bookmarks" button
4. **View Notes**: Notes are automatically loaded for each page

### Settings
1. Click the ⚙️ settings icon in the header
2. Adjust theme, font size, display options, and daily goals
3. Settings are automatically saved

## 🏆 Achievements

Unlock achievements by:
- **7 Day Streak**: Read for 7 consecutive days
- **30 Day Streak**: Read for 30 consecutive days  
- **1000 Points**: Earn 1000 reading points
- **1 Hour Reading**: Read for 1 hour in a single session

## 🔧 Configuration

### Quran Pages Directory
The app looks for page images in:
```
C:\Users\Littl\Downloads\quranpages\114\
```

### Supported Image Formats
- JPG/JPEG (recommended)
- PNG
- Other formats supported by Pillow

### Page Naming Convention
Pages should be named as: `quran-1-fa.jpg`, `quran-2-fa.jpg`, ..., `quran-604-fa.jpg`

## 📊 Data Storage

### User Data (`user_data.json`)
- Reading progress and current page
- Streak and points
- Bookmarks and notes
- Settings preferences
- Reading history

### Database (`quran_app.db`)
- Extended Quran data storage
- User statistics
- Achievement tracking

## 🚀 Advanced Features

### Search Functionality
- Search through Arabic text and translations
- Results show Surah and Ayah references
- Click results to navigate directly

### Statistics Tracking
- Daily reading time
- Total pages read
- Current streak
- Achievement progress

### Customization Options
- Theme switching (Dark/Light)
- Font size adjustment
- Display toggles for Arabic/Translation
- Daily goal setting

## 🛠️ Technical Details

### Dependencies
- **tkinter**: GUI framework (built into Python)
- **Pillow**: Image processing for Quran pages
- **sqlite3**: Database functionality (built into Python)

### Performance
- Optimized image loading and caching
- Responsive UI with smooth navigation
- Efficient data storage and retrieval

## 📝 Notes

- The app automatically creates necessary files on first run
- All user data is stored locally
- Page images are loaded on-demand for optimal performance
- Settings are preserved between sessions

## 🔮 Future Enhancements

- Audio recitation integration
- Multiple translation options
- Community features
- Mobile app version
- Cloud sync capabilities

---

**Made with ❤️ for the Muslim community**

For support or feature requests, please refer to the application's built-in help system or contact the developer.
