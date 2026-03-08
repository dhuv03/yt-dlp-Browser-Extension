from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess, os, sys, threading, re

app = Flask(__name__)
CORS(app)

# Absolute path to yt-dlp.exe (same folder as this script)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
YTDLP_PATH = os.path.join(SCRIPT_DIR, "yt-dlp.exe")

# ffmpeg location - explicitly set so yt-dlp can always find it
FFMPEG_DIR = r"C:\ffmpeg\bin"

# Where to save files (Downloads)
DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Downloads")

# Basic YouTube URL pattern
YT_PATTERN = re.compile(r"^https?://(www\.|m\.)?(youtube\.com/(watch|shorts)|youtu\.be/)")

def run_ytdlp(url):
    cmd = [
        YTDLP_PATH,
        "-o", "%(title)s.%(ext)s",
        "-P", DOWNLOAD_DIR,
        "-f", "bv*+ba/b",
        "--merge-output-format", "mp4",
        "--ffmpeg-location", FFMPEG_DIR,
        "--newline",          # forces yt-dlp to print progress on new lines instead of \r
        # "-k",               # uncomment to keep original video + audio files after merging
        url
    ]
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,   # merge stderr into stdout
        text=True,
        bufsize=1                    # line-buffered
    )
    # Stream every line to the Flask terminal in real time
    for line in proc.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
    proc.wait()

@app.route("/download", methods=["POST"])
def download():
    data = request.get_json(force=True)
    url = data.get("url", "").strip()
    if not url:
        return jsonify({"ok": False, "error": "No URL"}), 400
    if not YT_PATTERN.match(url):
        return jsonify({"ok": False, "error": "Not a valid YouTube URL"}), 400
    threading.Thread(target=run_ytdlp, args=(url,), daemon=True).start()
    return jsonify({"ok": True, "msg": f"Started download for {url}"}), 200

if __name__ == "__main__":
    print("Helper running on http://127.0.0.1:8123")
    app.run(host="127.0.0.1", port=8123)
