# YouTube Downloader (Ulauncher Extension)

A simple **Ulauncher extension** to download videos or playlists using `yt-dlp`.

---

## 🚀 Features

* Download a single YouTube video instantly
* Download full playlists into organized folders
* Uses powerful `yt-dlp` backend
* Simple keyword-based usage inside Ulauncher

---

## 📦 Requirements

Make sure you have the following installed:

* `yt-dlp` (recommended latest version)
* `node` (required for some sites via `--js-runtimes node`)
* Ulauncher

---

## ⚙️ Installation

Clone this repository into your Ulauncher extensions directory:

```bash
cd ~/.local/share/ulauncher/extensions/
git clone https://github.com/soynerd/ulauncher-ytd.git com.soynerd.ytd
```

Then restart Ulauncher:

```bash
ulauncher --restart
```

---

## ⌨️ Usage

Default keyword: `ytd`

### ▶️ Download a single video

```text
ytd <url>
```

Example:

```text
ytd https://youtube.com/watch?v=example
```

➡️ Downloads the video into:

```
/home/soynerd/Downloads/Youtube/
```

---

### 📂 Download a full playlist

```text
ytd <url> -all
```

Example:

```text
ytd https://youtube.com/playlist?list=example -all
```

➡️ Downloads into:

```
/home/soynerd/Downloads/Youtube/<playlist_name>/
```

Each file will be named:

```
<playlist_index> - <title>.<ext>
```

---

## 📁 Download Location

By default:

```
/home/soynerd/Downloads/Youtube
```

You can change this by editing `DOWNLOAD_DIR` in `main.py`.

---

## 🛠️ How it Works

The extension runs:

```bash
yt-dlp --js-runtimes node -f "bv*+ba/b"
```

* Best video + audio format
* Automatically merges streams
* Supports playlists when `-all` is used

---

## ⚠️ Notes

* Ensure `/usr/local/bin/yt-dlp` exists, or update the path in `main.py`
* Playlist downloads may take time depending on size
* Some sites may require additional dependencies

---

## 👨‍💻 Developer

Created by **Soynerd**

---

## 📜 License

MIT License (or choose your preferred license)

---
