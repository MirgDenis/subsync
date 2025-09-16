# About
Script for shifting provided subtitles accroing to event postion in subtitles from mkv video, and merging shifted subtitles in mkv. 

# Quick start
Run following to build image:
```
podman build . -t subs
```
Then place foo.mkv and foo.srt inside repo and run subsync:
```
podman run -it --rm -v `pwd`:/tmp/subsync subs python3 /tmp/subsync/sub_sync.py --output /tmp/subsync/output.mkv --video-path /tmp/subsync/foo.mkv --subs-path /tmp/subsync/foo.srt --video-index 10 --subs-index 1
```

# Notes
Args defaults are set according specific use case and can be reconfigured
