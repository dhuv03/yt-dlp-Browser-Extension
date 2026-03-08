# 🎬 One Tap YouTube Downloader

A Chrome extension + local Flask server that lets you download any YouTube video in **one click** — right from your browser.

## But wait... yt-dlp already exists. Why this?

Great question. [yt-dlp](https://github.com/yt-dlp/yt-dlp) is an incredible command-line tool, but it has friction:

| Using yt-dlp directly | Using this extension |
|---|---|
| Copy the YouTube URL | Just click the extension icon |
| Open a terminal | No terminal needed (runs in background) |
| Type `yt-dlp <url>` with flags | Flags are pre-configured for best quality |
| Repeat for every video | One click, every time |

**This project wraps yt-dlp** with a tiny Flask server and a Chrome extension so you never have to leave your browser. You're still using yt-dlp under the hood — you just don't have to think about it.

## How It Works

```
Chrome Extension  →  Flask Server (localhost:8123)  →  yt-dlp.exe  →  MP4 in Downloads/
   (1 click)           (receives URL)                 (downloads)       (done!)
```

1. You click the extension icon on any YouTube video/shorts page
2. The extension sends the URL to a local Flask server running on port `8123`
3. The server calls `yt-dlp.exe` which downloads the best video + audio streams
4. FFmpeg merges them into a single `.mp4` file in your **Downloads** folder
5. Temporary files are cleaned up automatically

## Prerequisites

Make sure you have these installed before setup:

- **Python 3.7+** — [python.org/downloads](https://www.python.org/downloads/)
- **FFmpeg** — needed by yt-dlp to merge video + audio
  ```powershell
  # Option 1: Using winget
  winget install FFmpeg

  # Option 2: Manual download from https://ffmpeg.org/download.html
  # Extract to C:\ffmpeg and make sure C:\ffmpeg\bin is in your PATH
  ```
- **Deno** — needed by yt-dlp to solve YouTube's anti-bot challenges
  ```powershell
  irm https://deno.land/install.ps1 | iex
  ```

## Setup

### 1. Clone this repo

```bash
git clone https://github.com/<your-username>/yt-dlp.git
cd yt-dlp
```

### 2. Download yt-dlp.exe

Download the latest `yt-dlp.exe` from the [official releases](https://github.com/yt-dlp/yt-dlp/releases/latest) and place it in the project root folder (same folder as `yt_dlp_helper.py`).

```
yt-dlp/
├── yt-dlp.exe          ← place it here
├── yt_dlp_helper.py
├── yt-dlp-extension/
│   ├── manifest.json
│   ├── background.js
│   └── icon.png
└── README.md
```

### 3. Install Python dependencies

```bash
pip install flask flask-cors
```

### 4. Load the Chrome extension

1. Open Chrome and go to `chrome://extensions`
2. Enable **Developer mode** (toggle in top-right)
3. Click **Load unpacked**
4. Select the `yt-dlp-extension` folder from this project

### 5. Start the helper server

```bash
python yt_dlp_helper.py
```

You should see:
```
Helper running on http://127.0.0.1:8123
```

**Keep this terminal open while downloading.**

## Usage

1. Make sure the helper server is running (`python yt_dlp_helper.py`)
2. Go to any YouTube video or Shorts page
3. Click the extension icon in your toolbar
4. You'll get a notification: *"Download started!"*
5. Check your **Downloads** folder for the `.mp4` file

## Configuration

You can tweak these settings in `yt_dlp_helper.py`:

| Setting | Default | Description |
|---|---|---|
| `FFMPEG_DIR` | `C:\ffmpeg\bin` | Path to your FFmpeg installation |
| `DOWNLOAD_DIR` | `~/Downloads` | Where downloaded videos are saved |
| `-f "bv*+ba/b"` | Best video + audio | [Format selection docs](https://github.com/yt-dlp/yt-dlp#format-selection) |
| `# "-k"` | Commented out | Uncomment to keep original video/audio files after merging |

## Troubleshooting

### Video not downloading?

1. **Update yt-dlp** (YouTube changes frequently, yt-dlp needs regular updates):
   ```bash
   yt-dlp.exe -U
   ```
2. Restart the helper: `python yt_dlp_helper.py`
3. Try again

### "Helper Not Running" notification?

Make sure you started the server first:
```bash
python yt_dlp_helper.py
```

### FFmpeg not found?

Make sure FFmpeg is installed and the `FFMPEG_DIR` path in `yt_dlp_helper.py` points to the correct location.

## Project Structure

```
yt-dlp/
├── yt_dlp_helper.py          # Flask server that receives URLs and runs yt-dlp
├── yt-dlp-extension/          # Chrome extension (Manifest V3)
│   ├── manifest.json          # Extension config
│   ├── background.js          # Sends YouTube URL to Flask server on click
│   └── icon.png               # Extension toolbar icon
└── README.md
```

## License

This project is for personal use. [yt-dlp](https://github.com/yt-dlp/yt-dlp) is licensed under the Unlicense.
