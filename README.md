# history-shorts

Makes one animated history Short a day for the YouTube channel **Moustache History**.
Script, voice and animation are made with AI; every fact is checked against published sources.

- `PLAYBOOK.md`: what the daily run does, step by step
- `GROWTH.md`: how each Short is built to be watched, updated from real viewer data
- `WEEKLY_REVIEW.md`: how the weekly check works
- `LOG.md`: every episode posted, with its link and sources
- `engine.py`, `art.py`: turn an episode file into a 1080x1920 video
- `episodes/`: one file per episode
- `latest-video` branch: the most recent finished video only

Make a video: `./setup.sh && python3 engine.py episodes/1904-marathon.py`
