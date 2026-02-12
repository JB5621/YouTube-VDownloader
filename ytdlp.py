# Jemshit Boss
import yt_dlp
import os
import sys
from pathlib import Path


class YouTubeDownloader:
    """YouTube video downloader using yt-dlp"""
    
    # Video quality options
    VIDEO_QUALITIES = {
        '1': {'name': 'Best (4K+)', 'format': 'bestvideo+bestaudio/best'},
        '2': {'name': '1080p', 'format': 'bestvideo[height<=1080]+bestaudio/best'},
        '3': {'name': '720p', 'format': 'bestvideo[height<=720]+bestaudio/best'},
        '4': {'name': '480p', 'format': 'bestvideo[height<=480]+bestaudio/best'},
        '5': {'name': '360p', 'format': 'bestvideo[height<=360]+bestaudio/best'},
    }
    
    # Audio quality options (bitrate in kbps)
    AUDIO_QUALITIES = {
        '1': {'name': 'Best (320kbps)', 'bitrate': '320'},
        '2': {'name': 'High (256kbps)', 'bitrate': '256'},
        '3': {'name': 'Medium (192kbps)', 'bitrate': '192'},
        '4': {'name': 'Low (128kbps)', 'bitrate': '128'},
    }
    
    def __init__(self, output_path="downloads"):
        """Initialize the downloader with output directory"""
        self.output_path = output_path
        self.create_output_directory()
        self.selected_video_quality = '1'
        self.selected_audio_quality = '3'
    
    def create_output_directory(self):
        """Create output directory if it doesn't exist"""
        Path(self.output_path).mkdir(parents=True, exist_ok=True)
        print(f"Output directory: {os.path.abspath(self.output_path)}")
    
    def show_video_quality_menu(self):
        """Display video quality selection menu"""
        print("\n" + "="*50)
        print("Select Video Quality:")
        print("="*50)
        for key, value in self.VIDEO_QUALITIES.items():
            marker = "✓" if key == self.selected_video_quality else " "
            print(f"{key}. [{marker}] {value['name']}")
        
        choice = input("\nSelect quality (1-5): ").strip()
        if choice in self.VIDEO_QUALITIES:
            self.selected_video_quality = choice
            print(f"✓ Video quality set to: {self.VIDEO_QUALITIES[choice]['name']}")
        else:
            print("Invalid choice, keeping current quality")
    
    def show_audio_quality_menu(self):
        """Display audio quality selection menu"""
        print("\n" + "="*50)
        print("Select Audio Quality (MP3):")
        print("="*50)
        for key, value in self.AUDIO_QUALITIES.items():
            marker = "✓" if key == self.selected_audio_quality else " "
            print(f"{key}. [{marker}] {value['name']}")
        
        choice = input("\nSelect quality (1-4): ").strip()
        if choice in self.AUDIO_QUALITIES:
            self.selected_audio_quality = choice
            print(f"✓ Audio quality set to: {self.AUDIO_QUALITIES[choice]['name']}")
        else:
            print("Invalid choice, keeping current quality")
    
    def download_video(self, url, audio_only=False):
        """
        Download video from YouTube
        
        Args:
            url (str): YouTube video URL
            audio_only (bool): If True, download only audio as MP3
        """
        try:
            # Validate URL
            if not self.is_valid_youtube_url(url):
                print("Error: Invalid YouTube URL")
                return False
            
            # Get selected quality
            if audio_only:
                quality = self.AUDIO_QUALITIES[self.selected_audio_quality]
                quality_name = quality['name']
            else:
                quality = self.VIDEO_QUALITIES[self.selected_video_quality]
                quality_name = quality['name']
            
            # Configure yt-dlp options
            ydl_opts = {
                'format': quality['format'] if not audio_only else 'bestaudio/best',
                'outtmpl': os.path.join(self.output_path, '%(title)s.%(ext)s'),
                'quiet': False,
                'no_warnings': False,
                'progress_hooks': [self.progress_hook],
            }
            
            # Add audio-only options
            if audio_only:
                ydl_opts.update({
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': quality['bitrate'],
                    }],
                })
            
            # Download
            print(f"\nDownloading: {url}")
            print(f"Quality: {quality_name}")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get('title', 'Unknown')
                print(f"\n✓ Successfully downloaded: {title}")
                return True
                
        except Exception as e:
            print(f"Error downloading video: {e}")
            return False
    
    def is_valid_youtube_url(self, url):
        """Check if URL is a valid YouTube URL"""
        youtube_domains = ['youtube.com', 'youtu.be', 'www.youtube.com']
        return any(domain in url for domain in youtube_domains)
    
    def progress_hook(self, d):
        """Display download progress"""
        if d['status'] == 'downloading':
            percent = d.get('_percent_str', 'N/A')
            speed = d.get('_speed_str', 'N/A')
            eta = d.get('_eta_str', 'N/A')
            print(f"Progress: {percent} at {speed} ETA: {eta}", end='\r')
        elif d['status'] == 'finished':
            print("\nDownload finished, now converting...")


def main():
    """Main function"""
    print("=" * 60)
    print("YouTube Video Downloader using yt-dlp")
    print("=" * 60)
    
    downloader = YouTubeDownloader("downloads")
    
    while True:
        print("\n" + "="*60)
        print("Main Menu:")
        print("="*60)
        print("1. Download video")
        print("2. Download audio only (MP3)")
        print("3. Batch download from file")
        print("4. Set video quality")
        print("5. Set audio quality")
        print("6. View current settings")
        print("7. Exit")
        
        choice = input("\nSelect option (1-7): ").strip()
        
        if choice == '1':
            url = input("Enter YouTube URL: ").strip()
            if url:
                downloader.download_video(url, audio_only=False)
        
        elif choice == '2':
            url = input("Enter YouTube URL: ").strip()
            if url:
                downloader.download_video(url, audio_only=True)
        
        elif choice == '3':
            file_path = input("Enter file path with URLs (one per line): ").strip()
            if os.path.exists(file_path):
                try:
                    with open(file_path, 'r') as f:
                        urls = [line.strip() for line in f if line.strip()]
                    for i, url in enumerate(urls, 1):
                        print(f"\n[{i}/{len(urls)}]")
                        downloader.download_video(url, audio_only=False)
                except Exception as e:
                    print(f"Error reading file: {e}")
            else:
                print("File not found!")
        
        elif choice == '4':
            downloader.show_video_quality_menu()
        
        elif choice == '5':
            downloader.show_audio_quality_menu()
        
        elif choice == '6':
            print("\n" + "="*60)
            print("Current Settings:")
            print("="*60)
            print(f"Video Quality: {downloader.VIDEO_QUALITIES[downloader.selected_video_quality]['name']}")
            print(f"Audio Quality: {downloader.AUDIO_QUALITIES[downloader.selected_audio_quality]['name']}")
            print(f"Output Directory: {os.path.abspath(downloader.output_path)}")
        
        elif choice == '7':
            print("Goodbye!")
            break
        
        else:
            print("Invalid option!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDownload interrupted by user.")
        sys.exit(0)
