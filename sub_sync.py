import srt
import ass
import argparse
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('--video-path', required=True, help="Path to video with subs")
parser.add_argument('--subs-path', required=True, help="Path to subs")
parser.add_argument('--output', default="/tmp/subs/output.mkv", help="Path to video with merged synced subs")
parser.add_argument('--video-index', default=0, type=int, help="Index of event in subs from video")
parser.add_argument('--subs-index', default=15, type=int, help="Index of event in provided subs")
parser.add_argument('--track', default=2, type=int, help="Track number in MKV container")
args = parser.parse_args()

video_subs_path = "/tmp/video_subs.ass"
synced_subs_path = "/tmp/synced_subs.srt"
subprocess.run(["mkvextract", "tracks", args.video_path, "{0}:{1}".format(args.track, video_subs_path)])

with open(video_subs_path, encoding='utf_8_sig') as f:
    video_subs = ass.parse(f)
    video_time = video_subs.events[args.video_index].start

with open(args.subs_path) as f:
    subs = f.read()

for sub in srt.parse(subs):
    if sub.index == args.subs_index:
        subs_time = sub.start

drift = subs_time - video_time
synced_subs = []
for sub in srt.parse(subs):
    # If drift is positive, then substract it
    # Else (drift is negative) add it
    if drift.days >= 0:
        sub.start -= drift
        sub.end -= drift
    else:
        sub.start += abs(drift)
        sub.end += abs(drift)
    # Do not append negative time events.
    if sub.start.days >= 0 and sub.end.days >= 0:
        synced_subs.append(sub)
composed_subs = srt.compose(synced_subs)
with open(synced_subs_path, "w") as f:
    f.write(composed_subs)

subprocess.run(["mkvmerge", "-o", args.output, args.video_path, synced_subs_path])
