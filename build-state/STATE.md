# Cinematic Contracting profile — build state (handoff)

Goal: rebuild the company profile PDF for سينماتك للمقاولات (CINEMATIC CO FOR BUILDING CONSTRUCTION) with the user's resent photos in his send order, then send to main for delivery on WhatsApp. Same page concept as `av-profile-reference.pdf` (his AV company profile), colors changed, black/white star logo, Arabic + English, real photos only, print + send ready, every link clickable.

## Build pipeline (workspace box)
1. `python3 gen2.py` writes `profile.html` (pages defined in the PAGES data inside gen2.py).
2. Chrome headless prints to PDF: `google-chrome --headless --print-to-pdf=profile-audio.pdf --no-margins profile.html` (check exact command at bottom of gen2.py history; output was `/downloads/cinematic-cotracting-profile.pdf`, A4 landscape).
3. Verify: render pages to PNG and view them (link annotations were checked with pdftotext/pypdf: 19 links = 14 listen buttons + 4 contact + 1 index).
4. `previous-profile.pdf` is the last delivered version (Dec 2 ~9 PM) — reuse its structure.

## Key assets
- `lockup_vertical.png` — approved standalone logo: star over "CINEMATIC CO" / "FOR BUILDING CONSTRUCTION".
- `cinematic-logo-blueprint.png` — approved standalone logo on blueprint background (1536x1024).
- `blueprint-bg3.png` — cover background (tools in corners, clean center).
- `star.png`, `lockup.png`, `lockup_tight.png` — logo parts (white star alpha from luminance).
- `office.jpg`, `p1_*..p7_*.jpg` — project photos used in previous PDF (from the Dec 1 batch).
- `photos-dec1/` — the Dec 1 photo batch as received (image-*.jpg) + video-7951a54e.mp4 in parent.
- `audio/` mp3s + `p01..p14.html` player pages + `index.html` live in repo root, hosted at https://devorawebdev18-spec.github.io/cinematic-profile-audio/ . QR codes qr01..14.png point to those player pages. Listen-button URLs already wired in gen2.py.

## Section order from his resend (Dec 2 ~9:30-9:36 PM), his captions
1. أعمال ساوند سيستم بفندق كراون بلازا الدور ١٤ (Crown Plaza hotel, floor 14 sound system) — 5 photos + 1 video.
2. برج المحطنه الدوليه بالسالمية (International Mill Tower, Salmiya) + "ضف هذه مع برج المطحنة" (construction-stage photos belong with it).
3. مسجد بمنطقة صباح الاحمد (mosque, Sabah Al-Ahmad).
4. ديوانيه بمنطقة الغحاحيل (diwaniya, Fahaheel area).
5. صالون تجميل منطقه الخيران (beauty salon, Khairan) + "دا كمان مع صالون تجميل منطقه الخيران".
6. حضانه استرو مان (Astro Man nursery).
7. محل ملابس الافنيوز / Ele Antique (clothing shop, The Avenues).
8. ديوان صباح الناصر (diwan, Sabah Al-Nasser).
9. ديوانيه اليرموك (diwaniya, Yarmouk).
Keep his photo order inside each section. He wants some photos marked تصميم (design) and some تنفيذ (execution) for the salon — "اختاري منهم كم صوره تصميم وكم صوره تنفيد".

## CRITICAL GAP
The resent photos (9:30-9:36 PM batch) never landed in the old agent's /downloads and observation media_urls are empty. Main must transfer the resent photos to the new agent as attachments (or they may arrive later). The photos-dec1 batch is the earlier send of likely the same projects — usable as fallback but verify against his resend.

## Standing caveats (already told to user)
- Project descriptions are inferred from photos; two restaurant photos were excluded (other businesses' signs); lawyer's name not printed; contact line uses cinematic.kw / 97925858 from his own ad (+965 assumed).
- User preferences: white/blue, uncluttered, large clear logo, previews before publishing; logo = black/white star (ministry-approved); real photos only; print + send ready with clickable links; star and text must sit fully on top of background art, tools at corners only.
- English name per his license image: CINEMATIC CO FOR BUILDING CONSTRUCTION. Year on cover: 2027.

## Dec 1 batch contents (mont1.jpg, mont2.jpg = contact sheets of photos-dec1/)
Sleep Hub showroom (finished + glass partitions), steel-structure warehouse construction, white office/hallway finishes, CINEMATIC HOME MEDIA WORKS logo card, license-name image, FIT-OUT & CONTRACTING ad (97925858, cinematic.kw), Floward shop (Avenues?), green-wall rooms under construction, marble/herringbone reception counters, glass facade / tower exterior (9e916c1, fe46da28 = likely Mill Tower), retail floor with track lights. Restaurant photos were excluded from the previous PDF per user. The resent 9:30 PM batch likely covers: Crown Plaza f14 sound, Mill Tower Salmiya, Sabah Al-Ahmad mosque, Fahaheel diwaniya, Khairan salon, Astro Man nursery, Ele Antique Avenues, Sabah Al-Nasser diwan, Yarmouk diwaniya.
