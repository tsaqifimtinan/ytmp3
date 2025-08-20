# 🎵 YouTube, YouTube Music & SoundCloud to MP3 Converter

A powerful Python tool that downloads audio from YouTube, YouTube Music, and SoundCloud, converting them to high-quality MP3 files (320kbps) with complete metadata preservation including title, artist, album art, and more.

## ✨ Features

- **Multi-Platform Support**: YouTube, YouTube Music, and SoundCloud
- **High Quality**: 320kbps MP3 output
- **Complete Metadata**: Automatically adds title, artist, album, year, and album art
- **Smart URL Handling**: Automatically detects and converts YouTube Music URLs
- **Fallback Mechanisms**: Multiple retry strategies for maximum compatibility
- **Windows Integration**: Saves to Windows Music folder by default
- **Cookie Support**: Handles age-restricted content with cookies.txt
- **Error Recovery**: Robust error handling with automatic retries

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- FFmpeg (for audio conversion)

### Installation

1. **Clone or download this repository**
2. **Install Python dependencies:**
   ```bash
   pip install yt-dlp mutagen requests
   ```
3. **Install FFmpeg:**
   - Download from [ffmpeg.org](https://ffmpeg.org/download.html)
   - Add to your system PATH

### Usage

#### Command Line Interface (Recommended)

Run the main converter:
```bash
python mp3converter.py
```

The program will:
1. Check all dependencies
2. Prompt you for URLs
3. Download and convert to MP3
4. Save files to your Music folder with metadata

**Example session:**
```
🎵 YouTube, YouTube Music & SoundCloud to MP3 Converter (320kbps with metadata)
============================================================
🔧 Checking dependencies...
✓ yt-dlp is installed
✓ mutagen is installed  
✓ requests is installed
✓ ffmpeg is available

📁 Output directory: C:\Users\YourName\Music
🔗 Enter YouTube, YouTube Music, or SoundCloud URL (or 'quit' to exit): 
```

## 🛠️ Technical Features

### Smart YouTube Music Handling
- Automatically detects YouTube Music URLs
- Converts `music.youtube.com` URLs to regular YouTube URLs for better compatibility
- Handles the latest YouTube API changes and restrictions

### Advanced Configuration
- **Multiple Player Clients**: Uses web, iOS, and Android Music clients for maximum compatibility
- **PO Token Bypass**: Automatically handles missing PO Token formats
- **Cookie Integration**: Supports cookies.txt for age-restricted content
- **Retry Logic**: Progressive fallback from complex to simple configurations

### Metadata Preservation
- **Title & Artist**: Extracted from video/track information
- **Album Art**: Downloads and embeds thumbnail as album cover
- **Year**: Adds upload year when available
- **File Naming**: Sanitizes filenames for Windows compatibility

## 📁 File Structure

```
ytmp3/
├── mp3converter.py          # Main converter (Updated & Current)
├── mp3converter_gui.py      # GUI version (Outdated)
├── requirements.txt         # Python dependencies
├── cookies.txt             # Optional: For age-restricted content
├── README.md               # This file
└── build/                  # PyInstaller build files (if compiled)
```

## 🔧 Configuration

### Custom Output Directory
```python
converter = YouTubeSoundCloudToMP3Converter(output_dir="/path/to/your/folder")
```

### Using Cookies (Optional)
For age-restricted content, place a `cookies.txt` file in the same directory as the script. You can export cookies from your browser using extensions like "Get cookies.txt".

## 🎯 Supported URLs

### YouTube
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://youtube.com/watch?v=VIDEO_ID`

### YouTube Music  
- `https://music.youtube.com/watch?v=VIDEO_ID`
- `https://music.youtube.com/playlist?list=PLAYLIST_ID`

### SoundCloud
- `https://soundcloud.com/artist/track`
- `https://soundcloud.com/artist/sets/playlist`

## 🖥️ GUI Version (Outdated)

> ⚠️ **Note**: The GUI version (`mp3converter_gui.py`) is outdated and may not work with current YouTube/YouTube Music changes. Use the command-line version (`mp3converter.py`) for the best experience.

The GUI version features:
- Simple Tkinter-based interface
- URL input field
- Output folder selection
- Convert button with progress feedback
- **Status**: Not maintained, may have compatibility issues

To run the GUI (not recommended):
```bash
python mp3converter_gui.py
```

## 📋 Requirements

| Package | Version | Purpose |
|---------|---------|---------|
| yt-dlp | ≥2023.12.30 | Video/audio downloading |
| mutagen | ≥1.47.0 | MP3 metadata editing |
| requests | ≥2.31.0 | HTTP requests for thumbnails |
| FFmpeg | Latest | Audio conversion |

## 🐛 Troubleshooting

### Common Issues

**1. "YouTube Music is not directly supported"**
- This is normal! The script automatically converts YouTube Music URLs to regular YouTube URLs.

**2. "PO Token" warnings**
- These warnings are handled automatically by the script's fallback mechanisms.

**3. "Skipping client 'android' since it does not support cookies"**
- Normal behavior when cookies.txt is present. The script will use other clients.

**4. Download fails completely**
- Try updating yt-dlp: `pip install --upgrade yt-dlp`
- Check if FFmpeg is properly installed
- For age-restricted content, add cookies.txt

### Updating Dependencies

```bash
# Update yt-dlp (recommended regularly)
pip install --upgrade yt-dlp

# Update all dependencies
pip install --upgrade yt-dlp mutagen requests
```

## 🔄 Recent Updates (mp3converter.py)

- **Enhanced YouTube Music Support**: Automatic URL conversion and fallback mechanisms
- **Updated yt-dlp Configuration**: Latest player clients and API handling
- **Improved Error Handling**: Multiple retry strategies with progressive fallback
- **Better Cookie Management**: Smart cookie handling for different scenarios
- **Robust Download Logic**: Handles various YouTube API restrictions

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

## 📄 License

This project is for educational and personal use only. Please respect YouTube's, YouTube Music's, and SoundCloud's Terms of Service.

## ⚠️ Disclaimer

This tool is intended for downloading content that you have permission to download. Users are responsible for complying with copyright laws and platform terms of service.

---

**Status**: 
- ✅ `mp3converter.py` - **Current & Maintained**
- ❌ `mp3converter_gui.py` - **Outdated & Not Recommended**
