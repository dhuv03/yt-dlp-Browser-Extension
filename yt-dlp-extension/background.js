async function getActiveTabUrl() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  return tab?.url || "";
}

function isYouTubeVideo(url) {
  return /^https?:\/\/(www\.|m\.)?(youtube\.com\/(watch|shorts)|youtu\.be\/)/.test(url);
}

chrome.action.onClicked.addListener(async () => {
  const url = await getActiveTabUrl();
  if (!isYouTubeVideo(url)) {
    chrome.notifications.create({
      type: "basic",
      iconUrl: "icon.png",
      title: "yt-dlp",
      message: "Not a YouTube video page."
    });
    return;
  }

  try {
    const res = await fetch("http://127.0.0.1:8123/download", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url })
    });

    const data = await res.json();

    if (res.ok && data.ok) {
      chrome.notifications.create({
        type: "basic",
        iconUrl: "icon.png",
        title: "yt-dlp",
        message: "Download started! Check your Downloads folder."
      });
    } else {
      chrome.notifications.create({
        type: "basic",
        iconUrl: "icon.png",
        title: "yt-dlp Error",
        message: data.error || "Helper didn't respond correctly."
      });
    }
  } catch (e) {
    chrome.notifications.create({
      type: "basic",
      iconUrl: "icon.png",
      title: "yt-dlp Helper Not Running",
      message: "Run: python C:\\yt-dlp\\yt_dlp_helper.py"
    });
  }
});
