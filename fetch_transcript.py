from youtube_transcript_api import YouTubeTranscriptApi

def get_youtube_transcript(video_url):
    try:
        video_id = video_url.split("v=")[-1].split("&")[0]
        print("Video id:", video_id)

        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(video_id, languages=["en"])
        raw_transcript = fetched.to_raw_data()
        transcript = " ".join(entry["text"] for entry in raw_transcript)
        return transcript

    except TranscriptsDisabled:
        print("No captions available for this video.")
    except NoTranscriptFound:
        print("No transcript found in the requested language.")
    except VideoUnavailable:
        print("The video is unavailable.")
    except Exception as e:
        print("An unexpected error occurred:", str(e))


