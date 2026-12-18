# Pull missing video captions on Eugene's Mac

YouTube blocks cloud servers, so captions for the 184 videos in `tools/need_captions.txt` are pulled from the Mac.

1. `pip3 install -U yt-dlp` (or `brew install yt-dlp`).
2. For each id: `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*,en" --sub-format vtt --sleep-requests 1 -o "captions/raw/%(id)s.%(ext)s" "https://www.youtube.com/watch?v=ID"`, plus `--print "%(id)s\t%(title)s\t%(duration)s"` into `captions/meta.tsv`.
3. Convert each .vtt to plain text (drop timestamps, tags and repeated lines) as `captions/ID.txt`, first line `Title: ...`, second `URL: https://www.youtube.com/watch?v=ID`.
4. Videos with no captions: download audio only and transcribe with faster-whisper (model "small", English), save the same way, and note them in `captions/whisper.txt`.
5. List failures with the reason in `captions/failed.txt`, commit `captions/` and push to main.
