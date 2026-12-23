# Daily run

Goal: one original animated Short (30-55 s) about a true, surprising story from history, posted publicly to the owner's channel. The owner chose fully automatic posting on 23 Dec 2026.

## 1. Check first
- Read `LOG.md`. If there is a line for today (Africa/Lagos), stop: never post twice in a day.
- Also read the newest YouTube upload_video entries in Windsor.ai's get_action_history. If one succeeded today, add the missing log line and stop.
- Read `GROWTH.md` and apply it to the story choice, script, first frame and title.
- Run `./setup.sh`.

## 2. Pick a story
- Not in `LOG.md`, and a different kind of story, place and century from the last five. Cover the whole world, Africa included.
- Good: strange races, failed inventions, bizarre bets, animals in odd jobs, lucky accidents, hoaxes that were exposed, daring escapes, forgotten firsts.
- Avoid: living people, current politics, religion disputes, atrocities, massacres, sexual content, suicide, gore, medical or money advice, conspiracy theories, stories about children being harmed.
- Every claim in the script needs two independent reliable sources (museum, encyclopedia, university, major newspaper or magazine). Open them; do not rely on memory. If sources disagree, leave it out or say "reportedly". If the story will not verify, pick another one.
- Write in fresh words. Never copy sentences from a source.

## 3. Write it
- 85-125 words, 6-9 scenes. First sentence is the hook and must be true. Short spoken sentences. End on a twist, no "like and subscribe".
- Mention numbers as they should be read on screen; put odd pronunciations in `SAY`.
- Captions split every 3 words, so check no group misleads on its own.

## 4. Draw it
- Copy the structure of `episodes/1904-marathon.py` into `episodes/YYYY-MM-DD-name.py`. **Write new scene art for every story.** Add new props to `art.py` when needed. Do not reuse the stadium, car or runners as filler: YouTube does not pay channels whose videos look like one template.
- Change palette, setting, `MOOD` (playful, tense, wonder), `SEED` and voice (`am_michael`, `bm_george`, `bf_emma`, `af_heart`) to suit the story.
- Generic cartoon people only. No logos, known characters, real photos, or copies of artworks.
- Something must move in every scene. Main action between y=300 and y=1300; captions sit near y=1390; keep signs away from faces.
- `python3 engine.py episodes/FILE.py --stills`, look at stills.png, and fix overlaps, cut-off words and pictures that contradict the words. Then render without `--stills`.
- Check the finished file: 1080x1920, under 59 s, has sound, and view a few frames.

## 5. Post it
- `TITLE` at most 70 characters, true, no clickbait lie. `DESCRIPTION`: one or two lines, source names, the line "Script, voice and animation made with AI.", 2-3 hashtags.
- **Straight before uploading, check get_action_history again.** If any upload_video succeeded today (Lagos date), do not upload.
- `./host.sh FILE` prints the public link.
- Windsor.ai `youtube_upload_video`: account 253281, that link, title, description, tags, category_id "27", made_for_kids false, privacy_status "public". Call it ONCE. If the answer is unclear, check get_action_history before anything else. Never retry blindly.
- Only this channel, only this one video. Do not reply to comments, change other videos or change settings.

## 6. Record it
- Add the line to `LOG.md`, commit the episode file, `art.py` if changed and `LOG.md`, and push to `main`.
- Tell the owner: title, link, one line on the story.

## If something fails
Try to fix it first: if the story will not verify, pick another; if a scene breaks, redraw it; if the render fails, find the cause. A tool that timed out may have worked, so check before trying again. There is a backup run at 20:23 on the same day. Skip the day only when it truly cannot be done, and never post something wrong or half-finished to keep the streak. Say plainly what failed and what the owner needs to do (for example, reconnect YouTube in Windsor.ai, or its plan limit).
