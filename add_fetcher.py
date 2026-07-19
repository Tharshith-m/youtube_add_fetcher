import yt_dlp
import os


def download_ads(query, num_videos=10):

    output_folder = "bike_downloaded_ads"
    os.makedirs(output_folder, exist_ok=True)

    search_query = f"ytsearch{num_videos}:{query}"

    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": f"{output_folder}/%(title)s.%(ext)s",
        "ignoreerrors": True,            # skip unavailable videos
        "quiet": False,
        "noplaylist": True,
        "match_filter": yt_dlp.utils.match_filter_func("duration < 600")  # ads < 10 minutes
    }

    print(f"\nSearching and downloading {num_videos} ads for: {query}\n")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([search_query])

    print("\n✅ Download completed!")


if __name__ == "__main__":

    # Example
    download_ads("sports bikes advertisements", 10)