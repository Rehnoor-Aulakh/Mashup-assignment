# Music Mashup Generator

A Python-based application that automatically creates music mashups by downloading songs from YouTube, trimming them to a specified duration, and merging them into a single audio file. Available as both a command-line tool and a web application.

## Features

- 🎵 Downloads multiple songs from YouTube based on artist/singer name
- ✂️ Automatically trims audio files to specified duration
- 🔀 Merges trimmed audio clips into a single mashup file
- 🌐 Web interface for easy access
- 📧 Email delivery of generated mashup files
- 🎯 Supports multiple audio formats (MP3, M4A, WebM)

## Project Structure

```
mashup_assignment/
├── 102317137.py          # Command-line interface
├── mashup_web/
│   ├── app.py           # Flask web application
│   └── downloads/       # Temporary storage for downloaded files
└── README.md
```

## Requirements

- Python 3.7+
- FFmpeg (required for audio processing)

### Python Dependencies

```
yt-dlp
pydub
flask
```

## Installation

1. **Clone or download this repository**

2. **Install FFmpeg** (required for audio processing)
   
   **macOS:**
   ```bash
   brew install ffmpeg
   ```
   
   **Ubuntu/Debian:**
   ```bash
   sudo apt-get install ffmpeg
   ```
   
   **Windows:**
   Download from [ffmpeg.org](https://ffmpeg.org/download.html)

3. **Install Python dependencies**
   ```bash
   pip install yt-dlp pydub flask
   ```

## Usage

### Command-Line Interface

Run the script with the following arguments:

```bash
python 102317137.py <ArtistName> <NumberOfVideos> <AudioDuration> <OutputFileName>
```

**Parameters:**
- `ArtistName`: Name of the singer/artist to search for
- `NumberOfVideos`: Number of videos to download (must be > 10)
- `AudioDuration`: Duration in seconds to trim each audio (must be > 20)
- `OutputFileName`: Name of the output mashup file (e.g., output.mp3)

**Example:**
```bash
python 102317137.py "Ed Sheeran" 15 30 mashup_output.mp3
```

This will:
1. Download 15 Ed Sheeran songs from YouTube
2. Trim each to 30 seconds
3. Merge them into `mashup_output.mp3`

### Web Application

1. **Start the Flask server:**
   ```bash
   cd mashup_web
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:8080
   ```

3. **Fill in the form:**
   - Singer Name: Artist or singer to search for
   - Number of Videos: How many videos to download (>10)
   - Duration in Seconds: Length of each audio clip (>20)
   - Your Email: Email address to receive the mashup file

4. **Click "Generate Mashup"** and wait for the email with your mashup file!

### Email Configuration (Web App)

To enable email functionality, update the following in `mashup_web/app.py`:

```python
source_account = "your_email@gmail.com"
auth_token = "your_app_password_here"
```

**Note:** For Gmail, you'll need to generate an [App Password](https://support.google.com/accounts/answer/185833) instead of using your regular password.

## How It Works

### CLI Workflow
1. **Download**: Uses `yt-dlp` to search and download audio from YouTube
2. **Process**: Converts downloaded files to MP3 format
3. **Trim**: Cuts each audio file to specified duration
4. **Merge**: Combines all trimmed files into a single mashup
5. **Output**: Saves the final mashup to specified filename

### Web App Workflow
1. User submits form with mashup parameters
2. Server validates input (email format, numeric values, minimum thresholds)
3. Generates mashup using the same core logic as CLI
4. Creates a ZIP file containing the mashup
5. Sends the ZIP file to user's email
6. Displays success/error message

## Input Validation

Both interfaces enforce the following rules:
- Number of videos must be greater than 10
- Audio duration must be greater than 20 seconds
- Email must be in valid format (web app only)
- All fields are required

## Error Handling

The application handles common errors including:
- Invalid input parameters
- Network connection issues during download
- Audio processing errors
- Email delivery failures (web app)

## Limitations

- Requires active internet connection
- Download speed depends on network bandwidth
- Large number of videos may take significant time to process
- Email functionality requires SMTP server configuration

## Troubleshooting

**FFmpeg not found:**
- Ensure FFmpeg is installed and accessible in your system PATH

**Download errors:**
- Check your internet connection
- Some videos may be restricted or unavailable

**Email not sending:**
- Verify email credentials are correct
- For Gmail, use an App Password instead of regular password
- Check firewall settings for SMTP port 465

## License

This project is for educational purposes.

## Disclaimer

This tool is intended for personal use only. Please respect copyright laws and YouTube's Terms of Service. Only download content you have permission to use.
