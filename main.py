import os

from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.event import KeywordQueryEvent
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.RunScriptAction import RunScriptAction
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem


DOWNLOAD_DIR = "/home/soynerd/Downloads/Youtube"


class YTDExtension(Extension):
    def __init__(self):
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryListener())


class KeywordQueryListener(EventListener):
    def on_event(self, event, extension):
        query = event.get_argument() or ""
        keyword = extension.preferences.get("keyword", "ytd")

        if not query.strip():
            return RenderResultListAction([
                ExtensionResultItem(
                    icon='images/icon.png',
                    name="YouTube Downloader",
                    description=(
                        f"Use '{keyword} <url>' for a single video or "
                        f"'{keyword} <playlist_url> -all' for a full playlist."
                    ),
                    on_enter=RenderResultListAction([])
                ),
                ExtensionResultItem(
                    icon='images/icon.png',
                    name=f"{keyword} <url>",
                    description="Download one video to /home/soynerd/Downloads/Youtube",
                    on_enter=RenderResultListAction([])
                ),
                ExtensionResultItem(
                    icon='images/icon.png',
                    name=f"{keyword} <playlist_url> -all",
                    description="Download an entire playlist into its own folder",
                    on_enter=RenderResultListAction([])
                )
            ])

        args = query.strip().split()
        url = args[0]
        is_playlist = len(args) > 1 and args[1].lower() in {"all", "-all"}

        os.makedirs(DOWNLOAD_DIR, exist_ok=True)

        if is_playlist:
            output_template = os.path.join(
                DOWNLOAD_DIR,
                "%(playlist)s/%(playlist_index)s - %(title)s.%(ext)s"
            )
        else:
            output_template = os.path.join(
                DOWNLOAD_DIR,
                "%(title)s.%(ext)s"
            )

        cmd = f'/usr/local/bin/yt-dlp --js-runtimes node -f "bv*+ba/b" -o "{output_template}" "{url}"'

        return RenderResultListAction([
            ExtensionResultItem(
                icon='images/icon.png',
                name="Download playlist with yt-dlp" if is_playlist else "Download video with yt-dlp",
                description=(
                    f"Save to {DOWNLOAD_DIR}"
                    if not is_playlist else
                    f"Save playlist to {DOWNLOAD_DIR}/<playlist_name>"
                ),
                on_enter=RunScriptAction(cmd, None)
            )
        ])


if __name__ == "__main__":
    YTDExtension().run()
