import requests
from pytube import YouTube


channel_id = "UCsz96XQ4oemJBmQbENowzcQ"
api_key = "AIzaSyDlliemhoaWwmpMqrN0XH7RsVI_0IBrGjU"

# Use the YouTube Data API to get a list of videos from the channel
url = f"https://www.googleapis.com/youtube/v3/search?key={api_key}&channelId={channel_id}&part=snippet,id&order=date&maxResults=20"
response = requests.get(url)
data = response.json()
if response.status_code != 200:
    print(response.json())

# Iterate through the videos in the channel
for video in data["items"]:
    video_link = f"https://www.youtube.com/watch?v={video['id']['videoId']}"
    video = YouTube(video_link)
    print(f"Downloading {video.title}")
    video.download()
    print(f"{video.title} has been downloaded!")
