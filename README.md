# YouTube Video Downloader

A powerful YouTube video downloader with quality selection built using `yt-dlp`.

## Features

✨ **Video Download**
- Download videos in multiple qualities (Best, 1080p, 720p, 480p, 360p)
- Download audio only as MP3 with custom bitrates (320kbps, 256kbps, 192kbps, 128kbps)
- Batch download multiple videos from a file
- Real-time download progress display

## Installation

### Prerequisites
- Python 3.7+
- Git

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/youtube-downloader.git
cd youtube-downloader
```

2. Create a virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install yt-dlp ffmpeg-python
```

## Usage

Run the application:
```bash
python ytdlp.py
```

### Menu Options

1. **Download video** - Download a single YouTube video
2. **Download audio only (MP3)** - Extract audio as MP3
3. **Batch download from file** - Download multiple videos from a file
4. **Set video quality** - Choose video resolution
5. **Set audio quality** - Choose audio bitrate
6. **View current settings** - Check active quality settings
7. **Exit** - Close the application

### Example

```
Select option (1-7): 1
Enter YouTube URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Videos will be saved in the `downloads` folder.

## Quality Options

### Video Qualities
- **Best (4K+)** - Highest available quality
- **1080p** - Full HD
- **720p** - HD
- **480p** - Standard definition
- **360p** - Low bandwidth

### Audio Qualities (MP3)
- **Best (320kbps)** - Maximum quality
- **High (256kbps)** - High quality
- **Medium (192kbps)** - Standard quality (default)
- **Low (128kbps)** - Low bandwidth

## File Structure

```
youtube-downloader/
├── ytdlp.py          # Main application
├── README.md         # This file
├── venv/             # Virtual environment
└── downloads/        # Downloaded files (auto-created)
```

## Requirements

- `yt-dlp` - YouTube downloader
- `ffmpeg-python` - FFmpeg wrapper for audio conversion
- `future` - Python 2/3 compatibility library

## Notes

- Make sure you have internet connection for downloading
- Large files may take time depending on your connection speed
- Downloaded files are saved in the `downloads` folder
- Respect YouTube's Terms of Service when downloading content

## License

MIT License

## Author

Created with ❤️ using yt-dlp
