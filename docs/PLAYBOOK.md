# Small Catastrophes — playbook for scheduled sessions

Read this first in every scheduled run. Talk to the user in Vietnamese ("tớ – cậu"). Keep replies short.
Repo: github.com/Jtahhhhh/small-catastrophes (clone to /home/claude/small-catastrophes if missing; Claude may commit+push here, no co-author trailers).
Channel: YouTube "Small Catastrophes" (Studio id UC-futqz5-t5DS8wOd7wwOmA) + Facebook Page "Small Catastrophes" (Meta Business Suite asset_id 1467826006415447).
Everything in the browser happens in the user's Chrome (Claude in Chrome tools). Start with tabs_context_mcp, work in a new tab, close it at the end.

## Cadence and slots (all times VN, UTC+7)
- Every other day: 1 long video + 3 Shorts on YouTube; Facebook gets ONLY the 3 Shorts as Reels (same times).
- Long video: 03:00 VN on Tue–Sat mornings (15:00 ET), 00:00 VN Sun (12:00 ET Sat), 22:00 VN Sun (10:00 ET Sun).
- Short 1: 07:00 VN on the long video's day. Short 2: 00:00 VN next day. Short 3: 07:00 VN next day.
- Production morning: script to the user ~09:00 for approval, finished files ~10:45 for approval, then schedule.

## v0.6 rules (from the 3 Dec 2026 review: CTR 1.3%, avg view 1:12, Shorts 41% stayed)
- **Angle:** lead with the real precedent. Title = search phrase + real case with place/year,
  e.g. "What If Money Disappeared Overnight? India Tried It in 2016". The top Short so far is the real-event one.
- **Thumbnail:** `"face": {}` in the thumbnail spec (Mortimer close-up, alarmed) + max 3 words that do NOT repeat the title,
  no stamp. Run `yt-package/title.py --title … --thumb …` before rendering.
- **First 15 s:** the worst consequence and its picture first; no intro sting and no "I'm Mortimer Penny" before 0:15 (lint errors).
- **Pacing:** a new picture every ≤6 s (lint warns >6 s, errors >10 s). Split long lines across shots
  (same place, different camera size/angle) rather than holding one frame.
- **Shorts are written for 9:16, not cut down:** ≤35 s (lint error), open on the strangest close-up (not a wide street),
  hook line = the surprising fact, last line loops back to the first.

## Production session
1. Ask the user for the topic first (AskUserQuestion).
2. `git pull`; `mkdir -p ~/.claude/youtube && cp .claude/youtube/voice.md ~/.claude/youtube/`.
3. Skills in `.claude/skills/yt-*` (read each SKILL.md before use): yt-script (hookscore.py on hooks), yt-package (title.py --title --thumb; few words on the thumbnail, big face — Ep 1 CTR was 0.6%), yt-chapters (chapters.py on the .en.srt, then retitle), yt-seo, yt-shorts, yt-comment.
4. Script: copy `episodes/ep04-power-out/build_script.py` as the template → `episodes/epNN-slug/script.json`; every number needs a `source`; run `python3 scripts/lint.py <script>`.
5. `python3 scripts/tts.py <script>` (re-run after ANY script change; render reads timeline.json). Long TTS: run in foreground with timeout ≤590 s and re-run until done (it caches per line).
6. Check stills before rendering: `node scripts/render.mjs episodes/<ep> --frames a,b,c`.
7. `python3 scripts/audio.py <script>` → `node scripts/render.mjs episodes/<ep> --workers 2` (resumable chunks) → `--remux` if audio changes.
8. Thumbnails: `thumbnail` spec in script.json → `node scripts/thumbnail.mjs episodes/<ep>`.
9. Shorts: `python3 scripts/make_short.py <script> shortN "<hook>" i,j,k --vstyle full` (full-height vertical style; old letterboxed style got 100% swipe-away), then tts + audio + render each, then `bash scripts/small.sh build/<ep>-shortN/video.mp4 build/<ep>-shortN/upload_small.mp4` (~3.6 MB, Chrome upload limit is 3.8 MB).
10. SRT: `python3 scripts/srt.py build/<ep>/timeline.json build/<ep>/epNN.en.srt` (same for each Short).
11. Long upload file: `ffmpeg -i video.mp4 -c:v libx264 -preset veryfast -tune animation -b:v 4M -maxrate 6M -bufsize 8M -c:a aac -b:a 160k -movflags +faststart <ep>_1080p_upload.mp4`; send it to the user (SendUserFile) — the user picks it in the YouTube upload dialog (too big for file_upload).
12. Write `build/<ep>/upload.md` (title, description with chapters + SOURCES, tags, pinned comment, Short titles/descriptions). Commit + push the episode.
13. Schedule (see below), then create the follow-up scheduled tasks (see the end).

## YouTube Studio upload (works as of Dec 2026)
- Open `https://studio.youtube.com/channel/UC-futqz5-t5DS8wOd7wwOmA/videos/upload?d=ud`. Find the file input with JS (walk shadow roots for input[type=file], set aria-label "claude-file-input"), then `find` + `file_upload`.
- Title/description: set with JS, not typing (hashtag popups eat clicks):
  `box=document.querySelector('ytcp-video-title #textbox'); box.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,TEXT)` (description: `ytcp-video-description #textbox`). Keep the channel footer ("— Small Catastrophes: everyday systems…") at the end of descriptions.
- Thumbnail (long only): the hidden file input near "Tải tệp lên" in Hình thu nhỏ → file_upload thumbnail.jpg.
- Playlists (long only): both "Hour by Hour: What If Everyday Systems Broke?" and "It Already Happened: Real Small Catastrophes".
- "Hiện chế độ cài đặt nâng cao" → `find` the radio "Có, đã dùng AI" (ref changes every time) → click; tags go in the Thẻ input. Never press Escape (closes the dialog).
- Step 2 "Các thành phần": End screen (long only) → "Nhập từ video"/template "1 video, 1 đăng ký" → Lưu. Subtitles → Tải tệp lên → "Có thông tin thời gian". Before clicking "Tiếp tục", install the hook:
  `const oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){this.setAttribute('aria-label','claude-file-input-2');this.style.display='block';if(!this.isConnected)document.body.appendChild(this);return;}return oc.call(this)}` then find "claude-file-input-2" → file_upload the .srt → Xong.
- Visibility → Lên lịch: click the date button, triple-click the date textbox, type "6 thg 12, 2026" + Enter; time: click the time box and click the option (e.g. "07:00") via find. Click Lên lịch; dismiss "Đã hiểu" if shown. Keep the tab open until a long upload finishes.
- Verify in Content → Shorts tab (direct /content/shorts URL errors; click the Shorts tab instead).

## Facebook Reels (Meta Business Suite)
- `https://business.facebook.com/latest/reels_composer?asset_id=1467826006415447`; install the same click hook (aria-label "claude-file-input"), click "Thêm video", find + file_upload upload_small.mp4 (the call may time out but still succeed — check the screenshot).
- Caption in the Mô tả box; click blank space to close hashtag suggestions. Tiếp → Tiếp. Phụ đề checkbox stays on.
- "Lên lịch": triple-click the dd/mm/yyyy textbox and type the date; hour/minute are `input[role=spinbutton]` (get their centres with JS), click hour → type "07", click minute → type "00". Timezone shown is Asia/Jakarta (= UTC+7). Click Lên lịch → Xong.

## Post-publish session (fires ~20 min after a long video goes public)
1. Studio: confirm it is public with the right thumbnail.
2. Watch page: post the pinned comment from upload.md, ⋮ → Ghim → Ghim.
3. Each of its 3 Shorts: Studio edit page → "Video có liên quan" pencil → pick the episode → Lưu (needs the episode public; must happen before Short 1 at 07:00).
4. Comments inbox (`/comments/inbox`): if there are new comments, draft replies with yt-comment and show the user; never post replies without the user's OK.
5. Short analytics note: CTR and Shorts "stayed to watch" vs Ep 1 (0.6% CTR, 0% stayed).
6. Report in 3–5 Vietnamese bullet lines. If Chrome is not connected, say so and list what is left; do not retry endlessly.

## Follow-up scheduled tasks
Create them with `create_trigger` (fresh session, requires_local_device true, run_once_at), NOT send_later, so they do not wake a long chat. Prompt = "Read docs/PLAYBOOK.md in github.com/Jtahhhhh/small-catastrophes and do the <production|post-publish> session for <episode/slot details>." After each production session create: next production (2 days later, 08:00 VN) and the post-publish task (long video time + 20 min).

## Episode log
| Ep | Long (ID, VN time) | Shorts (IDs) |
|---|---|---|
| 1 Money | BVymfAXrP1U · 22:00 29/11 | ByLEvDpa6g8, sQEomy-lpaw, oMdmJC4RoTw |
| 2 Internet | NyDQFZgpzGM · 03:00 2/12 | vK0S5XilGGs, JprCPJxJ4pI, vMYKtf0eGAw |
| 3 Trucks | -G0UstN83H4 · 03:00 4/12 | w7F59ek1miw, 0IJ0Pcx6N_I, Kp3OzR0Mk7A |
| 4 Power | ddQ-JGsQ8fg · 00:00 6/12 | za0sS-gCwv4, OlbN0ATLCwQ, cD2CpemUP4c |
| 5 Water | h8j_YzoF_W4 · 03:00 8/12 | a1o3CjPRB4k, inSRKoNSG6Q, tUFyhNvkl8g |
Topics left: phone signal gone, planes stop flying, rubbish not collected, GPS fails.
