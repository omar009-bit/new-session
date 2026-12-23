# Niche Research Handbook (for continuing in a new chat)

Last updated: 2026-11-23

## 1. Who I am and what I want
- Based in Egypt. I make **faceless** YouTube channels. I will **not film myself or my hands**.
- My earlier AI story channel "Watch The Hands Stories" (revenge stories for older viewers) is **paused**. Its views went to zero channel-wide on Nov 19, 2026, probably because of YouTube's crackdown on mass-produced AI content. See `CHANNEL-HANDBOOK.md` for that channel.
- Goal: find a niche using the **guru's model** (from the "Andrew" testimonial transcript):
  1. Take a **proven niche** where channels already make money.
  2. Add a **new angle or twist** (a "spin-off", e.g. a female version of a male cooking channel).
  3. Sell a **digital product** (e.g. a ~$17–37 ebook or recipe book on Gumroad, ~5% conversion, generous 30-day refunds to avoid chargebacks).
  4. Have a strong "why" and consider running multiple channels later.
- Treat the guru's numbers skeptically. It is a coaching sales video.

## 2. Rules for checking a niche (MANDATORY before recommending anything)
Never call a niche or twist "open" until all of these are done:
1. **Channel search:** `youtube_search` with `type: "channel"` for the niche and its variations. Count how many channels already exist.
2. **Video search:** `youtube_search` with `type: "video"`, `upload_date: "month"` or `"year"`, and `sort_by: "views"` to see the real hits and the copies.
3. **Open the top 3–5 competitors' video lists** (`youtube_channel_videos`, `sort_by: "newest"` and `"popular"`). Check that they are active and what a **typical** video gets, not just the one big hit.
4. **Nexlev data** (`search_niche_finder_channels`): subscribers, monthly revenue, RPM, outlier score and creation date.
5. **Test the twist itself.** Search for videos that already use the twisted title. If copies exist, record their views.
6. **Compare within the same channel** when possible. If a channel made both a plain video and a twisted one, the difference shows whether the angle works (the script and voice are the same).
7. Say clearly how confident I am. Don't recommend before checking. I made this mistake several times (Canada, states, the "hands hurt" angle).

Also:
- A location swap (another state or country) is **not** a twist. A twist changes who it's for, whose perspective it's told from, or the situation.
- Avoid pure AI-avatar or AI-story formats (crackdown risk), reused footage (copyright) and health claims (policy risk).

## 3. Tool tips (Nexlev MCP)
- Big outputs are saved to files. Parse them with jq:
  - Niche finder: `jq -r '.[1].text|fromjson|.channels[]|"\(.title) | \(.stats.subscribers) | $\(.stats.monthlyRevenue|floor) | rpm \(.stats.rpm.total) | out \(.outlierScore) | \(.channelCreationDate[:10]) | vids \(.stats.totalVideos) | \(.lastUploadedVideos[:2]|map(.video_title+" ["+(.video_view_count|tostring)+"]")|join(" || "))"' FILE`
  - Latest faceless niches use different field names: `.subscribers`, `.avgMonthlyRevenue`, `.rpm`, `.daysSinceStart`, `.category`.
  - Transcripts: `jq -r '[.transcript[].text]|join(" ")' FILE`
- Useful queries:
  - Fresh breakouts: `search_niche_finder_channels` with `query: "*"`, `channelCreatedAfter` set to 45 days ago, `minOutlierScore: 3`, `channelLanguage: ["en"]`.
  - Profitable faceless styles: filter `editingStyle` (stock_footage_voiceover, 2d_animation, photo_documentary…).
- Nexlev's `lastUploadedVideos` dates can be approximate. Confirm with `youtube_channel_videos`.
- i.ytimg.com (thumbnails) is blocked from the sandbox. Ask me for screenshots if thumbnails need to be seen.
- Revenue figures are Nexlev estimates. $0 often means not monetized or unknown.

## 4. What we already checked (don't repeat; results as of Nov 23, 2026)
| Niche / idea | Verdict | Key evidence |
|---|---|---|
| Women's money after 60 | Weak | Golden Sisterhood ~$338/mo; Grace After Loss 1.2K subs; general retirement crowded; needs accuracy |
| Senior cooking for one (AI grandma clones) | Crowded but huge | Grandma Edith ~$24.7K/mo, 2.2M video, sells $17.99 recipe bundle; Ruby Dawson ~$12.7K; Ray ~$2K after 7 weeks; Senior Frank 306K video; Senior Kitchen Club 628K/437K |
| Frugal living for retirees | Medium | Frugal Evelyn ~$4.2K/mo, Senior Home Tips ~$6.7K, Forgotten Frugal America ~$4.9K |
| Life advice for women 70+ | Mostly clickbait | Joan Whitaker breakout (6.56×) but copied within 2 weeks |
| Gardening / old skills | Seasonal | Titus Freeman ~$7.9K/mo |
| "Forgotten America" nostalgia slices | Taken or weak | Lost American X network (Stores 739K, Christmas, Childhood, Dating) sells a cookbook; jobs/church/doctor slices flop; road trips saturating |
| Canadian nostalgia | ❌ Taken | ~20 channels (Forgotten Canada 15.9K subs ~$7.5K/mo, Canadian Time Capsule, Canadian Nostalgia…); most videos 500–3K views |
| British nostalgia | Leader exists | Dear Old Blighty 490K |
| "Hidden [State]" (towns locals warn about) | ❌ Taken in every state checked | Hidden Washington ~$12.3K; networks rolling out "[State] Secrets/Uncovered/Exposed/Living/Look Again", "Hello [State]"; Colorado taken (Colorado Files 103K hit, Colorado Revealed, Untold, Pulse…) |
| Senior prepping / blackout | Hot, seasonal, crowded | 3 Hours of Survival Knowledge ~$9.8K/mo; many AI-avatar clones |
| Male senior cooking | ❌ Taken | Ray, Senior Frank's Kitchen |
| Widower practical life | ❌ Flops | Vern Kessler 1–322 views |
| Depression-era + winter prepping | ❌ Taken | 105K–341K videos from several channels |
| Caregivers of aging parents | Open but low demand | Most videos <100 views; winners are real experts on camera |
| "Your Life at Every Level of [retirement]" | ❌ 10+ clones in 2 weeks | Dirt Cheap Levels 130K, Life in Levels 57K |
| "STOP Buying These X Brands (Only N Are Real)" | ❌ Copied into every country in 2–4 weeks | SA 332K, NZ 292K, Singapore 202K, Australia Food Exposed, Canada Insight; originals fading fast |
| "Hands hurt / arthritis" cooking angle | ❌ Underperforms | 7+ channels this month got 139–1,534 views; within-channel test: Senior Friendly Kitchen 85K (plain) vs 1.5K (hands ache) |

### Round 2: other niches (checked Nov 23, 2026)
| Niche / idea | Verdict | Key evidence |
|---|---|---|
| "What Really Happened to Every X Trump Put His Name On" (The Backstory, ~$41.8K/mo, created Oct 16) | ❌ Copies flop | Original 790K–826K; 7 word-for-word copies got 23–995. Only Money Chuck's twist version ("…Explained Like You're 5") got 73K |
| "Explained Like You're 5" (business/finance) | ❌ Crowded | PENNY 1.15M, Crayon Capital 622K, Explained Like You're Five, Billionaire Files, Money Chuck, Eraser Economics, WhySector, Mr Space Explainer (physics, sells Gumroad guide) |
| Immigrant food empires (The Food Map, created Dec 2025) | Taken by owner | Pakistani NYC 407K, Michigan halal 165K; other videos 1.4K–33K. Sister channel of The Human Map |
| Immigrant industries (motels, nail salons, gas stations) | ❌ Taken | The Human Map already did all of them (motels 619K, nails 140K, gas stations 108K); 10+ Patel-motel copies get 4–1K |
| Diaspora "How N [group] built a city in X" | Proven but crowded and cooling | Human Map 37.6K subs, RPM ~$3–5; newest videos only 210–2.4K. New clones: Diaspora Atlas, Diaspora Compass, America's Richest Indians, Migration Stories |
| REVERSE twist: Americans/Westerners as the migrants | ❌ Within-channel test failed | Human Map: "700,000 Americans Took Over Mexico City" 12K and "Black Americans Moving to Mexico" 408, vs 57K–943K normal |
| Mob houses still standing | ❌ Copied in 3 weeks | Original 245K; 10+ copies (Mob Listings, Faded Texas, Ohio Unfiltered…) got 40–11K |
| Ski-resort business (Slope Thesis) | Seasonal, one-hit | 367K hit; its follow-ups 14K–30K; 1 copy got 27 views |
| Casino tips for seniors | Crowded | Vivian Brooks, Tony Casino, Ray Varello (sells guide), Andre Wallace, Nick Vegas, Susan Parker; most copies 300–1.5K |
| Scratch-off / lottery "what they won't tell you" (faceless) | Possibly open, LOW confidence | C. Hayes Booth (sells ebook) "DON'T Buy a Scratch Off Until You Know These 13 Things" 120K; no faceless copies this month; existing scratch-off channels are on-camera scratchers. Only one data point. Gambling content may get limited ads |

**Round-2 lessons**
1. **Age/pity framing loses again (2nd within-channel test):** C. Hayes Booth's "Over 60 / Seniors" titles got 498–1.7K, while the same channel's plain titles got 90K–155K. Same pattern as "hands hurt" cooking. Use plain titles and let the content serve older viewers.
2. **Word-for-word copies of a breakout almost never work** (Trump products, mob houses). The one copy that won added a format twist (ELI5) and already had its own audience.
3. **Before calling a twist "open", check the breakout channel's sister channels and its own back catalog.** The owner has often tried the twist already (Food Map → Human Map; reverse-migration test).

### Round 3: Path B (senior cooking) re-check, Nov 23 2026 → ⚠️ PATH B ON HOLD
Checked every "N [cookware] Dinners for Seniors Living Alone" format for videos posted in the last month:
| Format | Copies this month | Typical newcomer views |
|---|---|---|
| Mini crock-pot | 20+ | 5–6K and falling (first wave 52–69K) |
| Sheet pan / one pan | many | SKC's own new one 2.8K; "quarter sheet pan" twist got 51 |
| Slow cooker 3-ingredient | ~20 | 63–2.5K (exact Edith-title copies 205 and 392) |
| Muffin tin, mug, foil packet, soups, air fryer, Bisquick, "under $2 a plate" | 12–18+ each | mostly 26–6K |
| Christmas dinner for one | 7+ already | 24–1,250 |
- Networks run 6–8 channels each ("Denise Texas and 6 more", Golden Years Kitchen/Seniors Kitchen Table, Nancy's 3 brands) and post several per day. The late-starter winners (Edith, Ray, Walter) began Jul–Oct; the flood since then is much bigger.
- **Trick format test FAILED:** Nancy's Kitchen Table "I Buy Apples Every Week Just for This Air Fryer Trick" 151K, but the same channel's Cabbage (2.0K) and Pork Chops (1.4K) versions flopped. The apple recipe went viral across general cooking channels too (245K, 189K), so it was a one-off.
- Nancy's channel overall: late-October videos 4K–86K, November videos 1.4K–6.5K.
- Useful dish-demand data (general YouTube, past year): pot roast 2.85M, beef stew 3.7M/793K, navy beans & ham 1M, hamburger steak 397K, stuffed peppers 353K, smothered chicken 320K, pork chop & stuffing 217K, chili mac 202K; weak: country-style ribs, unstuffed cabbage, sheet-pan breakfast, pierogies.
- **Process lesson:** run the "flooded RIGHT NOW?" check (last-month uploads, newcomer views) BEFORE proposing titles or plans. Past hits from 1–2 months ago are not evidence a newcomer can win today.
- **Decision:** don't launch the cooking channel now. Next session: wider niche search, with the flood check first.

### Round 4: wider search, Nov 23 2026 (outlier videos from the last 2 weeks, then flood check)
| Breakout format | Original | Flood check |
|---|---|---|
| Gardening "Do this in November" (blueberries 230K, figs 74K) | ❌ 10+ copies in 9 days, mostly 50–7K |
| "What happens if you pour salt on a slug" (418K) | ❌ 10+ copies in 13 days, mostly under 600 |
| "In 1929, buying the dip lost you 80%" (819K) | ❌ copies 3–845 |
| "If you were born in 1956…" (906K) | ❌ copies mostly 100–5K (Remember Back When gets some hits) |
| UK appliance/heating running costs (Quids In 211K, Zero House 114K/90K) | ❌ both channels' follow-ups got 104–6K; copies 216–807; dedicated channels exist (Quiet Watt, The Bill Saver UK, Energy Stats UK) |
**Meta-finding:** in late 2026, every breakout format is copied within 3–14 days and copies get 5–2,000 views. "Copy a proven format + twist" no longer finds openings, because a format is already flooded by the time it looks proven. Channels that win consistently (The Human Map, Money Chuck, Senior Kitchen Club early on) have their own hard-to-copy identity or style applied to many topics.
**Consistency search result (same day):** filtered 100 faceless channels created May–Sep 2026 by median views. The best rule-compliant ones both faded fast: Landmark Legal (know-your-rights; 294K/188K/111K, then 10K/8.3K/226; also claims "I'm a lawyer", which we can't copy) and Everyday With Eleanor (Christmas decor; 250K/137K/96K, then 2.2K–6.8K in the last 5 days; seasonal; fake "35 years" persona). Pattern: new channels start strong, then drop within weeks as copies arrive.
**Open question for next session:** use the user's own knowledge (path A) or test the Arabic-language market (path B, unverified). Ask the user's skills/interests and language preference first.
**Next research method:** search for CONSISTENT channels (high typical/median views over many videos, created 3–6 months ago), not one-off outlier videos; then study what makes them hard to copy.

**Main lesson:** in the faceless senior space, every new twist is copied within 3–14 days, and most copies fail. Twists aren't scarce; being first by days, or having something clones can't copy, is.

## 4b. Andrew's method (2nd transcript: Dutch twins, claim $63K/mo across 8–9 channels)
- Pick a niche where competitors earn STEADILY (not one-off outliers).
- Videos 1–15, "parasite method": stay close to ONE competitor's winning title structures (not exact titles) to learn the audience. Twins' channels started at 40–50 views and monetized after 12–15 videos.
- Then "niche up": new angles/sequels within winning patterns, using comments and analytics; test titles constantly; packaging is most important; vary thumbnails.
- Double-down rule 90/70/50 (% similarity of follow-ups to an outlier) to avoid audience fatigue.
- Do everything yourself until ~5 monetized channels, then hire a VA; run several channels to spread removal risk.
- Cautions: coaching sales video, unverifiable numbers, survivorship; twins took 2.5 years; "trust channels" may mean bought aged channels (against YouTube rules, don't); YouTube is removing faceless "slop" channels.
- **Correction to my earlier analysis:** I rejected niches because newcomers' FIRST videos got low views. Andrew's method expects that. The right test: do newcomers who keep going reach monetization? For senior cooking, yes: Ray (started Oct 3) ~$2.0K/mo, Nancy's Kitchen Table (Sep 21) ~$1.6K, Cook With Randy (Sep 26) ~$1.1K, Hazel's (Sep 20) ~$960, Cook with Walter (Oct 8) ~$900 (Nexlev estimates). Checkpoint = 20–30 videos, not 5.

## 5. Current decision: Path B, senior cooking done better
We chose: **easy cooking for seniors living alone**, using **plain proven titles**, winning through a **better script**, and selling a **recipe book**.

### Title rule
Use the proven plain formats, not pity framing:
- "10 One-Pan Dinners for Seniors Living Alone (Nothing to Scrub)" (628K)
- "10 Cheap 3-Ingredient Slow Cooker Dinners for Seniors Living Alone" (169K)
- "10 Slow Cooker Dinners With Only 3 Ingredients (Dump It In, Walk Away, Nothing to Chop)" (2.2M)
- "8 Dump and Bake Dinners for Seniors — No Chopping, No Stirring" (306K)
- "8 Loaf Pan Dinners for Two (No Big Casserole Dish)" (172K)
- Also strong: "for Seniors on a Fixed Income", "for One / for Two", "No Leftovers", "Nothing to Chop/Scrub/Flip", air fryer, sheet pan, foil packet, freezer-to-oven.

### Script rules (from comparing 2 winners with 2 losers on near-identical titles)
Winners: Senior Kitchen Club (628K), Denise (169K). Losers: Easy Senior Kitchen (480), Homegrown Harvest (293).
1. **Open with a true, specific observation** about living alone. Example: "When you live alone, the hard part of cooking was never the cooking. It is standing at the sink afterwards…" **No** invented sad neighbor story, **no** "it's not your fault".
2. **Start recipe #1 within about 30 seconds** (winners at 68–94 words; losers at 138–229).
3. **Give a reason for every step** ("because…"). Winner 1 used "because" 24 times, Loser 1 used it 3 times.
4. **Add practical extras:** substitutions ("No fresh pepper? Frozen sliced peppers"), money tips, a simple system (e.g. "one meat, one wet, one salty"), rules that prevent mistakes ("every lid lift costs 20 minutes").
5. **Calm, warm, expert tone.** Treat viewers as capable adults. No hype ("I promise to prove it"), no early subscribe begging, no history lectures.
6. Keep each recipe in the same order: what it is, why it's good, ingredients, steps with reasons, substitutions, how to serve or store for one.
7. 18–25 minutes, 8–10 recipes. Real, safe recipes with correct temperatures and times.

### Script rules UPDATE (Nov 23): Edith vs Randy vs Evelyn, same title family
Grandma Edith "10 Slow Cooker Dinners With Only 3 Ingredients (Dump It In, Walk Away, Nothing to Chop)" **2.26M**. Cook With Randy used the **exact same title and the same recipes** and got **1,214**. Evelyn Harper "12 Slow Cooker Meals Seniors Can Just Dump In and Walk Away" got **7.7K**.
- Randy followed most rules above (first recipe at 0:46, "because" ×14, safe temperatures, substitutions) and still flopped → **the rules above are necessary but NOT sufficient.**
- What Edith adds:
  a) **A narrator with a life:** "I/my/me" ×102 (Randy ×7). One short memory per recipe (mother, grandmother, granddaughter).
  b) **Open loops:** she teases #6, #3 and #1 plus a story ("why the slow cooker is on the top shelf") in the first 40 seconds, then pays them off ("here it is, the one I promised you"). **Counts DOWN 10→1.**
  c) **Cost per plate everywhere:** money mentioned ×30 ("about $9, four suppers, about $2.25 each"). This confirms the cost-per-plate idea.
  d) **"The rule for every…" tips** ("Potatoes always go on the bottom. That's the rule for every potato in every slow cooker supper").
- **Correction to rules 1 and 5:** Edith opens with emotion ("her hands won't chop an onion anymore… that was never her fault"). Emotional framing works in the opening hook; it fails in TITLES. Titles stay plain.
- **Evelyn's mistakes:** a history lecture first, "Like/Subscribe" at 0:20 and in the middle of a recipe, first recipe at 2:13, ~10-ingredient recipes under a "just dump in" title, health claims, unfamiliar international dishes.
- **Caveats:** only 3 videos and no thumbnails seen. Edith published first (timing and momentum help). Edith's own newest videos get only 5–6K, so the hit was partly luck. If a persona is used, label it as a character in the About section, and never use fake testimonials.

### Product
- A large-print recipe book (PDF plus printable cards), ~$17.99 on Gumroad, launched around video 8–10.
- A free gift (e.g. 10 recipe cards) for email signups from day one.
- 30-day refunds.

### Later test
- Once the channel runs, publish **one** "hands" angle test video (e.g. "10 Dinners With No Knife Needed") and compare its click rate in our own analytics.

### Visual and safety notes
- Avoid a pure AI-avatar format. Mix licensed real food and cooking footage with AI dish images, and use one consistent warm voice.
- Never make health claims. If a persona is used, disclose that it's a character in the About section.

## 6. Next steps
1. Choose video #1: **A** "10 Sheet Pan Dinners for Seniors Living Alone (Nothing to Scrub)" or **B** "10 Cheap 3-Ingredient Slow Cooker Dinners for Seniors Living Alone".
2. Check the channel name.
3. Write the full script using the rules in section 5.
4. Plan the thumbnail (the finished dish as the hero, short text).
5. Plan the first 10 titles (check each for saturation first).
6. Optional path A: watch for new breakouts every 2–3 days and launch twists within 48 hours.

## Round 5: Subject-swap search (2026-11-26)
Method: start from faceless channels created after Jul 15, 2026 that earn $1.5K+/mo. Swap the subject. Flood-check the swapped version (last month, sorted by views).

| Original | Swap idea | Flood check | Verdict |
|---|---|---|---|
| Chuck's Chevys (Silverado tips, fake mechanic persona) | F-150 / Tacoma / Jeep | FordScope already covers F-150 65K + Bronco 47K. 10+ copies get 129–1.7K. Toyota copies exist too. | Flooded, and the persona is fake |
| Colossal Feats (life inside the biggest X) | other giant machines | Copies get 3–1.3K, even with the same title | Flooded |
| Specimen (what's inside a spider) | other insects | Insecto, Law Enforcer, Instinctarium get 7–486 | Copies fail |
| Hank Plays Bogey (golf after 60) | pickleball after 60 | 6+ channels, 60–5.7K | Flooded |
| Jurassiko (prehistoric animals today) | modern animals/pets in prehistoric eras | Era Swap (copy) 37K–694K, Mr. Extinct 31K–151K, Spinosnack 131K–405K; Petso 191–363, Smart Part 9 | Late copies CAN work, but it's crowded and needs heavy visuals |
| SILICON ROW (30 Dumbest 1980s Gadgets 454K) | other decades/categories | In-channel swaps: other decades 53–65K, diet 38K, kitchen 32K, fast food 32K, cars 14K, fashion 2.4K. Copies: Yesterday Vault (Christmas gifts) 37K, Lost America 51K; Rewind America 54–3.5K, KobyLarry 120 | Category swap partly works; image licensing risk |
| Sleepy Fon (I [job] while you sleep; cozy-game sleep videos) | different cozy games | sleeprilich 1.6M/247K/196K/112K, MadMorph 446K, sleepyslorgs 241K, Kindly Sleepin' 39–151K, mcsleepy 105K; Sleepy Central 2.8–20K; Sleep Save 687, Sylly Sleepy 52, Sleepwave 32 | Big demand. Swap = pick a NEW game first. Not AI. Our own gameplay. |

Lessons: the subject swap works when demand is broad (prehistoric, sleep gaming). It fails for one-trick visual formats. Several winners are sister channels of established creators (Sleepy Fon = FonFon; sleeprilich/mcsleepy link to main channels).

### Round 5b: Deep check on prehistoric survival (2026-11-26). VERDICT: FLOODED
Copy chain: Fossil (created Feb 2026, ~$42K/mo; How Long You'd Last in Every Prehistoric Era 13M on Aug 26) → Spinosnack (611K subs; T.Rex Survive Every Era 405K) → Jurassiko (Oct) → Era Swap + Mr. Extinct (both started Nov 12) → flood.
- Early copiers won: Era Swap 694K/533K/355K/243K; Mr. Extinct Sperm Whale 409K, Grizzly 151K; Outlast History dog 932K.
- Past 7 days: 15+ new channels posted "How long would you survive in every prehistoric era" and got 4–852 views (Fathomyst, VORUNTH, Eonari, Drimbo, ANTHRAVA, Fossiq, Rykelon, Glasher Light, Epoch, Apex Theory, Chrono Castaway...).
- Dog swap (last month): 15+ copies got 1–795 views (Kinda Doomed 91, Scriblore 243, Apexology 795, Paleo Lab 109...).
- Decay: Fossil's newest gets 75K (earlier ones 2–4M). Mr. Extinct went 409K → 151K → 31K → 8.5K. Jurassiko's newest gets 1.3K and 5.4K.
- Language swap: MUNDO FOSIL (Spanish, created Oct 17) gets 353K–424K but its RPM is 0.83 (~$1.9K/mo).
Lesson: the window was roughly Aug 26 – Nov 12. Anyone entering after the copy flood starts gets under 1K. Same pattern as the earlier meta-finding.

### Round 5c: Quality re-check (user challenge: "the failures are low-quality or unfocused channels")
- Outlast History (3 videos, started Oct 29, "(NO AI)" in titles): Dog 931K, Gorilla 231K. Its off-format jungle video got 225. AI-judged quality 9/10: human comedic voiceover, real dog stock footage + 3D maps, cuts every 1–4s, tier-list graphics. → A late, high-quality entrant CAN win.
- Chrono Castaway (focused, 31 videos since Oct 29, ~daily, all prehistoric survival, ~16 min each): 22–1.7K, 28 subs. AI-judged quality 8/10: human-sounding voice, fast cuts, tier lists, mixes stock + AI images. → Focus plus decent quality was NOT enough.
- Apexology (focused, 10 videos): 34–5.6K. Eonari (focused, "cinematic"): 5–1.4K.
Revised verdict: the user was partly right. The niche isn't closed to everyone, but the bar is very high (Outlast-level script and editing, ideally "NO AI"). Average or "good" copies stall. Confidence that WE could win: low–medium.
- CORRECTION (strict re-watch): Chrono Castaway uses an AI text-to-speech voice (not human) and generic AI images. Strict quality score 5/10. It is NOT valid evidence that good channels fail; drop it as a counterexample. Apexology and Eonari have not been quality-checked, so they are not evidence either. Remaining evidence: high-quality late entrants (Outlast History, Era Swap) won. Confidence upgraded to MEDIUM for an Outlast-level channel.
- Process lesson: the first quality check was lenient. When judging quality, ask strict comparative questions (voice type, image source, a score against top channels).
