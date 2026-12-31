# @soloaimentor daily top-up: runbook

This repository makes the Reels and carousels for @soloaimentor, a faceless Instagram page about AI for one-person businesses. The daily scheduled task follows this file.

## Goal
Keep **at least 3 posts waiting** in Buffer at all times. When fewer than 3 are waiting, make enough new posts to get back to 3, add them straight to the Buffer queue, and log them here.

## Accounts and IDs
- Buffer organization: "My organization", id `6b35bb85ec8075de78f77a74`
- Instagram channel: soloaimentor, id `6b35bfbaff36e1dda24fef0e`, time zone America/Los_Angeles
- Buffer free plan: at most 10 scheduled posts. Never schedule more than that.

## Daily steps
1. **Count what's waiting.** Use Buffer `list_posts` for the channel: count posts with status scheduled or draft that are due in the future. If 3 or more, stop and report "Queue OK: N waiting."
2. **Decide what to make.** Need = 3 minus waiting. Keep about **5 Reels for every 2 carousels**: look at the last 7 posts in `content_log.md`, and make a carousel only if fewer than 2 of those were carousels and an unused carousel is left in `ready_carousels/`. Otherwise make a Reel.
3. **Set up** (first time in a session): `bash setup.sh`.
4. **Use ready scripts first.** If `content_log.md` lists a ready Reel script, render that one and use its `.caption.txt`, then remove it from the ready list. Otherwise **write each Reel script** as `scripts/<slug>.json`, copying the shape of the existing scripts:
   - Pick a topic from the pillars below that is **not** in `content_log.md` (no repeats of an idea, even reworded).
   - 6 to 9 scenes, 18 to 28 seconds total. Scene types: hook, chat, filecard, checklist, prompt, calendar, compare, progress, stat, steps, cta (see `scenes.js`).
   - Scene 1 is a `hook`: a short, punchy line under 7 words, often "Stop …" or a surprising claim. Last scene is a `cta` with "Follow for more …" (no keyword unless told).
   - Voice `am_echo`, speed `1.25`. Never use the voices Adam or Eric.
   - Every `on` word must appear in that scene's `say` text.
   - Text markers: `word*l` lime, `*o` orange, `*c` cyan, `*v` violet, `*g` green, `*r` coral, `*y` yellow.
   - Claims must be true and practical. No invented statistics, no tool prices, no promises of income.
5. **Render**: `python3 make_reel.py scripts/<slug>.json`. Output: `reels/<slug>/<slug>.mp4` and `<slug>_frames.png`. Read the frames image and check nothing overlaps or is cut off; fix the script and render again if needed.
6. **Write the caption**: 2 to 4 short paragraphs in plain words, the core tip spelled out, then "Follow @soloaimentor for more …", then 5 hashtags. Match the style of the captions in `content_log.md`.
7. **Upload to Buffer**: copy the file into the working folder, then `upload_client_file` (videos one at a time; images can go together). Then `create_post` with `schedulingType: automatic`, `mode: addToQueue` (straight to the queue, no draft), and metadata `{"instagram": {"type": "reel", "shouldShareToFeed": true, "isAiGenerated": true}}`. For a carousel: images in order and `{"instagram": {"type": "post", "shouldShareToFeed": true}}`, caption from `ready_carousels/captions.md`.
8. **Log it**: add a line to `content_log.md` (date, slug, type, hook, pillar), commit and push to `main`.
9. **Report** in one short message: what was made, when each will post, and the Buffer post ids.

If anything fails (render, upload, Buffer limit), stop, make nothing half-done, and report what happened.

## Content pillars (rotate; don't do the same pillar twice in a row)
1. Content: batching, repurposing, hooks, captions, posting with AI
2. Tools: simple setups (Projects, custom instructions, free tools)
3. Spend less on AI: cheaper models for drafts, usage limits, free options
4. Research: checking demand, reading reviews, competitor checks
5. Admin: email, call notes, SOPs, invoices, client follow-ups
6. Planning: weekly review, priorities, goal setting, time blocking
7. Quick wins: one prompt that saves 30 minutes today
8. Setup: making AI remember your business, templates, checklists

## Rules
- Faceless brand. Never mention Josh's name, dentistry or his other projects.
- No music is added here (Buffer can't attach music on this connection).
- Don't change the look (`style.css`, `template.html`) or the voice without being asked.
