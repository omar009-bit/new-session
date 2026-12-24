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
- **User rules (Dec 21, 2026), these override older notes in this file:**
  - **English channels only.** No Spanish (or other low-paying language) channels as leads; they don't pay well.
  - **Don't suggest switching to an Arabic version.** Older "Arabic version / remake in Arabic" ideas in Rounds 6–19 are dropped. No Arabic checks needed.
  - **Use real numbers from the channel page, not Nexlev's niche-finder summary.** Before ranking a channel, open it with `youtube_channel_videos` and count its actual videos and the median of its actual view counts. Round 19 showed the summary can be badly wrong (Britain's Wallet: Nexlev said 21 videos / 70K median, the channel had 6 videos / ~3.5K median, one 445K hit).
  - A channel with **one hit and a low median is "one hit", not a lead.** Say so plainly.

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

## Round 6: "Remake old on-camera hits in the faceless style" (2026-11-27)
Method: find profitable niches where on-camera / old-style channels earn the money, take their old evergreen hits, remake faceless. Test = on-camera revenue vs faceless revenue per topic (Nexlev niche finder, 40 channels per topic, split by isFaceless), then flood-check the remake topics (last month, sorted by views).

| Topic | On-camera $/mo | Faceless $/mo | Faceless created 2025+ | RPM | Verdict |
|---|---|---|---|---|---|
| Golf | 261K | 37K | 14 (small) | 7–11 | On-camera money is entertainment (playing rounds), not remakeable; senior golf already flooded (Round 5) |
| Sailing / boats | 123K | 50K | 9 | 7–11 | ❌ Flooded in the last 4 weeks (see below) |
| Homesteading | 93K | 52K | 8 (mostly AI avatars) | 7–10 | Not flood-checked yet |
| Photography | 86K | 49K | 4 | 2–4 | Low RPM; fewest faceless entrants; not flood-checked |
| Fishing | 174K | 124K | 8 | 3–5 | Low RPM |
| Whiskey | 93K | 65K | 19 | 5–10 | Crowded |
| Music lessons | 31K | 36K | 1 | 2–5 | Low RPM, needs demonstration |
| Car buying, aviation, real estate, woodworking, RV, antiques, watches, horses | — | faceless already earns MORE | 7–22 each | — | ❌ Already remade |

Sailing flood check:
- Practical Sailor (on-camera, 91K subs, ~$10K/mo) = ideal "old hits" source: Great Loop basics 353K, 5 reasons NOT to live on a sailboat 319K, VHF radio 215K, best beginner sailboats 168K, catamaran pros/cons 153K.
- But "best sailboats for beginners", last month: 7+ new faceless channels (Sailing Intelligence, BOAT REALITY, Sailboat Truth, The Sailing Brief, Boats Uncovered, Bluewater Sailing, Wade Jones) got 18–3.7K.
- Great Loop: "5 Boats Dominate the Great Loop" copied by 3+ channels (Boats Empire 3K, Boat Mentor 996, Boat Hunter 93K original).
- Legacy Boats + Heel & Hull = ONE network (identical title templates, same upload days): "China's $X Could Destroy a $Y Empire", "[Brand]'s 2027 Lineup Is INSANE", "Inside the Factory Producing [Brand]'s…", "X Brands ROBBING You Blind". Results range 278–189K. The same templates appear in car channels → networks apply one formula to every niche.
- Faceless winners that hold up: Everyday Sailing (since 2023, 9–25K, sells "The Bluewater Buyer's Manual" ebook), Boat Hunter (25–93K).

**Round-6 lesson:** "remake old on-camera content faceless" is not a hidden method in late 2026; it is THE standard faceless playbook, and networks run it across every niche with templates. In 14 of 16 niches checked, faceless remakers already exist; the remaining gaps are either entertainment (can't remake) or low RPM. The late winners (Everyday Sailing, Boat Hunter) started early and/or sell a product.
**Next ideas:** (1) flood-check homesteading and photography explainers (only unchecked gaps); (2) look for on-camera niches that are too specialised/technical for template networks (requires real knowledge to script — harder to clone); (3) the Arabic-language market (still unverified).

### Round 6b: Re-check after user challenge ("are the flooders low quality / off-topic?") — 2026-11-27
**Correction 1: "faceless already earns more" was partly WRONG (off-topic channels counted).**
- Horses: the faceless channels counted are motorcycles (Lone Rider Tips), RDR2 game (Aqhat), MotoGP (Life at Lean), trains (Rider Auto), turtle rescues (7M), King's Guard clips. Real horse-care/riding faceless barely seen (only Hoofed = Secretariat racing history). → NOT remade; UNVERIFIED gap.
- Real estate investing/landlords: counted channels are Social Security (Tom - Lazy Investor), cheap land (Mr LandHunter), mansion tours, Thai homes, house-tour shorts. → NOT remade; UNVERIFIED gap.
- Woodworking: "faceless" = real hands in a real workshop (user won't film hands) or AI "60-year-old carpenter" stories. Not the same method.
- Aviation: faceless winners are crash analysis (Pilot Debrief, Flying for Money), a different sub-genre from on-camera pilot explainers.
- On-topic and real: antiques (heavy reused Antiques Roadshow footage = copyright risk), watches, RV, car tips.

**Correction 2: sailing "flooded" verdict was too strong.** Strict audit (first 2 min, same questions):
| Video | Channel (joined, subs, videos) | Views | Voice | Visuals | Score |
|---|---|---|---|---|---|
| 7 Sailboats Beginners Can Actually Handle… (lBeORJJTekw) | Sailing Intelligence (Sep 16 2026, 111, 25) | 644 | AI 7/10 | real boats + stock | 7 |
| 10 Best Sailboats Under $10,000… (jKC5-Ji-KKE) | BOAT REALITY (Sep 30 2026, 97, 34) | 1.1K | AI 8/10 | real boats, prices | 8 |
| 7 Small Sailboats That Are Easier to Own… (IsM-ue3GuTc) | The Sailing Brief (Oct 7 2026, 24, 18) | 388 | AI 6/10 | real boats + stock | 6 |
| Top 7 Center Cockpit Sailboats… (U2L7KdifIMA) | Everyday Sailing (2023, 28.6K) | 25K | HUMAN 9/10 | real boats, specs, prices | 8.5 |
| 15 Pilothouse Sailboats Built to CROSS OCEANS (fFFASoZo0IY) | Bluewater Ready (May 13 2026, 468, 22) | 45K | HUMAN 9/10 | real boats, story hook (named owners) | 8 |
- Flops are NOT junk (6–8/10, real boat footage), but they are 7–10 weeks old with 18–34 videos — low views are EXPECTED at that stage (Andrew's method). So they prove "competition is arriving", not "a decent newcomer can't win".
- Difference between winners and flops in this sample: human voice (both winners) vs AI voice (all 3 flops); story hook with named real people (Bluewater Ready). Sample = 5 videos → low confidence.
- Revised verdict: sailing/boat buying = CROWDED, NOT CLOSED. A human-voiced, story-led channel can still enter (Bluewater Ready did it in May 2026). Confidence: low–medium.
**Process lesson (repeat of 5c):** "flooded" must be backed by (a) on-topic check of every counted channel, (b) strict quality audit, (c) channel age — new channels with low views are not proof of a closed niche.

### Round 6c: Outlier scan (video_lab_idea_engine, outlier ≥3, ≥20K views, uploaded since Nov 2025) — 2026-11-27
Note: Nexlev's "faceless" flag on videos is unreliable (e.g. Sailing Spirit is flagged on-camera but has a fair-use disclaimer). Verify before trusting.
**Sailing — small channels ARE still breaking out (evidence against "closed"):**
- Heritage Sailing (518 subs) "Why People Have STOPPED Buying Sailboats" 84K x248 https://www.youtube.com/watch?v=A5Bx5YGNROA
- Sea Room (590 subs) "10 Compact Sailboats You Can Comfortably Live On" 21K x79 https://www.youtube.com/watch?v=itWhUZa0cWo
- Northbound Yachts (600 subs) "5 Bluewater Sailboats That Cost Almost Nothing to Keep (Retirement)" 25K x22 https://www.youtube.com/watch?v=MS8ZwZWCx8g
- The Sailing Guide (1K subs, 3 wks ago) "Why Nobody Wants Heavy Bluewater Sailboats Anymore" 32K x23 https://www.youtube.com/watch?v=NnTLksm62HA
- Sailboats Worth Buying (3K subs) "5 Best-Built Sailboats Ever Made" 129K https://www.youtube.com/watch?v=HgYZ8t407E8
- Ray Harlow (faceless, 19.5K) "Why 90% of Sailboats Can't Actually Cross an Ocean" 550K https://www.youtube.com/watch?v=Nl6v7f3bxLM  — Legacy Boats' copy for center consoles got 840.
- Sailing Spirit "Why So Many Sailboats Are Found Abandoned in the Pacific" 1M x145 https://www.youtube.com/watch?v=T3m3SOyE7JE
- Pattern: "WHY …" truth/mystery explainers out-perform plain listicles.
**Real estate — CORRECTION: faceless remakes DO exist and win:** WealthLens "How To Buy Rental Properties With No Money Down" 4.5M https://www.youtube.com/watch?v=axOoUzqzJOI ; Ned Talks Business "The Economics of Owning a Rental Property Empire" 92K https://www.youtube.com/watch?v=qV5vFmMhTPA ; faceless landlord-tenant court channels (Court Watchers 1.7M https://www.youtube.com/watch?v=DNF5PFz35Jc , Legal Case 627K https://www.youtube.com/watch?v=VHEISW1sO5U). On-camera remake sources: Casey Franchini "11 Tenant Scams Landlords Never See Coming" 198K x69 https://www.youtube.com/watch?v=I4Jt5bwu_bY ; Andrew Holmes "How a Tenant Fight Cost This Landlord $60,000" 153K x40 https://www.youtube.com/watch?v=IQUaPAGGnZg ; BiggerPockets "Real Estate Investing Rules (2%, 50%, 70%)" 1.2M https://www.youtube.com/watch?v=2GUe5Y41sbU
**Horses:** biggest recent outliers are AI Western FICTION stories (Wild West Whispers 216K x1756, Saddle Hollow Stories 123K, Frontier Night Tales 129K) = AI-story crackdown risk. Real-knowledge outliers are on-camera (90sBarnRat deworming 46K x279, Equine Vet Life 77K). Faceless horse-racing history works: Hoofed (Secretariat 384K), Gallop Vault (1.3K subs, 48K x202). Old on-camera hits mostly need real footage (births, shows) → hard to remake.

### Round 6d: WealthLens check (user suggestion: remake its videos with AI avatar + stock) — 2026-11-27
Channel https://www.youtube.com/@WealthLens-h2m (joined Aug 13 2025, 34 videos, 10.4K subs, 32.4M views).
Red flags that the views are PAID (Google Ads promotion), not organic demand:
- 32.4M views but only 10.4K subs = ~3,100 views per sub (organic channels are usually ~100–300).
- Likes/ratings DISABLED on the videos (allowRatings=false, likeCount 0); description = title only; no tags; no captions.
- The 6.5M and 4.5M videos were uploaded 20 seconds apart (2025-09-26 07:26:02 and 07:26:22).
- Views fall in a smooth line from the oldest upload to the newest: 6.5M, 4.5M, 3.7M, 3.1M, 2.8M ... then 2.2K, 275, 30 (May 2026). Uploads stopped 6 months ago. Organic channels are never that smooth.
- Has an external site (wealthlens.com) → likely a business funnel buying views.
Verdict: NOT evidence of organic demand; do not copy. Also: AI avatar = crackdown risk; finance/tax advice = YMYL (accuracy + policy risk).
Lesson: before using any channel as proof, check views-per-subscriber, whether likes/comments are disabled, upload timestamps, and whether views decline in a perfectly smooth line (signs of paid ads).

## Round 7: Consistency search (2026-12-18)
Method: Nexlev faceless channels created Jun–Oct 2026, ≥$800–1.5K/mo, ranked by MEDIAN of last 5 videos (not best video). Then removed AI avatar / AI drama / reused-footage channels (handbook rules) and flood-checked the rest (last month, sorted by views).
Consistent but excluded by our rules: Hana Yoshida, Steve Cooper Dogs, Ray Dutton's Garage, Earl Jackson, Ruby Dawson, Wes Tucker Prepping, Vivian Sinclair (all AI avatar); Ruby Rose Stories, BerryCider, Beyond The Silence, My CEO Romance (AI drama); Nino, Drollery, RawCam Files, Bodycam Spike (reused footage).
| Format (leader) | Leader data | Flood check | Verdict |
|---|---|---|---|
| Power-grid / home-electricity explainers (Kilowatt Nation, created Sep 2026, human voice, stock) https://www.youtube.com/@KilowattNation | 410K, 234K, 130K hits; most videos 1K–50K; $3.5K/mo, RPM 6.15 | The Grid Teacher (joined Nov 11 2026, 27 videos) already 118K/98K; Mr. Voltage 300–545; Strange History of Normal 1.4K; Inside Renovation 2 | Competition arriving; a strong late entrant still won in Nov. Needs real technical accuracy (moat). MEDIUM, window closing |
| "The Real Reason X Never Invaded Y" (State Dossiers) | 1.4M, 759K, 221K | 15+ channels this month; winners Quiet Frontiers 89K–196K, The Almost Atlas 103K–138K (30-min docs); many copies 1–300 | ❌ Flooded |
| "Divers swear giant catfish under [dam]" (The Sealed Record) | 285K, 130K, 117K, 14K | Copies: The Water Files 69K, James Deep Water 5K, TailWater America 1.1K, others 362–614 | Owner still wins; copies mostly fail. ❌ for us |
| Megaprojects failing (Vertical Truth) | 1M, 915K, 77K | The B1M 2.8M dominant; Mega Tech Builds 155K; many copies 1–222 | ❌ Crowded |
Lesson: same pattern again — even "consistent" formats get 3–15 copies within 4–8 weeks. Only technical/knowledge-heavy formats (grid explainers) show a late entrant winning.
Still open question for the user: skills/interests and language (Arabic market unverified).

## 4c. Andrew's 3rd video (student "Ranga/Goat", studied 2026-12-18)
Claims (unverified, coaching sales video): started Dec 2025; $45K/mo by ~Feb; $273K revenue in June 2026 (~95% margin); ~50/50 AdSense vs ebook. Main persona "Elias Yoder" (AI avatar Amish man) → Amish Survival / Amish Cooking / Amish Gardening + "wife Esther" via YouTube collab feature; Amish gardening watermelon video ~4M; RPM ~$10; one Gumroad ebook ~$140K in 30 days (~3K buyers, mostly US/Canada boomers). Team of 3–5 "channel managers" + AI video tool (Vid Rush).
Useful, compatible with our rules:
1. "Topic transfer": find topics proven by ON-CAMERA videos (e.g. "Amish explained" 9M) and repackage. = our Round 6 method; Andrew confirms it's his core ideation.
2. Educational/advice content sells products; discovery/story content converts much worse (relies on AdSense only).
3. Older audiences buy (ebook ≈ AdSense income). Native/plain thumbnails for boomers; "you are not your audience".
4. Soft in-video plug ("I put it all in a book at [site]. That is all.") instead of hard sell.
5. Treat channels as tests; post consistently; expect nothing → nothing → breakout; use the collab feature to link sister channels; one tool/platform, small team.
6. Look for niche ideas on Facebook and ClickBank (products already selling), not only YouTube.
Red flags / do NOT copy:
- Fake human persona (AI avatar presented as a real Amish man) to elderly viewers ("they don't care if it's AI") = deception + YouTube synthetic-content disclosure / inauthentic-content risk (our own AI channel died Nov 19).
- Refunding 1-star buyers so the review disappears = hides real ratings (misleading). Our rule stays: generous refunds, but don't game reviews.
- Selling buyers' emails to "lead agencies" = privacy-law / platform-terms risk. Never.
- Near-identical title copying of a real creator ("some might say identical").
- "Trust score channels" may mean bought/aged channels (against YouTube rules).
Flood check (2026-12-18, "the Amish way", last month): FLOODED. Amish Home Tricks 204K, Ruth Troyer 136K/97K then 12K/2.3K, Amish Insider 101K/72K, Hidden Homestead 8.8K–19K, Samuel Beiler's Amish Workshop 2.7K–6.4K, Eli Yoder Secrets 5K, Amish Roots 4K; plus Amish Frugal Life, Amish Insight, Rebecca The Amish, Hannah The Amish Girl… almost all sell a book. The student's own channels (Amish Survival/Cooking/Gardening, "Hi, I'm Elias Yoder") are visible.
Lesson: the model (topic transfer + boomer education + own ebook) is consistent with Path B; the specific Amish-persona niche is closed, and the persona tactic breaks our rules.

## Round 8: "Copy the recipe, not the niche" (2026-12-18)
Recipe = on-camera-proven topic + practical how-to + audience that buys guides/gear + few faceless remakes + honest narrator + own digital guide.
Screened 8 hobby niches (beekeeping, sourdough, aquarium, houseplants, foraging, canning, radio, backyard chickens). Canning/pantry = flooded with AI avatars (Tried & True, Bertha's House Hacks, Uncle Kenji…). Three signals flood-checked (YouTube, last month, by views):
| Niche | Faceless leader | Competition | Verdict |
|---|---|---|---|
| Beekeeping | Traditional Beekeeping (Mar 2026, ~9.6K subs, RPM ~$9) https://www.youtube.com/@TraditionalBeekeeping — hits 148K, 64K "Stop Buying Mite Treatments", 31K, 18K; most videos 0.5–2K | Last-month search = ON-CAMERA beekeepers only (David Burns 6–23K, Bob Binnie 14–21K, BeeFit 10–61K, Just Alex 150K, SuburbanBiology 394K). No other faceless channel found | ✅ MOST OPEN. Seasonal (spring peak) → start now. Needs accuracy. Product: beginner guide / seasonal hive calendar |
| CB / shortwave / emergency radio | Honest Dial (Oct 2026) https://www.youtube.com/@HonestDial — 320K, 195K, 134K; most 1–24K; ALREADY SELLS "Vintage Radio Owner's Handbook" on Gumroad (= the recipe) | Frecuencia Honesta (Spanish twin, same 3-handbook offer) 230K in 11 days; Silent Key 22K; The Vintage Bench 18K; Pick Genius 17K | MEDIUM: 1 leader + 3–4 entrants. Spanish twin = language swap of a working recipe WORKS |
| Vintage hi-fi | (HIFI Heaven or Hell) | On-camera dominant (cheapaudioman 366K, Skylabs 117K/189K, AH-Fix-It 97K). Faceless copies mostly fail: Dale Whitman 163–2.4K, Gadget Avenue 308, True Gadget 1K, Audio Uncovered 888; exceptions Audio Legends 49K, The Hi-Fi Lie 52K | ❌ Copies failing |
Notes: Traditional Beekeeping's "The 1853 ___ Trick" title template is repeatable but its own newest videos get 36–7K; its winners are plain problem titles ("Stop Wrapping Your Hive. Insulate This Instead" 31K, "Stop Buying Mite Treatments. Do This Instead" 64K).
Language-swap evidence: Honest Dial → Frecuencia Honesta (Spanish) got 230K. Supports testing a language market (Arabic still unverified; RPM lower).

### Round 8b: Beekeeping deep dive (2026-12-18)
**Leader audit — Traditional Beekeeping** (https://www.youtube.com/@TraditionalBeekeeping, joined Mar 2026, 31 videos, 9.6K subs, ~$1.6K/mo, RPM ~$9):
- "Stop Buying Mite Treatments" (HsKGc_TdUAY): AI voice 8.5/10, narrator speaks as an experienced "I"; licensed bee/lab footage + AI illustrations/diagrams; cites a June 2025 USDA amitraz-resistance study; warns "doing nothing kills a hive"; production 9/10. Sells an ebook ("The Traditional Beekeeper's Book of Tactics", 53 pages) via channel membership.
- Best videos: 1948 Varroa 149K, Mite treatments 64K, Amish hive trick 56K, 1923 Queen 53K, Wrapping 31K, Insulated wrong part 25K. Most others 1–8K. Spring (Mar–Apr uploads) did best.
**Supply check:** no other active faceless beekeeping channel found (faceless video search = noise; "Beekeeping 101" = 2 videos; beekeepinghub = on-camera, 7–110 views). Market = on-camera beekeepers (David Burns, Bob Binnie, BeeFit, Frederick Dunn, Beekeeping Made Simple, Just Alex).
**Proven on-camera topics (topic transfer):** queen rejection 19M (BARNYARD BEES); how to start beekeeping 2.2M (David Burns), 1.1M (Beekeeping Made Simple), 905K; rookie mistakes 1.3M, 993K; yellow jackets/hornets vs bees 2.3M, 1.1M; Africanized bees 849K; how to harvest honey 845K; Flow Hive vs Langstroth 813K; how to read a frame 641K; abandoned hives 557K; swarm catching 537K/518K; beginner equipment 539K.
**Plan:** beginner-focused, plain problem titles (not the leader's "1853 trick" template), month-by-month series, human or best-quality voice, licensed bee footage + clear diagrams, accuracy from university extension / Honey Bee Health Coalition sources. Product: first-year beekeeping calendar + checklists + mite-count log (~$15–25), plus gear affiliate links. Launch Jan → 20–30 videos before spring.
**Ceiling (honest):** leader ≈ $1.6K/mo AdSense after 9 months; smaller audience than mass niches; one faceless data point → confidence MEDIUM.

---

## Round 8c — Correction: beekeeping is NOT a one-faceless-channel niche (2026-12-18)

**What went wrong in 8b:** I said Traditional Beekeeping was the only faceless beekeeping channel. That rested on a single faceless search that returned unrelated videos, one channel search, and Nexlev's database, which lists only Traditional Beekeeping. Its other results were Bee Swarm Simulator gaming and similar off-topic channels. Exact-word searches ("beekeepers", "varroa", "hive") and direct YouTube searches turned up more.

### Faceless English beekeeping channels found (all checked by looking at their videos)
| Channel | Started | Subs | Best videos | Angle |
|---|---|---|---|---|
| Traditional Beekeeping https://www.youtube.com/@TraditionalBeekeeping | Mar 2026 | 9.5K | 149K, 64K, 30K ([Stop Wrapping Your Hive](https://www.youtube.com/watch?v=l9ERgKRnE_c), 10 days old) | "1800s forgotten trick" |
| Old World Beekeeping https://www.youtube.com/@OldWorldBeekeeping | Apr 2026 | 3.1K | [78K in 7 days](https://www.youtube.com/watch?v=CjsQpE61LOA), [21K](https://www.youtube.com/watch?v=ZQ-PE4CqKfI), [20K](https://www.youtube.com/watch?v=5kfWr6xAz0k), [15K](https://www.youtube.com/watch?v=7m4sgU-LUNc) | Same "old method" angle; was dormant Jun–Dec, revived in Dec with "Stop X. This Y does Z" titles. The 149K video is credited as a collab with Traditional Beekeeping, so it is likely the same owner |
| Old Beekeeper Secrets https://www.youtube.com/@OldBeekeeperSecrets | Feb 2026 | 4.0K | [29K](https://www.youtube.com/watch?v=cX4h2Ymbeao), [21K](https://www.youtube.com/watch?v=ItaoVgvnIJY); most others 2–7K; 148 videos | Same "old secret" angle, high volume |
| Mae Holloway https://www.youtube.com/channel/UC899RDzz0_nzEaWrhNSOOZA | 2026 (exact date not checked) | not checked | [57K entrance signals](https://www.youtube.com/watch?v=K13WTc1oecc), [17K harvest without extractor](https://www.youtube.com/watch?v=ubLDNcSrdW4), [17K 3 beehives tested](https://www.youtube.com/watch?v=71NawKKavOs), [10K June calendar](https://www.youtube.com/watch?v=_OyE13lhhLA) | **Plain practical / beginner** titles with a "20-year beekeeper" persona |
| The Old Yankee Apiary https://www.youtube.com/@TheOldYankeeApiary | 2026 | 211 | [8K](https://www.youtube.com/watch?v=eHrTRfqNhAU); most under 500 | Fake 74-year-old Vermont beekeeper persona; failing |
| Dale's Hive (@DalesHive) | 2026 | ~5.6K | Had 58K and 54K with "1 Cup Ends Varroa Forever — Treatment Companies Buried It" | **Channel no longer exists** (deleted or terminated) |

Also seen: a third name in the credits ("Traditional Beekeeping and Historical Beekeeping") and faceless channels in other languages: Russian ПчелоОбзор ([17K in 7 days](https://www.youtube.com/watch?v=kl9H1CQIEQQ)), Мария Ковалевская, Деревня в сердце (12.5K), and an Arabic beginner channel. Not beekeeping: Elam Zook (Amish homestead, one bee video), The Weedy Garden (on-camera permaculture).

### What this changes
1. **The "old-timer / 1800s forgotten trick" angle is crowded.** At least 4 faceless channels use it, all started Feb–Apr 2026, all have 3–10K subs, and most videos get 1–7K views. A 5th copy is a bad bet.
2. **Dale's Hive is gone.** Its biggest videos made false-cure claims ("ends varroa forever", "companies buried it"). Lesson: no miracle-cure titles, even for bees.
3. **The plain practical angle has one real player (Mae Holloway).** Its titles are normal how-to topics, and they are its best performers (57K, 17K, 17K). That supports the plain, beginner-first plan from 8b, but this is no longer an empty lane.
4. **The niche is real and young.** Six-plus faceless channels have appeared in 10 months, and none has passed 10K subs. Supply is rising fast. If you go, go soon, and go plain and practical, not "old secrets".
5. **Confidence is cut from medium to medium-low.** Stay in only with a clearly different angle, e.g. a strict first-year beginner series plus a calendar product, or a language with fewer channels.

### Rule added
"Only one faceless channel" needs at least: (a) exact-word faceless searches on 3+ niche terms, (b) YouTube video searches (month and year) on 3+ terms, and (c) a check of each unknown channel name in results. Nexlev's channel database misses most new channels.

### Round 8d: Topic transfer test for beekeeping: footage vs information (2026-12-18)
Mae Holloway (faceless) already remade most of the big on-camera beekeeping hits. The results:
| Topic | On-camera original | Faceless remake (Mae Holloway) |
|---|---|---|
| Queen problems | 19M | [Is My Queen Failing?](https://www.youtube.com/watch?v=WwEaT76W2u0) 1.9K |
| Yellow jackets attacking hive | 2.3M | [Yellow Jackets Are Attacking Your Hive](https://www.youtube.com/watch?v=OZQiz0nz6x0) 2.2K |
| Beginner / rookie mistakes | 1.3M, 993K | [What Nobody Tells Beginners](https://www.youtube.com/watch?v=y3dlQrAai6g) 1K |
| Hive comparison (Flow vs Langstroth) | 813K | [I Tested 3 Beehives](https://www.youtube.com/watch?v=71NawKKavOs) 17K |
| Reading a frame | 641K | [7 Hidden Frame Signals](https://www.youtube.com/watch?v=oe4gn-TTmYs) 7.8K |
| Swarms | 537K | [How To Catch a Swarm](https://www.youtube.com/watch?v=H9QKZ5jUKKk) 833 |
The remakes got about 0.01–2% of the originals. Not a fair one-to-one comparison (originals are years old, from big channels), but the gap is too big to explain that way.
**Why:** those hits were watched for REAL FOOTAGE (bees attacking a queen, a live swarm, a hornet fight), not for information. Stock footage and narration can't replace that.
**Verdict:** don't build a beekeeping channel by remaking the big on-camera hits.
**New rule for topic transfer:** before remaking, ask whether the original's views came from its FOOTAGE (live action, real events, hands-on) or from its INFORMATION (explanation, opinion, numbers). Only remake information-driven hits.

## Round 9: Footage vs information check across all Round 6 niches (2026-12-18)
Same test as 8d: for each niche, are the big on-camera hits watched for FOOTAGE (can't copy) or INFORMATION (can copy)? And has a faceless channel already proved the remake works?

### Summary table
| Niche | Big hits are… | Faceless proof it transfers | Verdict |
|---|---|---|---|
| **Homesteading** | Mixed: farm tours = footage; "how much land / which animals / layout" = info | **Strong.** Homestead Sprout | ✅ PASS (best find) |
| **Car buying / dealers** | Info (tricks, which cars to avoid, market) | **Strong.** SUV Geek, Behind The Car, Autotrends | ✅ PASS, but crowded |
| **RV life** | Mixed: "mistakes / hidden truths / laws" = info; travel vlogs = footage | **Strong.** Rollin With Rver, Cartor Raay | ✅ PASS for info + "crisis" angle |
| **Sailing** (Round 6) | Info (Practical Sailor gear/how-to) | Yes. Ray Harlow 550K, Everyday Sailing | ✅ PASS (already known) |
| **Whiskey / bourbon** | Info for buying guides; factory tours = reused footage | Medium. USA Whiskey Verdict | ⚠️ PASS only for buying guides |
| **Watches** | Info (alternatives lists) | Weak. Top channel The Watch Bros is on camera | ⚠️ Unproven |
| **Aviation** | Explainers = info; but faceless winners are crash analysis + reused military footage | Crash analysis only (Pilot Debrief) | ⚠️ Only crash analysis works |
| **Photography** | Lessons need real camera/photo demos | None. Faceless "photography" winners are a different niche (old/historic photos) | ❌ FAIL for lessons |
| **Fishing** | Footage (catching the fish) | None. Faceless "fish" winners are cooking/aquarium/village footage | ❌ FAIL |
| **Beekeeping** (8d) | Footage | Remakes got 0.01–2% | ❌ FAIL |

### Evidence, niche by niche

**1. Homesteading: PASS, the strongest result of this round**
- On-camera hits: [How to Start a Small Farm](https://www.youtube.com/watch?v=heTxEsrPVdQ) 2.7M (No-Till Growers); [So You Want To Start A Homestead?](https://www.youtube.com/watch?v=WEeICYjlfUQ) 150K; [The Big Lie of Modern Homesteading](https://www.youtube.com/watch?v=6CrpwE0Yq9g) 1.3M. Footage-driven ones that CAN'T be copied: [How we store ONE year's worth of food](https://www.youtube.com/watch?v=Bn5NvhoU_Dk) 3.6M, [Raw land to homestead in 1 year](https://www.youtube.com/watch?v=AvQXgpWGP9w) 1.8M, Cottage and Company's [1 Acre Homestead documentary](https://www.youtube.com/watch?v=cT6O-4zbP6E) 2.8M (real filmmakers on location, so not copyable).
- **Faceless proof: [Homestead Sprout](https://www.youtube.com/@HomesteadSprout).** Started 13 Mar 2026, 65K subs, 5.5M views, 193 videos in 9 months. **Sells a Gumroad guide + Amazon books**, the exact business model you want.
  - [1 Acre Homestead: FREE Food All Year With This Layout](https://www.youtube.com/watch?v=gXeQYMUTwTs) 844K
  - [This CHICKEN Lays 365 EGGS Per Year…](https://www.youtube.com/watch?v=wr7vOKASRW4) 677K
  - [9 Animals That Turn Half Acre Into a Self Sustaining Farm](https://www.youtube.com/watch?v=608yOUx3Emk) 449K
  - [This DUCK Isn't a Duck…](https://www.youtube.com/watch?v=oyqZEkls9yQ) 422K
  - [7 BEST Animals Amish Raise on 1/2 Acre](https://www.youtube.com/watch?v=OocrpnhQODU) 323K
  - [The Most PROFITABLE Way to Design a 1-Acre Farm](https://www.youtube.com/watch?v=gg8vrPGv6kA) 173K
  - The newest uploads still get 30–115K, so it's still working in Dec 2026.
- Also: No Longer Here, [13 Animals That Turn Just 1/2 Acre Into a Self-Sufficient Homestead](https://www.youtube.com/watch?v=pFukfpksNfA) 138K (from earlier search, 245K subs).
- **Why it transfers:** the viewer wants a PLAN (layout, which animals, numbers), not to watch someone work. Diagrams + stock farm footage + narration deliver that fully.
- **Warning:** some Homestead Sprout titles use the "they hid it / why did America forget" angle and "$0 feed bill forever" claims. Same risk as Dale's Hive. Copy the plan/layout/numbers videos, not the "hidden secret" ones.
- **Not yet done:** flood check (how many Homestead Sprout copies exist). Do this before deciding.

**2. Car buying / dealers: PASS, but crowded**
- On-camera: Chevy Dude [Questions to NEVER answer on a car lot](https://www.youtube.com/watch?v=uekUCRIBSa8) 4.8M.
- Faceless: the SUV geek (477K subs) [What Happens to NEW Cars That Never Sell?](https://www.youtube.com/watch?v=6k8fHR0DVXI) 6.8M, [Car Models Dealers Can't Sell](https://www.youtube.com/watch?v=eNiCMSQZc5Y) 3.7M; Behind The Car (54K subs) [7 HIDDEN Car Key Features](https://www.youtube.com/watch?v=oe_bGvNekgk) 1.2M; Autotrends (55K) [Dealers Are BEGGING You…](https://www.youtube.com/watch?v=hDc0ATAJGnk) 676K.
- But many brand-new faceless "dealer tricks" channels get almost nothing: Finn's Fine Print 484 views, Scam Explained 4, Smart Money Basics 64, Marcus Explains 6.5K. **The topic transfers; the lane is full.**

**3. RV life: PASS for info + "crisis" angle**
- On-camera: [9 Huge LIES about Living in a Camper Van](https://www.youtube.com/watch?v=wA0GS8K8qfk) 4.1M; Lloyd & Mandy [7 Things We Wish We Knew](https://www.youtube.com/watch?v=K67AY_4dcHs) 1.1M; Rv Repair Woman [20 RV Mistakes](https://www.youtube.com/watch?v=CyBmexPaE3Q) 720K. These are information, so they transfer.
- Faceless proof: [Rollin With Rver](https://www.youtube.com/@rollinwithrver) (Jul 2024, 32K subs): [HARSH Reality of Cheap RV Life](https://www.youtube.com/watch?v=bIVCHis59nE) 569K, [15 RV Towing Mistakes](https://www.youtube.com/watch?v=WZ4ChoVmJQ0) 355K, [15 Sneaky RV Laws](https://www.youtube.com/watch?v=eUJWohJVNz4) 253K. Its #1 video (1.9M "RV Disasters Caught on Camera") is a reused-footage compilation, which breaks our rules. [Cartor Raay](https://www.youtube.com/@cartorraay) (Jun 2025, 8.9K subs): [Why Are American Retirees REGRETTING Selling Their Homes for RV Life](https://www.youtube.com/watch?v=LoFZcqP3A9E) 232K in 2 weeks.
- Note: many of Rollin With Rver's big videos are "RV homelessness / layoffs / collapse" economy-fear content. That's a news-commentary angle, not RV how-to.

**4. Whiskey: PASS only for buying guides**
- Faceless factory-tour hits (16M Chivas, 1.7M Johnnie Walker) are almost certainly reused/brand footage. Don't copy.
- Information format that works: USA Whiskey Verdict (5.3K subs) [10 "Smooth" Bourbons That Make Expensive Bottles Look STUPID](https://www.youtube.com/watch?v=Cyan_G-KDlU) 479K. That's a small channel with a big outlier, so the lane is open, but it's one data point.

**5. Watches: unproven**
- The biggest "alternatives to Rolex" hits are on-camera (The Watch Bros [622K](https://www.youtube.com/watch?v=A_XYm3ftyfI), Jenni Elle 429K) or brand-product channels (HICONSUMPTION 381K). Faceless small channels found so far: 7K–34K. People want to SEE the watch on a wrist, so it's partly footage-driven.

**6. Aviation: only crash analysis transfers**
- Pilot explainers (Captain Steeeve, Captain Joe) depend on the pilot's authority + cockpit footage.
- Faceless winners are crash/incident analysis ([Pilot Debrief](https://www.youtube.com/watch?v=C2ciF6DC2G4) 7.8M, 1.1M subs) and military "takeoff at full speed" channels that reuse footage. Crash analysis is already a known big, crowded lane.

**7. Photography: FAIL for lessons**
- The big lessons ([Photography Basics in 10 Minutes](https://www.youtube.com/watch?v=V7z7BAZdt2M) 10M, [9 Years of Camera Setting Knowledge](https://www.youtube.com/watch?v=vu5ohljtB-A) 3.6M) show real camera settings and before/after shots.
- Faceless "photography" winners are a DIFFERENT niche: historic/mystery photos (e.g. [Bride 1904 enlarged](https://www.youtube.com/watch?v=9Wsc8p_7l6c) 656K at 3.9K subs). That could be its own niche, but it isn't photography lessons.

**8. Fishing: FAIL**
- The fishing searches returned no faceless how-to-fish winners; they were village cooking, aquarium and fish-market footage. Fishing content is watched for the catch.

### Overall verdict
1. **Homesteading moved to the top.** It passes the transfer test, has a recent (Mar 2026) faceless winner at 65K subs that sells a guide + books, and has high-value plan/layout topics that suit an ebook. **Next step: flood-check homesteading with the 8c rule** (3+ exact-word faceless searches, 3+ YouTube searches, check each unknown channel).
2. **RV (info + "regret / hidden truths" angle) and sailing** are second-tier options.
3. **Car buying works but is full.** Whiskey buying guides are a small maybe.
4. **Drop:** beekeeping remakes, photography lessons, fishing, aviation (except crash analysis), watches (unproven).

## Round 10: Homesteading flood check (8c rule) (2026-12-18)
Method: faceless exact-word searches on 3 terms ("homestead", "acre", "self sufficient"; since Sep 2025, 10K+ views), YouTube searches for the last month on 3 terms (animals per acre, layout/plan, chicken breeds), and a check of each unknown channel.

### Faceless channels doing homestead "plan / animals / layout" info (the Homestead Sprout format)
| Channel | Started | Subs | Best result | Notes |
|---|---|---|---|---|
| [Homestead Sprout](https://www.youtube.com/@HomesteadSprout) | Mar 2026 | 65K | [844K](https://www.youtube.com/watch?v=gXeQYMUTwTs) | Leader. Sells Gumroad + Amazon books. **Newest video [4.6K in 2 days](https://www.youtube.com/watch?v=irfIQt5LGtU)**, well below its 28K average |
| [Merritt Garden](https://www.youtube.com/@MerrittGarden) | **Jul 2026** | 6K | 806K total views in 5 months; [Forgotten Farm Layout, 6 animals on 1/4 acre](https://www.youtube.com/watch?v=IELtnSOdGLE) 6K | Sells **eBooks**. A late entrant that still grew |
| [Garden That Lasts](https://www.youtube.com/@GardenThatLasts) | old channel (2014), switched topic | 42K | [1 Acre, 11 Animals Feed Each Other](https://www.youtube.com/watch?v=GlpH54qDkqk) 70K; [1/2 Acre Feeds Family of 8](https://www.youtube.com/watch?v=kiwcAfv1pTs) 81K (both <2 weeks old) | Currently hot |
| [ProFarm Profits](https://www.youtube.com/watch?v=g3lGS0yFYxI) | ? | 26K | 11 Animals on 1 Acre 451K; [7 Animals on 1/2 Acre](https://www.youtube.com/watch?v=GC_Bj6XFYAE) 194K | Same titles as Homestead Sprout |
| [Stellar Eureka](https://www.youtube.com/watch?v=-DheF8l04dc) | ? | 182K | Best Animals on 1 Acre 596K | Its **newest copy got only [20K](https://www.youtube.com/watch?v=cOw7TDP-HSI)** |
| [Backyard Bankroll](https://www.youtube.com/watch?v=fsHCqCdt9X0) | ? | 21K | 13 Animals, $2,000/month, ZERO acres 755K | Money angle |
| No Longer Here | ? | 245K | [138K](https://www.youtube.com/watch?v=pFukfpksNfA); newest [8K](https://www.youtube.com/watch?v=x9bfYz8O21U) | Big channel, weak in this topic |
| Zero To Purpose | ? | 32K | [89K](https://www.youtube.com/watch?v=-TsW5i2tQe4) | Seniors angle |
| My Simple Homestead | ? | 11K | [FREE Water Forever, 11 Amish systems](https://www.youtube.com/watch?v=m9nUUjzdybM) 379K | "Free forever / $10 secret" titles |
| [The American Homesteader](https://www.youtube.com/@TheNewAmericanHomesteader) | **Jun 2026** | **223** | best ~829 views | **Flop copy.** Even copied Homestead Sprout's "4-zone system" and sells a Gumroad blueprint |
| Kfarm_us, Plain Craft, Vive del Traspatio, Perfectionism Realism, AgriÉlev, Grandpa's One Acre | Nov–Dec 2026 | tiny | 47–797 views | New copies, all flopping |
| [BreedsAndProfits](https://www.youtube.com/watch?v=HBbVrg_Nobs) | 2026 | ? | one 30K hit, rest 77–581 | Chicken breed angle |

### Other homestead-named faceless channels (different content, same keyword)
- **Homestead Roots** (525K subs): "20 Biblical Foods That Will Heal You Instantly" 3.5M. Breaks our health-claim rule.
- **Hidden Homestead** (117K): "Two Cheap Metals Eliminate ANY Bug Forever — The Discovery They Tried to Bury" 1.5M. Breaks our conspiracy/miracle rule.
- The Homestead Gardener (87K): plant-protein / "better than medicine" lists. Partly health claims.
- Farm/land **story** channels (SAF Farm Acre Stories 949K, The Last Acre 1.7M, Real Behind Files) are a different niche: fictional revenge/land stories. **That's your old AI-story format, the one YouTube just hit.**
- Cottage and Company: real filmmakers, so it can't be copied.

### Verdict: CROWDED, NOT CLOSED. Same pattern as beekeeping.
1. **The "X animals on 1/2 acre" title is flooded.** At least 8 faceless channels use nearly the same title. The newest copies (Nov–Dec 2026) get 47–800 views. Even the originals' newest uploads are dropping (Homestead Sprout 4.6K in 2 days, Stellar Eureka 20K, No Longer Here 8K).
2. **Late entrants can still win, but only with their own angle.** Merritt Garden (Jul 2026, "old American methods, before the supermarket" + eBooks) reached 806K views in 5 months. Garden That Lasts is hot right now with "animals that feed each other" systems. The American Homesteader (Jun 2026), which copied Homestead Sprout almost word for word, has 223 subs.
3. **Lesson:** in faceless niches that are 6–9 months old, copying the leader's titles fails. You need a sub-angle the leader doesn't own.
4. **Possible open sub-angles (NOT yet checked):** small-space / renters / balcony homesteading; month-by-month first-year plans for a specific climate; homesteading in hot/dry climates (Middle East, Texas, Australia; your Egypt knowledge could help); feed-cost and egg-profit math (BreedsAndProfits tries this but titles are weak); preserving/root-cellar how-to; a Spanish/Arabic version.
5. **Confidence: medium-low** (it was "top pick" in Round 9). Homesteading is now in the same position as beekeeping: a real audience with a proven ebook buyer, but a crowded main lane. Go in only with a distinct sub-angle that passes its own search check.

### Rule added
Before copying a faceless leader, check its 3 NEWEST uploads and the newest copies by others. If both are falling, the format has peaked. Only enter with a different angle.

## Round 11: Homesteading sub-angle checks (2026-12-18)
Method:
- Faceless video-lab searches since Sep 2025: "desert garden", "small space", "balcony", "preserving", "root cellar" (exact), "chickens", "first year" (exact).
- YouTube searches over the last year: "growing vegetables in extreme heat", "desert homestead", plus Arabic "تربية الدواجن في المنزل" and "زراعة السطح".
- Newest-upload check (Round 10 rule) on the leaders.

### 1. Small space / balcony / container gardening: BIG but CROWDED
| Channel | Subs | Hit | Notes |
|---|---|---|---|
| TN Gardening | 531K | [Onions in a plastic basket 2.2M](https://www.youtube.com/watch?v=DIV_38Ka48g), [cucumber trellis 535K](https://www.youtube.com/watch?v=xyiXjVmVg7k) | Leader |
| Golden Seniors Living | 303K | [Fruit trees in pots 1.4M](https://www.youtube.com/watch?v=g0Mh8QELSVc) | Seniors angle |
| Rooted Garden | 117K | [13 fruit trees in pots 712K](https://www.youtube.com/watch?v=M46cKZYpUjU) | Same title as above |
| Home Garden Concepts | 8.6K | [Small backyard ideas 697K](https://www.youtube.com/watch?v=Rb5MoHO9J94) | |
| 5 Minutes Of Gardening | 41K | [Cucumbers in plastic cans 612K](https://www.youtube.com/watch?v=CzzziC8LX84), [balcony strawberries 311K](https://www.youtube.com/watch?v=S0X4CsZsgiY) | |
| Wonder Balcony | **2K** | [Curved cucumber trellis 488K](https://www.youtube.com/watch?v=TGhG9u0VMvg) (2 months old) | Small channel outlier |
| [Balcony & Garden](https://www.youtube.com/@BalconyGarden) | 1.07M | Arabic-dubbed [tomatoes in bottles 10M](https://www.youtube.com/watch?v=RdFPCUZ7mWM) | Vietnamese studio, sells printable guides on Etsy |

- **Why crowded:** 7+ faceless channels make the same "grow X in a bottle/bin/pot" videos, and several titles are near-identical ("fruit trees that thrive in pots").
- **Biggest problem (8d rule):** these videos get their views from FOOTAGE: real plants growing in real containers, filmed over months. AI and stock footage can't fake a cucumber growing in a bin. **FAIL for you** unless you grow and film plants yourself (hands-off camera on plants is allowed, but that's real filming work).

### 2. Hot / dry climate growing: small demand, faceless copies FLOP
- **On-camera leaders** get modest numbers:
  - [GrowVeg heatwave 54K](https://www.youtube.com/watch?v=JLBG4gQuz8s)
  - [Millennial Gardener 45K](https://www.youtube.com/watch?v=iaBQBapX7ek)
  - [Growing In The Garden (desert), tomatoes in heat 30K](https://www.youtube.com/watch?v=WN0_f1CF-GE)
- **Only one faceless hit:** [Golden Seniors Living, 12 crops for extreme heat 178K](https://www.youtube.com/watch?v=CnQJEHLj3ZA).
- **Faceless copies are flopping:**
  - [EpicPlantHub 374 views](https://www.youtube.com/watch?v=KjTC8bhzmhA)
  - [GreenTop Gardening 236](https://www.youtube.com/watch?v=IaQW3E79bJs)
  - [Root Wise Garden 139](https://www.youtube.com/watch?v=J60gn2lzbfc)
  - [The Old Ways Projects 2 views](https://www.youtube.com/watch?v=1nqKkGGjS9g)
  - The video-lab "desert garden" faceless search found only one video: [Leaf of Life 14K](https://www.youtube.com/watch?v=adq6L6V3-vo).
- **"Desert homestead" hits are footage tours** (fail the 8d rule):
  - [Kirsten Dirksen 1.6M](https://www.youtube.com/watch?v=j4KlMiMgVLM)
  - [Big Super Living 494K](https://www.youtube.com/watch?v=0qFEw4JCZ8A)
  - [Shaun Overton, rainstorm water 988K](https://www.youtube.com/watch?v=jcD-7YvPVQ0)
- **Verdict: NOT a lane.** The gap exists because demand is small in English, not because nobody has tried.

### 3. Food preserving / root cellar: format PEAKED
- [Clever Tricks](https://www.youtube.com/@CleverTricks86) (361K) had a run of 1M hits with "Preserve X for 1 YEAR, No Freezer":
  - [green onions 1.2M](https://www.youtube.com/watch?v=obUqNkXQ6xE)
  - [cilantro 1.1M](https://www.youtube.com/watch?v=qFbe03jNmX0)
- **Newest uploads:**
  - [Preserve Cucumber 12 Months 7.7K](https://www.youtube.com/watch?v=cYDvAvVRWRs)
  - [Bell Peppers 1 Year 4.7K](https://www.youtube.com/watch?v=c4BnGUNfn3s)
  - Most December uploads 300–7K. The channel now also posts health claims ("clove remedy for joints"), which is a warning sign.
- **Copies:** [Click DIY cilantro 752K](https://www.youtube.com/watch?v=4uv7OXdOX-c) copied the format.
- **Root cellar:**
  - Most faceless "root cellar" hits are fiction stories, not how-tos.
  - The real how-to: [The Backyard Harvest, 6x6 root cellar 22K](https://www.youtube.com/watch?v=_q0EO8reU3k) (2.85K subs, 2 weeks old).
  - [Walter Handyman, apartment root cellar 27K](https://www.youtube.com/watch?v=A5oIyl7Sdr8) (883 subs).
  - The big one, [Montana Ranch Rescue 541K](https://www.youtube.com/watch?v=3qTW4Nj2wbU), is a footage tour of a real woman's cellar (fails the 8d rule).
- **Verdict:** the leader's format is falling (Round 10 rule). Root-cellar how-to is small (20–27K ceiling so far).

### 4. Egg / feed profit math and first-year plans: WEAK
- Homestead Sprout's own [quail first-year money breakdown got 17K](https://www.youtube.com/watch?v=fRS2j_VFgRo), below its 28K average.
- The exact-word "first year" faceless search found nothing else homestead-related.
- The faceless "chickens" search is dominated by factory/footage channels:
  - [Sam 98 Farm 6.1M](https://www.youtube.com/watch?v=B4Ppwsr3KKw), filmed farm footage.
  - Cooking channels.
  - No info-only profit-math winner.
- **Verdict:** no proof of demand for this as a faceless video format. It may still work as **ebook content** (buyers want numbers) but not as the channel's hook.

### 5. Arabic version: HUGE but CROWDED and footage-driven
- **Rooftop/home gardening in Arabic is big:**
  - [Agriculture 24 / زراعه 24](https://www.youtube.com/@agriculture24.): **Egypt** (South Sinai), 842K subs, 287M views, started Jan 2023. [Watermelon on the roof 717K](https://www.youtube.com/watch?v=-rQNxznvgzo).
  - [سطحك جنة](https://www.youtube.com/@Nabta828): Morocco, 149K, started 2022. [1.1M](https://www.youtube.com/watch?v=8C4rHPKMhnc). Newest uploads 4–20K plus one [140K](https://www.youtube.com/watch?v=Ke9t77n8wPE); all filmed on the owner's real rooftop.
  - Balcony & Garden's Arabic-dubbed track gets 10M on one video.
- **Poultry at home (Arabic):** on-camera farm channels lead:
  - [xms77 1.9M](https://www.youtube.com/watch?v=Ou0N42RyCmI)
  - [عالم الدواجن و البادية 147K](https://www.youtube.com/watch?v=hl5RFjoTmdc)
  - **Feasibility-study (دراسة جدوى) videos** get only 2–10K: [50 chicks study 10K](https://www.youtube.com/watch?v=uwpcb26nqCU), [10 chickens at home 9.5K](https://www.youtube.com/watch?v=VP3CTKRrM8k).
- **Verdict:** real demand, but (a) it's footage-driven (real plants and birds), (b) an Egyptian channel with 842K subs already owns it, and (c) Arabic ad RPM is much lower. An Arabic ebook could sell to this audience, but the YouTube side would mean filming real plants.

### Overall verdict for homesteading
**No sub-angle checked passes all tests:**
- Small-space: crowded and needs footage.
- Hot-climate: low demand, faceless copies flop.
- Preserving: format peaked.
- Profit math / first-year: no demand proof.
- Arabic: crowded and needs footage.

The one faceless format that clearly works (Homestead Sprout plan/layout info) is the one Round 10 found flooded and falling.

**Homesteading confidence: LOW** (down from medium-low). Treat it like beekeeping: a real audience, but no open faceless lane right now.

### Lesson learned
In gardening and homesteading, most big hits get their views from **watching things grow**, which is footage, not information. Faceless info channels only win there with planning, money or system topics, and those are exactly the lanes that copies have filled. When a niche's top content is "watch it grow / watch it get built", it usually fails the faceless test even when the audience is huge.

## Round 12: Channels that started in Nov–Dec 2026 and already got big views (2026-12-19)
Method:
- Nexlev channel database, two searches: channels created after 2026-11-01, and channels whose first upload was after 2026-11-01.
- No Shorts-only channels; sorted by average views; 88 unique channels after removing duplicates.
- Checked the newest uploads of the top 3 picks.
- **Caveat:** Nexlev dates many videos as "Nov 16–19" because YouTube shows "1 month ago". Treat dates as roughly accurate.
- **Caveat:** single-video channels with millions of views can be ads or paid views (e.g. Father Time: 1 video, 6.6M; Burn Nor Blaze: a trailer, 4M).

### A. Filtered OUT by our rules (big views, but don't copy)
| Type | Examples | Rule broken |
|---|---|---|
| AI fake drama / revenge stories | Novelas MDE, Corazones del Viejo Oeste, TwistTurnDrama, House of Tales, Reel Horizon, SEAL Honor Films, Universo de Pasiones, Dos Almas | Your old AI-story format, the one YouTube hit |
| Reused footage (bodycam, court, fails, crime, 911) | [Sirens Off 10M](https://www.youtube.com/watch?v=9lKWukOfAzw), Courtroom Ledger, FUMBLE, EPICLY, CASEVEX, Erebos, The War They Filmed | No reused footage |
| "What If" 2D/3D animation | TOI (FR) [14M](https://www.youtube.com/watch?v=uwikhFykXXQ), Miko, Hypo Room, Questionverse, Born in Lore, Sim Terminal | Very crowded (4+ new copies in one month) and needs high animation skill |
| GTA 6 launch trend | GTAbites [7.1M](https://www.youtube.com/watch?v=2J37vvHIFcU), SECTION VI, Vexies, VI Uncovered, NahuRo GTA | A short-lived trend; gaming RPM is low |
| Conspiracy / prophecy / politics bait | File X, Recently Prophecy, The Star Report, AMERICA 103, Steel Dossier | No conspiracy titles |
| Kids / AI cartoons | HUNTRIX MAGIC TOONS, SAKU GHOUL | Kids content, low RPM |

### B. Worth studying (information-driven, faceless, no fake persona)
| Channel | Started | Subs | Results | Why it matters |
|---|---|---|---|---|
| [Colossal Feats](https://www.youtube.com/@ColossalFeats) | late Oct / Nov 2026 | 17K | [Biggest passenger plane 3.9M](https://www.youtube.com/watch?v=1Y7Qe8HqLqI), [wind turbine technicians 1.5M](https://www.youtube.com/watch?v=Vjy1MHpbqck), [oil rig 1M](https://www.youtube.com/watch?v=9WyoTnLzzuk), [coldest station 955K](https://www.youtube.com/watch?v=Stz7TJDAiuo) (10 days old), [icebreaker 693K](https://www.youtube.com/watch?v=ynSoy3NtHYA) | **Best find.** One format, "Life inside the world's biggest X" (20 min). 15 videos, nearly all 25K+. Newest: 10K in 10 hours. Estimated RPM ~$7. Still rising, not peaked |
| [LAST SQUAWK](https://www.youtube.com/@lastsquawk) | Nov 4, 2026 | 2.8K | [Ghost Learjet 1.8M](https://www.youtube.com/watch?v=PYPRjKvtzno), [JAL 123 1.5M](https://www.youtube.com/watch?v=n41ihYzVhwE), [Learjet update 332K](https://www.youtube.com/watch?v=gaao2oLPpBM), [TBM 900 201K](https://www.youtube.com/watch?v=jQimuW-oLu0) | Air-crash rebuilds in 3D. **Matches Round 9's "aviation: crash analysis only".** Very hit-or-miss: other videos 1–6K, newest MH370 33K |
| [Watch Historical Events](https://www.youtube.com/watch?v=yjJ-7zetwJA) | Nov 24, 2026 | 7K | Japan 2011 tsunami 1.9M; [Lituya Bay megatsunami 1.3M](https://www.youtube.com/watch?v=QJaYnrGeUfc) | Disaster explainers, 21 videos in 1 month. RPM ~$6 |
| [Wings and Paws](https://www.youtube.com/watch?v=RyMB0uyvIZs) | Nov 18, 2026 | 15K | 11 days without landing (bird crossing the Pacific) 2.7M; [bear hibernation 363K](https://www.youtube.com/watch?v=qMV1l6SD9NU) | "How does animal X survive Y" explainers. Uses AI video (risk) |
| [Rocketyard](https://www.youtube.com/watch?v=ZbKEjZcP5E4) | first upload Nov 2026 | 5K | Columbia crew tape 2.2M; [Challenger cabin 1.7M](https://www.youtube.com/watch?v=BDfZGNvi-WU) | Space disaster investigations. Same recipe as LAST SQUAWK |
| [Tuskel](https://www.youtube.com/watch?v=rid0G4LzRHc) | first upload Nov 2026 | 9K | Every Type of School Explained 2.2M | "Every type of X explained" format |
| [Aiden Maps](https://www.youtube.com/watch?v=yngJ9STQfz8) | first upload Nov 2026 | 2K | Why few New Yorkers live on Long Island's East End 865K; [California Central Valley 678K](https://www.youtube.com/watch?v=1ccg1RN97Rg) | Geography "why people live here". Only 2 videos so far |
| [TommyFacts](https://www.youtube.com/watch?v=O_QGRVLdwuY) | Nov 12, 2026 | 6K | Animals with the worst parents 1.7M | Animal top-10 lists |
| [Not For Long](https://www.youtube.com/watch?v=ofn3G2bnFD0) | Nov 25, 2026 | 1.4K | 7 NFL stars who lost everything 1.2M | Sports money stories, 39 videos in 3 weeks |
| [Secretos del Súper Colombia](https://www.youtube.com/watch?v=jJPsBJLWswI) | Nov 23, 2026 | 15K | 20 foods never to buy at D1 2.2M; [milk brands 753K](https://www.youtube.com/watch?v=iUbiWBfOCcs) | Spanish supermarket buying guide. **Idea: an Egypt/Arabic version** (brands at Carrefour, Kazyon, etc.). Legal risk if you name brands |
| [Klein Projects](https://www.youtube.com/watch?v=E4OfA1fs22A) / [KeatDev](https://www.youtube.com/watch?v=2ECIVazzbD4) | Nov 2026 | 3K / 6K | Local AI for beginners 348K; Why devs love DLLs 844K | Tech explainers, one video each, so unproven |

### C. A warning case: Desert Sprout
- [Desert Sprout](https://www.youtube.com/@DesertSprout99) started Nov 3, 2026: 10K subs, 32M total views.
- Hits: [Growing jackfruit in the desert 1.1M](https://www.youtube.com/watch?v=qEz5GrzB00g), [plum trees in the Sahara 477K](https://www.youtube.com/watch?v=GddOYv7sKNA).
- **Why not to copy it:**
  - It posts **AI-generated fake farm footage** every day with the same title template ("Nobody Saw This Coming").
  - Most of its newest uploads get 2.7K–12K.
  - This is exactly the mass-produced AI content that hit your story channel.
- **Why it's still useful:** it shows "desert farming" content gets big views (ties to Round 11's hot-climate finding), but only as spectacle, not how-to.

### What this round teaches
1. **Brand-new faceless channels can still reach 1M+ views in their first month** (Colossal Feats, LAST SQUAWK, Watch Historical Events, Wings and Paws, Rocketyard).
2. **The winners share one recipe:** a single format, a curiosity title ("Life inside…", "They had 4 minutes…", "How does X survive…"), 8–20 min, and **information + story, not drama**.
3. **Most new big channels are hit-driven.** LAST SQUAWK has 2 videos over 1M and 6 under 7K. Expect 1 hit in 5–10 uploads.
4. **The clearest consistent performer is Colossal Feats ("Life inside the biggest X").** A possible remake angle: same idea, different subject, e.g. "Life inside the world's biggest/most extreme *jobs/places*": a desert mega-farm, a hajj logistics operation, Suez Canal pilots, a mine.
5. **Next step:** run a flood check (8c rule) on "life inside the biggest X" and "air/space disaster rebuild" before choosing.

---

## Round 13 — Flood check: the 3 best formats from Round 12 (Dec 19, 2026)

**How the check was done (8c + Round 10 rules):** I ran Nexlev faceless exact-word searches ("life inside", "world's biggest", "crash", "flight", "tsunami", "disaster") for June–Dec 2026, and YouTube searches limited to the last month and sorted by views. I also pulled each leader's newest uploads. Off-topic results are listed apart from real competitors, so you can see what actually counts.

### Big finding first: all 3 formats were copied within 1–3 weeks
In the last month, **10–13 brand-new channels** copied each format, usually with near-identical titles. **Almost every copy has under 500 views.** The original channels keep winning. Copying a fresh hit is arriving late: the copies lack the original's channel authority, and YouTube already has the original to recommend.

---

### 1. "Life inside the world's biggest X" (Colossal Feats): CROWDED WITH FAILING COPIES

**The leader is still healthy.** Newest uploads:
- [Arctic station 10K](https://www.youtube.com/watch?v=31S6C4W3Tpc), 11 hours old
- [Rowing boat 30K](https://www.youtube.com/watch?v=hUJX_2704ao), 4 days old
- [Coldest station 956K](https://www.youtube.com/watch?v=Stz7TJDAiuo), 10 days old
- [Wind turbines 1.5M](https://www.youtube.com/watch?v=Vjy1MHpbqck), 2 weeks old

The weaker videos are the ones that drop "biggest" (rowing boat, engine room, round-the-world plane = 25–40K). Machine plus extreme isolation is what works.

**Copies from the last 30 days** ([YouTube search](https://www.youtube.com/results?search_query=life+inside+the+world%27s+biggest)):

| Copy channel | Video | Views |
|---|---|---|
| Inside The Giants (two different channels with the same name) | [Biggest truck](https://www.youtube.com/watch?v=1woBJxJWUv4) · [Biggest ship](https://www.youtube.com/watch?v=TuZdLUDDTXM) 320 · [Tunnel machine](https://www.youtube.com/watch?v=uwcfudv3KZ4) 115 · [Floating factory](https://www.youtube.com/watch?v=oJLqNLNLmak) 13 | 0–320 |
| The Giant Shift | [Biggest passenger plane, 17 hours](https://www.youtube.com/watch?v=26fJKeNDY94) (the same topic as the leader's 3.9M hit) | 23K (the best copy) |
| MegaTude | [Biggest crane ship](https://www.youtube.com/watch?v=1gF1fVj4g-g) | 3.5K |
| Life at Scale | [Biggest dump truck](https://www.youtube.com/watch?v=Ac6l7axN1AI) | 1.8K |
| Bunk & Steel | [Biggest ship](https://www.youtube.com/watch?v=nQ_HQpnuwHU) 395 · [Floating structure](https://www.youtube.com/watch?v=oNcRkKc09lg) | 0–395 |
| Bhaju · Giants & Grit · Biggest Machines · Inside The Biggest | [Drilling ship](https://www.youtube.com/watch?v=O9S9QTs5EIg) 188 · [Pioneering Spirit](https://www.youtube.com/watch?v=LmBK2M200wI) 59 · [Container ship](https://www.youtube.com/watch?v=gbFazfbTCkU) 49 · [Aircraft carrier](https://www.youtube.com/watch?v=_dA1eFtgIT4) 26 | 26–188 |

**Older, established competitors in the same space (not copies, but they take the same audience):**
- [Cruise Ship Uncovered](https://www.youtube.com/watch?v=Rrj4xOMlsbc): 18K subs, "How cruise crew eat, shower, sleep" 1.1M.
- [CrewLife](https://www.youtube.com/watch?v=R42fgz271ps): 2.3K subs, "Cabin crew on an 18-hour flight" 2.3M.
- [Pulse of Science](https://www.youtube.com/watch?v=1Ppca99-nKI): "How pilots live 16 hours in the sky" 2.6M.
- [Preshcute Builds](https://www.youtube.com/watch?v=_HG8QterMkM): 639K.
- [Megaform Atlas](https://www.youtube.com/watch?v=zZ3hOl7W79E): 173K.

**Off-topic results for "life inside" (do NOT count these as competition):** travel vlogs (Hidden Compass, Tripper Tours), Star Wars lore (Hyper Wook, Red Five), "history for sleep" channels, celebrity house tours, prisons.

**Verdict:** Demand is real and strong. But 12+ copies appeared in 3 weeks and only one passed 5K. **Do not copy it directly.** It could work only with a clearly different subject the copies aren't touching. The "people living hours in a machine" angle (crew, pilots) has 3 separate 1M+ hits, so the core idea isn't one channel's luck.

---

### 2. Air-crash 3D rebuilds (LAST SQUAWK): FLOODED

**The leader is hit-or-miss.** Newest uploads:
- [MH370 33K](https://www.youtube.com/watch?v=C8mGMSrDgVI)
- [Air France 447 1.9K](https://www.youtube.com/watch?v=Bw8d5tVWHPA)
- [JAL 123 1.5M](https://www.youtube.com/watch?v=n41ihYzVhwE)
- [Mamonas 1.1K](https://www.youtube.com/watch?v=jV7SCbJyQY4)
- [DCA midair 4K](https://www.youtube.com/watch?v=G_e3Fo7iHAM)

That is 2 hits out of 11 videos.

**Why it's flooded (with proof):**

1. **Breaking crash news is owned by big channels.** On the Nov 1 Florida Learjet crash alone, 8+ faceless channels got 1M+ views:
   - Pilot Debrief (1.12M subs): [6.6M](https://www.youtube.com/watch?v=vQSz3PO-zA0)
   - Flying for Money: [5.7M](https://www.youtube.com/watch?v=2qOYdACK4nc), [3.1M](https://www.youtube.com/watch?v=LktQRU8OD4Y), [1.4M](https://www.youtube.com/watch?v=pMeSwUYHD0c)
   - TALEYE: [4.5M](https://www.youtube.com/watch?v=Szd5g7vt8R8)
   - reci: [2.7M](https://www.youtube.com/watch?v=NHOOknJyAaE)
   - Fault Lines Official (3D): [1.9M](https://www.youtube.com/watch?v=dcfldWqanJc)
   - BlackboxAnalyst: [1.6M](https://www.youtube.com/watch?v=PsnPEzm1CN8)
   - Reconstructed: [1.3M](https://www.youtube.com/watch?v=r0GEWIvgeDc)

   A new channel can't win a news race against these.

2. **Historic crash stories are owned by long-running channels:**
   - [Green Dot Aviation](https://www.youtube.com/watch?v=M-riK_SEJBQ) (639K subs)
   - [Wyngx](https://www.youtube.com/watch?v=MdQkt8-S7ms) (377K)
   - [3 Minutes of Aviation](https://www.youtube.com/watch?v=aoXlSkAJ0rQ) (611K)
   - [Mayday Protocol](https://www.youtube.com/watch?v=bs9IWMwoW0c)
   - [Cleared for Disaster](https://www.youtube.com/watch?v=3l-m1bTCOgc)

3. **The "3D reconstruction" label itself is flooded with failing copies in the last month** ([search](https://www.youtube.com/results?search_query=plane+crash+3D+animation+reconstruction)): Qisna Nova [221](https://www.youtube.com/watch?v=nDlfpgBekpU), Ashen Tally [462](https://www.youtube.com/watch?v=ZybbyHwyrQ0), Headline In 3D [526](https://www.youtube.com/watch?v=6pLb23x02XI), Final Radio Call [143](https://www.youtube.com/watch?v=rFFSPl9qVaA), Inside Out 3D [46](https://www.youtube.com/watch?v=vA57kYQpDs8), Seconds to Impact 3D [80](https://www.youtube.com/watch?v=_IdVZMVyqXs), Final Frame 3D [14](https://www.youtube.com/watch?v=CyRNqcvzNZM), Disaster Schematics [45](https://www.youtube.com/watch?v=dI_06cD0Evo), Global Sim Studio [352](https://www.youtube.com/watch?v=ooOIWsA4uWk). That is 9+ channels, all under 600 views.

4. **The only new winners pick famous people or famous space disasters:**
   - MERIDIAN: [Challenger 1.05M](https://www.youtube.com/watch?v=4_NZWowY0Ic), [Columbia 351K](https://www.youtube.com/watch?v=nUJGCUGWXGk)
   - Contrail: [JFK Jr. 291K](https://www.youtube.com/watch?v=O2MVwxnp7lU), [Buddy Holly 332K](https://www.youtube.com/watch?v=HqsTvPIfMe4)
   - Rewynd3D: [Columbia 306K](https://www.youtube.com/watch?v=C3l81zugmV0)
   - LAST SQUAWK's own hit was Payne Stewart, a famous golfer.

   So the hook is the famous person, not the 3D.

**Off-topic results for "crash" (ignored):** Red Bull Soapbox, LEGO crashes, stock-market crashes, bodycam car crashes, Minecraft.

**Verdict: FLOODED.** Both the news side and the 3D side are taken, and real 3D skill is needed. **Not recommended.**

---

### 3. Disaster explainers (Watch Historical Events): DEMAND IS SEASONAL, COPIES ARE FAILING

**What the leader's results really show:**
- Tsunami videos are huge:
  - [2011 Japan 1.9M](https://www.youtube.com/watch?v=yjJ-7zetwJA)
  - [Lituya Bay 1.3M](https://www.youtube.com/watch?v=QJaYnrGeUfc)
  - [2004 tsunami 698K](https://www.youtube.com/watch?v=pMwBklXBXoM), plus [Part 1 589K](https://www.youtube.com/watch?v=aUlfRdwjusM) and [Part 2 447K](https://www.youtube.com/watch?v=aFLGmT-RBtE)
- Everything else is weak:
  - [Titanic 1.4K](https://www.youtube.com/watch?v=AUhIXdioPcc), Titanic Parts 1–2 767–1.1K
  - [Katrina 48K](https://www.youtube.com/watch?v=Yt5avSwt_fM), Katrina parts 1.7–4.9K
  - [Pompeii 81K](https://www.youtube.com/watch?v=fibyjZLgg04)
  - Thanksgiving 526
- **Likely reason:** the **2004 tsunami's anniversary is December 26**. Tsunami searches spike every December, so this is partly a **seasonal wave**, not a lasting niche.

**Copies from the last 30 days** ([search](https://www.youtube.com/results?search_query=deadliest+tsunami+in+history+explained)):
- 13 new channels, all under 350 views: Harmless to Deadliest ([19](https://www.youtube.com/watch?v=Epn76kPDeEA), even copying the title "The Sea Pulled Back"), Before Impact [348](https://www.youtube.com/watch?v=vgDBuZRU89Q), Tremorly [288](https://www.youtube.com/watch?v=TPmL139bAHI), Disaster Insights [137](https://www.youtube.com/watch?v=aWPd-s-njlE), Global Disaster Brief [59](https://www.youtube.com/watch?v=e8_dhs0eQoA), Last Perspective [41](https://www.youtube.com/watch?v=YOTrjU0N4iM), Fault Line [28](https://www.youtube.com/watch?v=Navg97zb31s), Cataclysm Hour [26](https://www.youtube.com/watch?v=oeXQ6yP2jeM), FinalFrame4 [22](https://www.youtube.com/watch?v=QoeXihkroHk), Cataclysm Explained [13](https://www.youtube.com/watch?v=nPrZNd8KcRo), RetraceX [11](https://www.youtube.com/watch?v=9SUsxeG1V5Q), Storm Science Explained [7](https://www.youtube.com/watch?v=Sl_gDmZee9s), Hugo Explains Disasters 0.
- Strong established players are also there:
  - [Astrum Earth](https://www.youtube.com/watch?v=uSv41lZbBxA) (524K subs, 1.7M)
  - [The Last Day](https://www.youtube.com/watch?v=vfIaNeGVaVo) (5.3M)
  - [Arthur Revives the Past](https://www.youtube.com/watch?v=GlVc12asbxE) (1M)
  - [Patrick History Remaker](https://www.youtube.com/watch?v=-ZtQUSRgJhI) (796K)
  - [Mighty Monk](https://www.youtube.com/watch?v=LG13m-ftFDE) (171K)
  - [Critical Latitude](https://www.youtube.com/watch?v=jH7x2IAwQBM) (643K)

**Off-topic results for "tsunami" / "disaster" (ignored):** Minecraft/Roblox "tsunami" games, "blue tsunami" politics, dam-breach toys, reused-footage compilations (Machina, Cube Moments, MEO, FailArmy), and "X is a disaster" commentary.

**Verdict: CROWDED.** The real competition is big science and history channels, and the new copies get almost nothing. **Not recommended as a main niche.** At most, one tsunami video timed for next December.

---

### Round 13 summary
| Format | Leader's newest uploads | New copies in last 30 days | Copies' typical views | Verdict |
|---|---|---|---|---|
| Life inside the biggest X | Still strong (10K in 11h, 956K, 1.5M) | 12+ | 13–3.5K (best 23K) | Crowded. Copying fails; needs a different subject |
| Air-crash 3D rebuilds | Hit-or-miss (2 of 11 hit) | 9+ (plus big news channels) | 14–526 | **Flooded** |
| Disaster / tsunami explainers | Only tsunamis hit (seasonal) | 13 | 0–348 | Crowded and seasonal |

### Lessons (new rule for the handbook)
1. **Round 13 rule: a new channel's viral format gets copied by 10+ channels within 2–3 weeks.** By the time we find a hit through the "new channels" search, the copies are already live. **Before copying any new channel's format, search its exact title pattern filtered to the last month.** If 5+ copies exist and most have under 1K views, skip it.
2. **The originals keep winning; the copies get nothing.** So the winning move is **not a copy of a fresh format but a format nobody is copying yet**, or a known format in a **language or market the copies ignore** (e.g. Arabic).
3. **Check what drives the hit.** For LAST SQUAWK it was famous names. For Watch Historical Events it was the December tsunami anniversary. Neither is the format itself.
4. **What survives:** "people living for days or weeks inside an extreme machine or place" has 1M+ hits across 4 unrelated channels (Colossal Feats, CrewLife, Pulse of Science, Cruise Ship Uncovered). The idea is proven, but the English title "Life inside the world's biggest…" is now crowded. **Possible next test:** the same idea in **Arabic** (life inside the Suez Canal, a Gulf oil rig, Hajj logistics, the Burj Khalifa maintenance crew), where these English copies don't compete.

---

## Round 13b — Quality audit of every copy (Dec 20, 2026)

**Why:** the handbook rule says a flood claim needs a quality audit, so we know the copies didn't fail just because they were junk.

**How:**
- **Channel data:** YouTube "About" pages (join date, subs, videos, total views) and Nexlev batch metrics (average views per video, monetized or not).
- **Visual check:** I had AI watch the first 90 seconds of 6 videos: 2 leaders and 4 copies, rated 1–10.
- **Caveat:** the AI is **not reliable at telling AI voices from human ones.** It called the leader's voice AI and two copies' voices human. Treat its voice verdicts as a guess.

### The key result: the copies are NOT low quality
| Video | Type | Quality (1–10) | What the AI saw |
|---|---|---|---|
| [Colossal Feats: biggest passenger plane](https://www.youtube.com/watch?v=1Y7Qe8HqLqI) | **Leader**, 3.9M | 8 | Stock and AI video, fast cuts, number callouts, maps |
| [The Giant Shift: same plane topic](https://www.youtube.com/watch?v=26fJKeNDY94) | Copy, 23K | 8 | Stock, 3D diagrams, a few AI shots, animated route maps |
| [Inside The Giants: biggest ship](https://www.youtube.com/watch?v=TuZdLUDDTXM) | Copy, 320 | 8 | Stock plus AI images (slight smoothing), dynamic zooms, subtitles |
| [Watch Historical Events: Japan 2011](https://www.youtube.com/watch?v=yjJ-7zetwJA) | **Leader**, 1.9M | 9 | Real archive footage, drone shots, 3D undersea simulation, location cards |
| [Before Impact: 2004 tsunami](https://www.youtube.com/watch?v=vgDBuZRU89Q) | Copy, 348 | 8.5 | Archive, 3D reconstructions, schematic maps |
| [Headline In 3D: Learjet 60](https://www.youtube.com/watch?v=6pLb23x02XI) | Copy, 526 | 8 | Full 3D flight rebuild, data callouts, route maps |

**Conclusion:** copies rated about the same as the leaders (8 to 8.5 vs 8 to 9) and still got 0.1% to 1% of the views. **Low quality doesn't explain the gap.** These are real floods of near-equal competitors, made with the same tools (AI scripts, stock, AI images, polished voice). The leaders win because they were first and YouTube already pushes their channels.

---

### Format 1 copies: "Life inside the world's biggest X"
| Channel | Joined | Subs | Videos | Avg views/video | Copy video | Notes |
|---|---|---|---|---|---|---|
| [Inside The Giants (@InsideTheGigats)](https://www.youtube.com/channel/UCojqD3DU0fo6ApXbkWMHXCA) | Dec 10, 2026 | 4 | 13 | 80 | [Biggest ship 320](https://www.youtube.com/watch?v=TuZdLUDDTXM) · [Truck](https://www.youtube.com/watch?v=1woBJxJWUv4) · [Tunnel machine 115](https://www.youtube.com/watch?v=uwcfudv3KZ4) · [Submarine](https://www.youtube.com/watch?v=ZR1OI81AfTg) | Quality 8/10. Admits "AI-generated recreations" in its description. 13 videos in 10 days |
| [Inside The Giants (@InsideTheGiantsTV)](https://www.youtube.com/channel/UCTXWaRpFsg6qnQGoyBz95HA) | Jan 2026 (renamed) | 3 | 3 | ~8 | [Floating factory 13](https://www.youtube.com/watch?v=oJLqNLNLmak) | A second channel with the same name. 23 total views |
| [The Giant Shift](https://www.youtube.com/channel/UCkiILqc2aWa2r17DyiiRI-w) | Nov 24, 2026 | 609 | 13 | 3.5K | [Biggest passenger plane 23K](https://www.youtube.com/watch?v=26fJKeNDY94) | **The best copy.** Quality 8/10. 45K total views. Not monetized |
| [Life at Scale](https://www.youtube.com/channel/UC1JN2pdkFHXDWZg_EfRbNJA) | Nov 27, 2026 | 148 | 17 | 3K | [Biggest dump truck 1.8K](https://www.youtube.com/watch?v=Ac6l7axN1AI) | 51K total views. No description or banner |
| [MegaTude](https://www.youtube.com/channel/UCyOwRJhP5N9thlKkR7uVvjg) | 2011 account, repurposed (Pakistan) | 20 | 5 | 1.9K | [Biggest crane ship 3.5K](https://www.youtube.com/watch?v=1gF1fVj4g-g) | An old account turned into a copy |
| [Giants & Grit](https://www.youtube.com/channel/UCOpgDQCd4B63icuFwCl9sjw) | Dec 7, 2026 | 65 | 9 | 1.2K | [Pioneering Spirit 59](https://www.youtube.com/watch?v=LmBK2M200wI) | 11K total views |
| [Biggest Machines](https://www.youtube.com/channel/UC1ukAsT718spyXSs32uYVhQ) | Dec 1, 2026 | 7 | 23 | 240 | [Container ship 49](https://www.youtube.com/watch?v=gbFazfbTCkU) | 23 videos in 19 days (mass upload) |
| [Bhaju](https://www.youtube.com/channel/UCaOJH6Gq6J5Hvuxt7LWUKkw) | Nov 28, 2026 | 6 | 10 | 144 | [Drilling ships 188](https://www.youtube.com/watch?v=O9S9QTs5EIg) | No description or banner |
| [Bunk & Steel](https://www.youtube.com/channel/UCXawr1-iR1iOLbzj2BNWe9w) | Dec 6, 2026 | 5 | 5 | ~80 | [Biggest ship 395](https://www.youtube.com/watch?v=nQ_HQpnuwHU) · [Floating structure](https://www.youtube.com/watch?v=oNcRkKc09lg) | 396 total views |
| [Inside The Biggest](https://www.youtube.com/channel/UC21znw9EIr_M11uYYuflJBg) | Nov 29, 2026 | 2 | 2 | ~28 | [Aircraft carrier 26](https://www.youtube.com/watch?v=_dA1eFtgIT4) | 57 total views |

**Pattern:** all 10 started between Nov 24 and Dec 10, within days of Colossal Feats' hits. None is monetized. The 3 that passed 1K average (The Giant Shift, Life at Scale, MegaTude) still get roughly 0.1% of the leader's views.

### Format 2 copies: air-crash 3D rebuilds
| Channel | Avg views/video | Monetized | Copy video | Notes |
|---|---|---|---|---|
| [Qisna Nova](https://www.youtube.com/channel/UCG4Nz_40BdNxfuyPDYXxkog) | 121 | No | [Learjet 60, final 60 seconds 221](https://www.youtube.com/watch?v=nDlfpgBekpU) | |
| [Ashen Tally](https://www.youtube.com/channel/UCtXcyV6Si5IikyXOUE5hQDg) | 772 | No | [7 disturbing details 462](https://www.youtube.com/watch?v=ZybbyHwyrQ0) | 26-min videos |
| [Headline In 3D](https://www.youtube.com/channel/UCZSp88WDvYRNGZ1SeZbJsiw) | 356 | No | [Learjet 60 final 3 minutes 526](https://www.youtube.com/watch?v=6pLb23x02XI) | **Quality 8/10** (full 3D) |
| [Final Radio Call](https://www.youtube.com/channel/UCEVfz84z9NZfmYLU2UiTQSg) | 988 | No | [Cessna 210 Horn Island 143](https://www.youtube.com/watch?v=rFFSPl9qVaA) | |
| [Seconds to Impact 3D](https://www.youtube.com/channel/UCYj7SPJ0VqvFUbFBuQt6_CQ) | 647 | No | [Kemerovo An-12 80](https://www.youtube.com/watch?v=_IdVZMVyqXs) | |
| [Inside Out 3D](https://www.youtube.com/channel/UC0ESBvm4v7R2MiJw6NnY_EA) | 42 | No | [Air India 171 46](https://www.youtube.com/watch?v=vA57kYQpDs8) | |
| [Final Frame 3D](https://www.youtube.com/channel/UCNh0HbtVg92kr6SiVOEBs_g) | 39 | No | [Concorde 14](https://www.youtube.com/watch?v=CyRNqcvzNZM) | |
| [Disaster Schematics](https://www.youtube.com/channel/UCm3mtaiz0vTasHhnl8nXc5w) | 7.8K | No | [JAL 516 45](https://www.youtube.com/watch?v=dI_06cD0Evo) | An engineering-animation channel. Its newest crash video flopped |
| ~~[Global Sim Studio](https://www.youtube.com/channel/UCM92HfgqlQEMGr2qcJ_rJLw)~~ | 3.9K | Yes | [DHL BCS18D 352](https://www.youtube.com/watch?v=ooOIWsA4uWk) | **Not a real competitor:** a gaming/flight-sim channel. Removed from the count |
| **Winner, for comparison:** [MERIDIAN](https://www.youtube.com/channel/UCvg0ptslJ2rIiacMSUhMwVA) | **137K** | Yes | [Challenger 1.05M](https://www.youtube.com/watch?v=4_NZWowY0Ic) | Famous space disasters, not news crashes |

**Pattern:** 8 real copies, none monetized, median ~360 average views. Most of them piled onto the **same news crash** (the Nov 1 Learjet) after the big channels had already taken it.

### Format 3 copies: tsunami / disaster explainers
| Channel | Avg views/video | Monetized | Copy video |
|---|---|---|---|
| [Global Disaster Brief](https://www.youtube.com/channel/UC0RztXCoOBSopo-DyTQJ1wA) | 557 | No | [The wave no one warned them about 59](https://www.youtube.com/watch?v=e8_dhs0eQoA) |
| [Harmless to Deadliest](https://www.youtube.com/channel/UCzERmicIE6TqurRJtT3lvSw) | 436 | No | [The Sea Pulled Back… 19](https://www.youtube.com/watch?v=Epn76kPDeEA) (title copied almost word for word) |
| [Cataclysm Explained](https://www.youtube.com/channel/UC_WNW-eWpBRYzfHBiT4gtoQ) | 250 | No | [Deadliest tsunamis 13](https://www.youtube.com/watch?v=nPrZNd8KcRo) |
| [Before Impact](https://www.youtube.com/channel/UCHs44XHzzkh2cU_d06tGfJg) | 246 | No | [2004 tsunami 348](https://www.youtube.com/watch?v=vgDBuZRU89Q). **Quality 8.5/10** |
| [Cataclysm Hour](https://www.youtube.com/channel/UC5fKitlPEEnRJtQzWpB3N2A) | 117 | No | [Wave that hit 14 countries 26](https://www.youtube.com/watch?v=oeXQ6yP2jeM) |
| [Storm Science Explained](https://www.youtube.com/channel/UCCA8iiBMHCxVBLMydYM9xQQ) | 85 | No | [The movie wave is wrong 7](https://www.youtube.com/watch?v=Sl_gDmZee9s) |
| [Tremorly](https://www.youtube.com/channel/UCap6N1yy9_ng5ccJE8C3a3w) | 78 | No | [Biggest tsunamis 288](https://www.youtube.com/watch?v=TPmL139bAHI) |
| [Disaster Insights](https://www.youtube.com/channel/UCkInhmNp61DAaJN09G5NyMA) | 50 | No | [Deadliest tsunami, animated 137](https://www.youtube.com/watch?v=aWPd-s-njlE) |
| [RetraceX](https://www.youtube.com/channel/UChD4PlYKh-cg-P7s5PiPHZg) | 36 | No | [2004 tsunami 11](https://www.youtube.com/watch?v=9SUsxeG1V5Q) |
| [FinalFrame4](https://www.youtube.com/channel/UCoMyIqXnKc_45J9SNw2OaOg) | 36 | No | [Deadliest days 22](https://www.youtube.com/watch?v=QoeXihkroHk) |
| [Fault Line](https://www.youtube.com/channel/UCykO8jc6U1lhADPhYTXtvzQ) | 31 | No | [Every type of tsunami 28](https://www.youtube.com/watch?v=Navg97zb31s) |
| [Last Perspective](https://www.youtube.com/channel/UCEw6_4w-akJvk06GOpyYoFA) | 15 | No | [Day the ocean invaded 41](https://www.youtube.com/watch?v=YOTrjU0N4iM) |
| [Hugo Explains Disasters](https://www.youtube.com/channel/UCqKnVA38cKbHrnq4ZL_f_Cg) | 1 | No | [A tsunami is not a wave 0](https://www.youtube.com/watch?v=fl_qIm1hsGc) |

**Pattern:** 13 copies, none monetized, median ~85 average views. Even the 8.5/10 one gets 348.

### What 13b changes in our conclusions
1. **The flood calls stand, and they're stronger.** These are not junk channels with off-topic videos. They are competent, near-equal-quality copies that still get almost nothing.
2. **Quality is now the entry ticket, not the edge.** AI tools let anyone make an 8/10 video, so quality alone won't win.
3. **What wins:** being **first** on a format, having an **existing channel** YouTube already trusts, or a **different market or angle**. That supports the Arabic test from Round 13.

---

## Round 14 — More new channels (first upload Nov–Dec 2026) that are succeeding (Dec 20, 2026)

**How:** I ran 3 Nexlev searches for faceless channels whose first upload was after Nov 1, 2026, sorted by revenue, by subscribers and by average views. I merged them and **removed the 88 channels already in Round 12**, which left **203 new ones**. Then I applied our rules.

**Caveats:**
- Nexlev dates many first uploads around Nov 15–18 (YouTube shows "1 month ago"), so treat these dates as approximate.
- Some channel *accounts* are older; only their uploads started in Nov–Dec.
- **None of these has been flood-checked yet** (see the Round 13 rule).

### A. Filtered OUT (big views, but they break our rules)
| Type | Channels | Rule broken |
|---|---|---|
| AI fake drama (billionaire, maid, duke stories) | MINELA STUDIOS, P.A Studios, GrandMa's Faith, Traición & Karma, Vowmira, Beyond The Silence, Orewa DUKE, Quiet Duchess, HerDrama, Rostro de Millonario, Cine de Abuelos, The Forgotten Lot | Your old AI-story format |
| Reused bodycam, court and police-chase footage | Bodycam Rico, Bad Day Bodycam, The Bodycam Disagrees, RawCam Files, PATROLKNOCK, DECODE CRIME, Alpha Bodycam, Convicted, Checkout Cuffs, LawFile360, Bodycam Captured, The Bench Disagrees, Overruled!, Courtroom Alexa, Crossing The Line, Alta Persecución | No reused footage. **16 new channels in one month, so this is flooded too** |
| US politics / war news | The Austin Ledger, American Notice, Washington Minutes, The Washington Chronicle, The Backstory, Caleb Chan, The American Ledger, SilverLedger, States Insight, Battlefield Debrief 2, Das Protokoll | News-driven, short life, low pay per view |
| "What if" / POV animation | Headlamp Guy, Your Other Life, ConChaser, DOOMPERK, What If Hero, TRZ_FTB, Born in Canon, MrCoolBoy, Ça Tombe Sur Toi, Pelis Rotas | Crowded (Round 12) |
| Conspiracy / mystic / bait | TomSmith ("Tesla said…"), AllThingsAfro ("before it's DELETED"), Dogman Uncovered | No conspiracy titles |
| AI avatar | Paris Never Ages (RPM $12), Vivians House Hacks | No fake persona |
| Gaming, anime, kids, countryballs | Silenthys, Chopper Sur, Azeroth Mapped Out, Pulp Lite, Olivia Amarok, Anime Crimson, Shoebox Studio, Profe Tierra, Christopher Norton, Micho Quiz, El Mapa Charla, Peón Enmascarado | Low pay per view / kids / not your style |

### B. Worth studying (information-driven, no fake persona, no reused footage)
| Channel | First upload | Subs / videos | Best videos | Format | Notes |
|---|---|---|---|---|---|
| [The Merciless](https://www.youtube.com/channel/UClpWHqLwng7_XdsGJvFxcbw) | ~Nov 17 | 17.5K / 8 | [Vietnam War booby traps 1.4M](https://www.youtube.com/watch?v=g7zjLHXUCKM) · [Vlad the Impaler's punishments 1M](https://www.youtube.com/watch?v=JiD0Qtq8eaI) · [Cotton plantation punishments 655K](https://www.youtube.com/watch?v=sub9OuRSQRQ) | Dark history: "the cruelest X of Y" | **Median 431K per video.** Monetized, RPM ~$3.8. ⚠️ Same idea also seen on Zelva and Théo (FR), so it may already be getting crowded |
| [EdgeOfEarth](https://www.youtube.com/channel/UCjLsJmyUAAnxUSHS1yn18RQ) | ~Nov 17 | 25.6K / 10 | [The horrors of Antarctica 2M](https://www.youtube.com/watch?v=Di6fcCLGHWE) · [The horrors of Alaska 878K](https://www.youtube.com/watch?v=WazMnz0sh8Y) · [Ghost towns of the Arctic 871K](https://www.youtube.com/watch?v=X41Ed7KZe_A) | Extreme places | Median 370K. Monetized. **The same "extreme place" appetite as Colossal Feats** |
| [Breachfall](https://www.youtube.com/channel/UCtfXZk0e7UnKxtTd-cXGd0Q) | ~Nov 17 | 15.8K / 18 | [CIA watched a man pace before the Bin Laden raid 1.8M](https://www.youtube.com/watch?v=qWq7H9n992A) · [The blue car that led to Zarqawi 1M](https://www.youtube.com/watch?v=822Ic4OH4SY) · [They bombed the vents 809K](https://www.youtube.com/watch?v=wQaW6aNNM9I) | Intelligence / special-ops stories | Median 238K. High quality, monetized |
| [Otto Stories](https://www.youtube.com/channel/UC88Pk3tuQZ_pJUVQi9wUYsg) | ~Nov 18 | 4.1K / 44 | [Why 14 of 22 F1 drivers live in one tiny country 1.2M](https://www.youtube.com/watch?v=6ruuHAiGMQQ) · [Verstappen's life 1.2M](https://www.youtube.com/watch?v=yBPWSCSl3X8) · [How Stroll spends $3.7B 739K](https://www.youtube.com/watch?v=Nqzjw_jGxuk) | Sports-money explainers | Median 240K. Same recipe as Not For Long (Round 12) |
| [Military Decoded](https://www.youtube.com/channel/UClesOFhiXmX4MAQbCHxm2aQ) | ~Nov 17 | 6.4K / 31 | [Read a soldier's career in 3 seconds 1.1M](https://www.youtube.com/watch?v=nG_98aA9LHM) · [Why Marines aren't soldiers 1M](https://www.youtube.com/watch?v=c0MEuULefxg) · [The notch on old dog tags 833K](https://www.youtube.com/watch?v=kCsfiJg1wdk) | "Hidden meaning of everyday military things" | Median 69K. Monetized |
| [Okeanos History](https://www.youtube.com/channel/UC27jt1GaL9V7-WVW4_0zq7Q) | ~Nov 17 | 10.9K / 49 | [Why Castro never retook Guantanamo 859K](https://www.youtube.com/watch?v=C2Ec4q3KZRw) · [Why Canada never joined the US 559K](https://www.youtube.com/watch?v=VnYyJ4HAcHc) | "The real reason X never happened" | **RPM ~$5.8.** Monetized |
| [Ethos](https://www.youtube.com/channel/UC2YHYn047fkAob8Od3leQjw) | ~Nov 20 | 41.3K / 60 | [Entire history of the Dutch 546K](https://www.youtube.com/watch?v=II3GGCL4VMU) · [The Crusades in 54 min 473K](https://www.youtube.com/watch?v=oxkl8knOUgw) · Jerusalem 393K | "Entire history of X in N minutes" (long) | RPM ~$5.4. ⚠️ [Archive in Minutes](https://www.youtube.com/channel/UCFp0Rk-ad8JD78Qw9nEJ29w) does the same ([SS in 16 min 1M](https://www.youtube.com/watch?v=PmpWyltn08s)) |
| [3 Hours of Survival Knowledge](https://www.youtube.com/channel/UCsocqlEEUGoC6jbpI5FLCww) | ~Nov 18 | 17.7K / 17 | [50 Walmart items worth gold when your furnace dies 303K](https://www.youtube.com/watch?v=uaFk1zvpUag) | 3-hour prepping guides (AI images) | **RPM ~$13.2, the highest here.** Older US audience. **Fits a digital product** (a preparedness guide). Ties to the homesteading research |
| [Federal Desk](https://www.youtube.com/channel/UCa8lv9C2GRql0MeTM86tkCQ) | ~Nov 17 | 8.5K / 44 | [$53M gone from a small Illinois town for 22 years 1.8M](https://www.youtube.com/watch?v=yVzpV_7nVZo) | Fraud cases explained | RPM ~$5.8. Information-driven, no footage needed |
| [Fourth & Felony](https://www.youtube.com/channel/UCnSUKH5NTR_KKdPvFgQjZCA) | Nov 28 | 1.9K / 3 | [Olympic snowboarder became FBI most wanted 498K](https://www.youtube.com/watch?v=HaZqa31hR6I) · [NBA shooter in FBI gambling case 211K](https://www.youtube.com/watch?v=nvAVC0ZYxko) | Athletes turned criminals | Only 3 videos, so unproven |
| [Tapes & Numbers](https://www.youtube.com/channel/UCNpsNF3p4Ii5gVfAWxx7Pag) | ~Nov 17 | 4.6K / 40 | [College QBs who thought they were stars 384K](https://www.youtube.com/watch?v=9CQEfqTQ8ps) | American football analysis | RPM ~$8.1. Needs deep sports knowledge |
| [Anatomy of a Disaster](https://www.youtube.com/channel/UCXLmTWAlqEaWrGRWBTrY84Q) | ~Nov 18 | 5K / 16 | [What if all the ice melted? 1.7M](https://www.youtube.com/watch?v=ByCXMrnK18o) · [Apophis off California 403K](https://www.youtube.com/watch?v=v_wjyuKPJXc) | 3D science "what if" | Needs 3D skill |
| [Main Street Years](https://www.youtube.com/channel/UCWaIevxRbiclQiz8Otx-FFw) | ~Nov 18 | 13.4K / 40 | [Girl in 1963: your Christmas 421K](https://www.youtube.com/watch?v=rAkejDm5AKk) | Nostalgia for older viewers | RPM ~$8.3. Uses AI video (risk). Seasonal |
| [Behavior In Ink](https://www.youtube.com/channel/UCCAHsDnGDjdlpRdySiEAA9A) | Dec 3 | 14.7K / 13 | [Truths about people who return their cart 1.1M](https://www.youtube.com/watch?v=mBq4cTuMofc) · [Adults who play with kids 836K](https://www.youtube.com/watch?v=vXPHtiyvZZM) | Psychology "truths about people who…" | AI images. This format is known to be crowded |

**Spanish / French, useful as "remake in Arabic" ideas:**
- [Radar del Súper](https://www.youtube.com/channel/UCuaoD-fxSGNiLVvEPMwMvLA) (Chile): [20 foods never to buy at Líder 544K](https://www.youtube.com/watch?v=xfvzbRZ5V2M). **A country-by-country copy of Secretos del Súper Colombia (Round 12).** The supermarket format travels from country to country, which supports **the Egypt version idea**.
- [Julian Ortega](https://www.youtube.com/channel/UCapUcjNzsI1Wx9PY6fTTSjA) (ES): [The secret under Bogotá 569K](https://www.youtube.com/watch?v=t8u2WJ9yr5A).
- [Camba Explora](https://www.youtube.com/channel/UCEm0KEnKfNyZ-ApGNkYc4wg) (ES): [What scientists found under Chalma 843K](https://www.youtube.com/watch?v=bKCZcbCWuWA). Local geography and place secrets, like Aiden Maps (Round 12). **An Egypt version could work** (what's under Cairo, why nobody lives in X).
- [Ojos en el Espacio](https://www.youtube.com/channel/UCnvJYWiE-pmRVUGUDwGgH8A) (ES): [Why nobody went back to Venus 1.5M](https://www.youtube.com/watch?v=F99nDVA8qjU). Space mysteries.
- [México en Alerta](https://www.youtube.com/channel/UCLpVX36eKaHM9cIbGSNkFtg) (ES) / [Weatherline UK](https://www.youtube.com/channel/UChOBNUWMpoM6s5HMRrREWOg): country-specific weather explainers ([1.8M](https://www.youtube.com/watch?v=pOPWmNpsWkY), [544K](https://www.youtube.com/watch?v=TvZ0_aUPkjw)).

### What Round 14 adds
1. **Again, about 60% of the successful new channels break our rules** (AI drama, reused footage, politics, "what if").
2. **New information formats that work:** dark history ("cruelest X"), extreme places ("horrors of Antarctica"), intel and special-ops stories, sports money, "the real reason X never happened", fraud cases, and long prepping guides (highest RPM).
3. **Two strong product-fit leads:**
   - **Prepping / survival guides** (RPM $13, older buyers, easy to sell a guide or ebook).
   - **Local country formats** (supermarket buying guides, local place secrets) that can be remade **for Egypt or the Arab world**.
4. **Next step:** flood-check the top picks (The Merciless, EdgeOfEarth, Breachfall, 3 Hours of Survival Knowledge) with the Round 13 copy test before choosing.

---

## Round 15: One-by-one flood and feasibility check of Round 14's top 4 (Dec 20, 2026)

Method (Round 13 rule): leader's newest uploads + YouTube search of the exact title pattern, last month, sorted by views. A copy = same title pattern, uploaded in the last month. "Failing" = under 1K views.

### 1. The Merciless — dark history ("The Cruelest Punishments of X")
Channel: https://www.youtube.com/channel/UClpWHqLwng7_XdsGJvFxcbw (17.8K subs, 8 videos, all ~50-min long)
- Leader's newest are still strong: [Pirate Punishments 193K](https://www.youtube.com/watch?v=MmRmBv8-sJ8), [Vietnam job 348K](https://www.youtube.com/watch?v=pz5AFs072kI), [Rome slave jobs 641K](https://www.youtube.com/watch?v=P5QkGQOizQo).
- Copies found (last month):
  | Copy | Views | Link |
  |---|---|---|
  | The Cruel Codex — Vlad the Impaler | 141K (works) | https://www.youtube.com/watch?v=Ja7scG3ph2M |
  | Daftar5 TV | 3.6K | https://www.youtube.com/watch?v=aLls2MjXZYs |
  | StickTory | 1.7K | https://www.youtube.com/watch?v=rMgOg7ME78M |
  | Remorseless History — Pirates | 486 | https://www.youtube.com/watch?v=zLdjaE1iSc4 |
  | Remorseless History — Mongols | 319 | https://www.youtube.com/watch?v=YjPjwAGGY6U |
  | Rare History Files | 394 | https://www.youtube.com/watch?v=ztxR5S1Bbv4 |
  | The Hush Historian — Rome (1h46) | 259 | https://www.youtube.com/watch?v=_gBP51LOXqg |
  | Explained in Ink | 176 | https://www.youtube.com/watch?v=51HtzYOuYiQ |
  | Arcane — Vlad | 150 | https://www.youtube.com/watch?v=s40rbCOeOdE |
  | Explained | 43 | https://www.youtube.com/watch?v=Q3mT6pLcec8 |
  | Bread & Gallows | 38 | https://www.youtube.com/watch?v=MptbaVEpxIE |
  | Historia Noir — WW2 | 27 | https://www.youtube.com/watch?v=kSahQVekBzE |
  | The Darkest Ten | 18 | https://www.youtube.com/watch?v=zY2D7B3MxRI |
  | That Actually Happened | 6 | https://www.youtube.com/watch?v=UN-DST2O5Hg |
  | Grim Ledger — Vlad | 1 | https://www.youtube.com/watch?v=Fs4WfhpZQuY |
  Plus Zelva and Théo from Round 14.
- **Flood verdict: CROWDED.** 13+ English copies in ~3 weeks, 11 of them under 1K views. One copy (Cruel Codex) broke out.
- **Feasibility:** hard. Each video is ~50 min of researched script, the violent topic limits ads (RPM ~$3.8), and there's no clear product to sell. In English, skip it. Arabic dark history wasn't checked.

### 2. EdgeOfEarth — extreme places ("The Horrors of X" / "Ghost Towns of X")
Channel: https://www.youtube.com/channel/UCjLsJmyUAAnxUSHS1yn18RQ (26K subs, 9 videos)
- Leader's newest: [Ghost Towns of the Arctic 927K](https://www.youtube.com/watch?v=X41Ed7KZe_A), [Appalachia 435K](https://www.youtube.com/watch?v=g8grphHtIKY), [Russia 223K](https://www.youtube.com/watch?v=oAsXWxrmSj8). But [Crime in Miami](https://www.youtube.com/watch?v=Wu-LO8PbBNk) and [The Fear of Death](https://www.youtube.com/watch?v=W4OWbSK9XgE) got only 12K each, so going off-format fails.
- Big established competitors on the same topics: [Scary Interesting — Horrors of Britain's Deepest Cave 857K](https://www.youtube.com/watch?v=MzbDI3oDJrQ), [kiwiscares — Horrors of Northern Canada 512K](https://www.youtube.com/watch?v=t7atkhhJYjs), [Stephanie Harlowe — Dark Side of Antarctica 1M](https://www.youtube.com/watch?v=FNTvckz3Etg), [Wyrd — Horrors of the North Pole 64K](https://www.youtube.com/watch?v=YqgCo47ZBZw).
- Copies (last month):
  | Copy | Views | Link |
  |---|---|---|
  | Uncharted Horizons — Horrors of Antarctica | 3.6K | https://www.youtube.com/watch?v=DOO5RQQH0Fw |
  | Fatherland — Last Soviet Town | 808 | https://www.youtube.com/watch?v=vqHs4rzPFis |
  | The Cold Archive | 168 | https://www.youtube.com/watch?v=HkyJ5Z6jN6o |
  | The Lost Places Tv | 146 | https://www.youtube.com/watch?v=cYgJWbRl9Y8 |
  | Lost Atlas Stories — Pyramiden | 120 | https://www.youtube.com/watch?v=JdnfVRP1s3Q |
  | Recorded Events — Ghost Towns of the Frozen Arctic | 67 | https://www.youtube.com/watch?v=qYNpoy5utdM |
  | The Silent World | 55 | https://www.youtube.com/watch?v=GN7VudnVI6c |
  | Uncharted Meridian | 51 | https://www.youtube.com/watch?v=F9QSge548Pc |
  | Unsettled Earth | 41 | https://www.youtube.com/watch?v=G62T2JliXvg |
  | Past & Gone | 21 | https://www.youtube.com/watch?v=aTLN1l2hfRs |
  | Earth's Untold Secrets | 19 | https://www.youtube.com/watch?v=I-Cs00OpW8I |
  | Hidden Europe Stories | 9 | https://www.youtube.com/watch?v=FhGySznovmk |
  | Map Logic — Ghost Towns of the Arctic | 7 | https://www.youtube.com/watch?v=w7muhp30Swc |
  | Forgotten Point / Lost Cities / Forgotten Grounds | 5 each | https://www.youtube.com/watch?v=Aa62TVkMvr4 , https://www.youtube.com/watch?v=iAjM0hK_5_8 , https://www.youtube.com/watch?v=ua534QD1yBI |
  | Vanished Atlas | 2 | https://www.youtube.com/watch?v=XpXt9jsAWMw |
- **Flood verdict: FLOODED.** 16+ copies, 15 under 1K, plus big creators (Scary Interesting, MrBallen-style storytellers) on the same subjects.
- **Feasibility:** low. The leader wins on strong first-person essay writing, and the copies (Pyramiden / Svalbard again and again) all lose.

### 3. Breachfall — spy/manhunt reconstructions ("The Car That Led the CIA to Bin Laden")
Channel: https://www.youtube.com/channel/UCtfXZk0e7UnKxtTd-cXGd0Q (16.1K subs, 18 videos)
- Leader's newest are mixed: [Nasrallah's bunker 219K](https://www.youtube.com/watch?v=eEIlOt3iweU), [Boston bombers 77K](https://www.youtube.com/watch?v=fCA2Ur4Nq0c), but [Bin Laden walked away 2.8K](https://www.youtube.com/watch?v=eImcbs1nYVU), [9/11 FBI email 2K](https://www.youtube.com/watch?v=o3kIDQILSx4) and [US targeted its own citizen 4.7K](https://www.youtube.com/watch?v=l78xgcwnIDw). Even the leader is now getting flops.
- Copies doing well: [Ani-Explains — Zawahiri balcony 1.65M](https://www.youtube.com/watch?v=Ad7C1JXJ9do), [The Hunt Files — Courier 888K](https://www.youtube.com/watch?v=AG8rudvZvjk), [Sheriff Zhey — Third Floor 187K](https://www.youtube.com/watch?v=Zz6-jFiitHM).
- Copies doing medium: [The Hunt Files — White Jeep 43K](https://www.youtube.com/watch?v=7__6YqfTmDs), [Reality Files 25K](https://www.youtube.com/watch?v=vjwZN0eJDtc), [DoubleTakeENG 6.5K](https://www.youtube.com/watch?v=lRmgeDSGIOE), [Manhunt Ledger 5K](https://www.youtube.com/watch?v=JbDuqwAy8Xw).
- Copies failing (under 100 views):
  | Copy | Views | Link |
  |---|---|---|
  | Declassified Spyverse | 60 | https://www.youtube.com/watch?v=L8lnREtcMns |
  | Kestrove | 57 | https://www.youtube.com/watch?v=MighsatyyaE |
  | The Ops File | 48 | https://www.youtube.com/watch?v=qWop56B8MeE |
  | The Darkman Show | 47 | https://www.youtube.com/watch?v=DBe0KH3Vj6E |
  | Cold Files | 35 | https://www.youtube.com/watch?v=c1wR1d-sHhU |
  | Deep & Dark | 32 | https://www.youtube.com/watch?v=o52LKE_UbAo |
  | THEDEEPll9 | 29 | https://www.youtube.com/watch?v=j1QZ9b9tivA |
  | ZERO GRID | 28 | https://www.youtube.com/watch?v=Z60L0bpEb3I |
  | COLD FILES (3D) | 23 | https://www.youtube.com/watch?v=cdllDWi15_A |
  | Blockframe Studio | 3 | https://www.youtube.com/watch?v=ivN3soGy8LE |
  | NYUGI (3D) | 0 | https://www.youtube.com/watch?v=KUL7U3ebu1s |
- **Flood verdict: FLOODED.** 18+ copies on the same Bin Laden / Zawahiri stories in one month, 11 of them under 100 views. The story pool is small (the same 5 manhunts).
- **Feasibility:** low, and risky for you. The topics are terrorism and Middle East strikes (Nasrallah, Zarqawi, Saddam), which bring ad limits and political risk for a creator in Egypt. The 3D look is also heavy to produce.

### 4. 3 Hours of Survival Knowledge — 3-hour prepping lists ("50 Cheap Walmart Items That Become WORTH GOLD in a Blackout")
Channel: https://www.youtube.com/channel/UCsocqlEEUGoC6jbpI5FLCww (17.9K subs, 17 videos, RPM ~$13)
- Leader is cooling down: early hits [309K](https://www.youtube.com/watch?v=uaFk1zvpUag), [245K](https://www.youtube.com/watch?v=xdmw1gw1fnE), [185K](https://www.youtube.com/watch?v=naskipGKCJ8), but its newest are [Tractor Supply 80K](https://www.youtube.com/watch?v=T_PygVLikuo), [Bed shelter 26K](https://www.youtube.com/watch?v=ETwWyB_qOSU) and [Bathroom 13K](https://www.youtube.com/watch?v=1yvOTokvews).
- Copies of the "worth GOLD in a winter blackout" title (last month):
  | Copy | Views | Link |
  |---|---|---|
  | Blackout Fox (established) | 202K | https://www.youtube.com/watch?v=eJg1mcduw8g |
  | Dana Schofield (sells a book) | 21.7K / 4.3K | https://www.youtube.com/watch?v=TP6l-V3poIo , https://www.youtube.com/watch?v=tUqbvRgjHuY |
  | The Pantry Report | 2.3K | https://www.youtube.com/watch?v=rqKKq05FHI4 |
  | Prep Logic (sells a plan) | 1.4K | https://www.youtube.com/watch?v=ztEN8OkTZPk |
  | Pearline's Storm Pantry | 849 | https://www.youtube.com/watch?v=rhP9z5lW56g |
  | The Quiet Prepper | 533 | https://www.youtube.com/watch?v=ri5ZsB-x_4o |
  | Marcus Hale | 151 | https://www.youtube.com/watch?v=vVwy4-Zw_0E |
  | Old Ways Restored | 98 | https://www.youtube.com/watch?v=HUgkQDzV8Vs |
  | Grid Down Ready | 74 | https://www.youtube.com/watch?v=KWMdjKsKnYA |
  | British Blackout Prepper (UK version) | 49 | https://www.youtube.com/watch?v=kW92ZvXXl14 |
  | Self-Reliance Field Notes | 32 | https://www.youtube.com/watch?v=RRIv4MPZnvQ |
  | Victor Hacks | 18 | https://www.youtube.com/watch?v=udIHrW1KpJQ |
  | survival u4f (word-for-word clone, 3 hours) | 5 | https://www.youtube.com/watch?v=Qmvu7x_Irbg |
  | The Bunker Podcast | 4 | https://www.youtube.com/watch?v=BMy1wGBTZ3Y |
  | The Lineman's List | 4 | https://www.youtube.com/watch?v=mK1fWJnVPZs |
  | Earl Tidwell (2 channels, sells a plan) | 1 / 0 | https://www.youtube.com/watch?v=E4K63vUxaTU , https://www.youtube.com/watch?v=wLxdzsH9uDA |
- **Flood verdict: FLOODED.** 17+ copies in a month, 12 under 1K. It's also seasonal (winter blackouts) and tied to US stores (Walmart, Tractor Supply, Dollar Tree).
- **Feasibility:** low in English. But it **proves the product model**: Dana Schofield, Prep Logic and Earl Tidwell all push a book or plan from these videos. The idea worth keeping is "practical how-to video + paid guide", not this exact title.

### Round 15 summary
| Channel | Copies found | Copies under 1K | Leader's newest | Verdict |
|---|---|---|---|---|
| The Merciless | 13+ | 11 | Still strong (193K–641K) | Crowded, skip in English |
| EdgeOfEarth | 16+ | 15 | Strong on-format, 12K off-format | Flooded |
| Breachfall | 18+ | 11 under 100 | Mixed (2K–219K) | Flooded + risky topic |
| 3 Hours of Survival | 17+ | 12 | Falling (13K–80K) | Flooded, but product model proven |

**Lessons:**
- All 4 of Round 14's top picks got 13–18 copies within about 3 weeks. The pattern from Round 13 holds: any English format that gets a hit in Nov–Dec is copied within 2–3 weeks.
- Copying an English hit after a month is too late. What's left: (a) find formats in their first week, (b) take a proven format into Arabic or another market, or (c) pick a slow, practical niche where a paid guide fits.
- Next: check the remaining 5 (Otto Stories, Military Decoded, Okeanos History, Ethos, Federal Desk) the same way.

---

## Round 16: Channels that started in the last 2 weeks and are already winning (Dec 20, 2026)

Search: Nexlev niche finder, faceless, first upload after Dec 5 2026, 50K+ total views, sorted by average views (60 channels). Filtered out by our rules:
- Politics/reused clips: Woke Unfiltered, AMERICA 103, American Notice, The Austin Ledger, Caught Then Charged, Checkout Cuffs.
- AI drama / AI movies: P.A Studios, MINELA STUDIOS, Myheart-Tales, The Silent Acres, El Abrazo Pendiente.
- Gaming/anime/kids: Pickleman Plays, Live Recap, kroki anime, Shattered Eight, Zone One, NUWE, The Villain's Kid.
- "What if" (flooded, Round 14): NOWBORN.
- UFO/conspiracy: Hidden Files.
- Needs hands on camera: Edward's lab (electronics builds).

### Top pick: planet-evolution simulations ("I Simulated a Planet for X Billion Years")
Leader in this search: **Sim Log** https://www.youtube.com/channel/UCnZ-WcFxbnzXhTECqHKH3kg (13K subs, first upload ~Dec 5)
- [6 Billion Years 568K](https://www.youtube.com/watch?v=49KW8IeCMZ8), [Two Suns 232K](https://www.youtube.com/watch?v=QORTTUbSgKU), [Ocean Planet 175K](https://www.youtube.com/watch?v=aDDxHPEToHw), [Moon 78K](https://www.youtube.com/watch?v=TmzcT7-wb6o), [Random Planet 69K](https://www.youtube.com/watch?v=xsBUIR98pPg), newest [Until It Died 2.9K in 2 hours](https://www.youtube.com/watch?v=7CgDit9EBec).
- Sim Log is NOT the first. The original seems to be **Sim Terminal** (https://www.youtube.com/channel/UCu_HEJvy-KDN3b8PcApNTFQ): [4 Billion Years 896K, 3 weeks ago](https://www.youtube.com/watch?v=djCPgQ0mjd4), [Frozen Planet 302K](https://www.youtube.com/watch?v=m4HBdIJAMUY).
- Other channels in the format (last month):
  | Channel | Video | Views |
  |---|---|---|
  | Alien Worlds | [I Let a Planet Evolve for 6 Billion Years](https://www.youtube.com/watch?v=3fxi6okCOj4) | 265K |
  | Last Door Sim | [Two Intelligent Species](https://www.youtube.com/watch?v=BlJgi94G5Kc) | 57K |
  | Novaterra | [Never Stops Raining](https://www.youtube.com/watch?v=B0QS9sd5gCQ) | 43K |
  | Sim Lab | [Lost Its Sun](https://www.youtube.com/watch?v=KhNbYJYv0mc) 31K, [Silicon Planet](https://www.youtube.com/watch?v=GJiosmexPLM) 25K, [More Perfect Earth](https://www.youtube.com/watch?v=QQ32miB4U_Q) 18K | 18–31K |
  | Sim Archive | [10 Billion Years](https://www.youtube.com/watch?v=oqRzvI687EU) | 24K |
  | Closed Run | [Fire & Ice](https://www.youtube.com/watch?v=SmH2erHvxt0) 19K, [Dune](https://www.youtube.com/watch?v=D6sOAxelfw4) 4.6K, [Subnautica](https://www.youtube.com/watch?v=cK5hdq3x6os) 2 | 2–19K |
  | Billion Year Sim | [Never Spins](https://www.youtube.com/watch?v=Dqw0NX44LyQ) | 13K |
  | Planetarious | [Lava Planet](https://www.youtube.com/watch?v=fSNQiXMrbZQ) | 3.9K |
- **Flood verdict: GROWING, NOT FLOODED YET.** About 10 channels in ~3 weeks, but unlike Rounds 13 and 15 most copies still get 13K–57K, and only 1 video is under 1K. Demand is still bigger than supply. It will probably flood within 2–4 weeks.
- **Feasibility:** medium. It's made-up science (world-building plus evolution), so there's no reused footage and no politics. It needs strong 25–40 minute scripts and lots of AI creature and planet visuals. Weak product fit (maybe a world-building guide). Arabic version: not checked.

### Other channels from this round
| Channel | What it does | Result | Note |
|---|---|---|---|
| Órbita (es) https://www.youtube.com/channel/UCYUy1mkKsVW6tyWPtQJ2t4A | Space explainers in Spanish, monetized | [Voyager 1 841K](https://www.youtube.com/watch?v=jFFf7mcLSUc), [Earth-like world 371K](https://www.youtube.com/watch?v=sDBzdPWC3h0), [Uranus 92K](https://www.youtube.com/watch?v=DU9al8KlP4s) | Proves an old English space format works in another language, which is a template for Arabic |
| Human Zero https://www.youtube.com/channel/UChHEylYEZRkHFQXZjq7UZ9A | "Every type of X explained like you're 5" | [Black holes 341K](https://www.youtube.com/watch?v=bD1twN-lBq0), [Stars 128K](https://www.youtube.com/watch?v=4vCKp1-v0dk), then [Galaxies 55K](https://www.youtube.com/watch?v=BnxeWZWiuc4) and [Physics 16K](https://www.youtube.com/watch?v=tbRPJ9sP_aE) | Older format, falling |
| Weatherline UK https://www.youtube.com/channel/UChOBNUWMpoM6s5HMRrREWOg | UK weather talk | [544K](https://www.youtube.com/watch?v=TvZ0_aUPkjw), [109K](https://www.youtube.com/watch?v=Ff2eGfeeP7o), [4.8K](https://www.youtube.com/watch?v=rqEENhXG5d0) | Local and seasonal |
| Delivery Not Included https://www.youtube.com/channel/UCBVu__yjAWcIlT6DylN0nzQ | "Your $20,000 Amazon house arrived" | [258K](https://www.youtube.com/watch?v=niCmSHIBJ6Y), then [25K](https://www.youtube.com/watch?v=xXC5OQEWQbE) and [9.9K](https://www.youtube.com/watch?v=hhHyqp-Z_8g) | One hit so far; 3 copies already flopped ([3](https://www.youtube.com/watch?v=i-jvMzuaQ2s), [726](https://www.youtube.com/watch?v=16qHSDxNoLY), [1.5K](https://www.youtube.com/watch?v=tKcT8mZY7Q0)) |
| Misqualified https://www.youtube.com/channel/UCsu3ZsmE5s66XTGxWAJu6jQ | 3D investigation | [Russian Embassy cocaine 619K](https://www.youtube.com/watch?v=QGs9RECUlK0) | 1 video only |
| Undeclared Cargo https://www.youtube.com/channel/UCIhabqY6ACMFWIa4CmTA8Mg | Smuggling busts | [$3M cocaine in oil buckets 365K](https://www.youtube.com/watch?v=4CqNAlnv4Sk) | 1 video only |
| Sim-style relatives: Satellite Shadows | "Bad Apple but every frame is satellite imagery" | [662K](https://www.youtube.com/watch?v=_xuBXmNdzZc) | Meme/novelty, no product fit |
| WildDigma https://www.youtube.com/channel/UCTq7xhNwA3aVXKDU1DSK0Vw | Wildlife stories | [Lions 135K](https://www.youtube.com/watch?v=NYooJZwtMdw), [Orca hunter 107K](https://www.youtube.com/watch?v=S1z2tOBf_xE) | Not flood-checked |
| Why Here https://www.youtube.com/channel/UCqKkt-kmVT8PfouI8OIIETA | City history 3D timelapse | [Bratislava 127K](https://www.youtube.com/watch?v=l8VeItereZQ) | 1 video; a Cairo/Alexandria version is an idea |

**Lesson:** the planet-simulation format is the first one in Rounds 13–16 where copies are still doing well, so it's the only one where joining now may still work. Speed matters: it's about 3 weeks old.

---

## Round 17: Deep dive on planet-evolution simulations (Dec 20, 2026)

### A. Money and size of every channel in the format (Nexlev batch metrics)
| Channel | Monetized | RPM | Avg views | Avg length | Link |
|---|---|---|---|---|---|
| Sim Terminal (the original) | **Yes** | $3.22 | 580K | 39 min | https://www.youtube.com/channel/UCu_HEJvy-KDN3b8PcApNTFQ |
| Sim Log | No | $1.62 | 179K | 27 min | https://www.youtube.com/channel/UCnZ-WcFxbnzXhTECqHKH3kg |
| Alien Worlds | No | $1.56 | 87K | 22 min | https://www.youtube.com/channel/UCJWL2X0esZc1lCJ7ri6HzZg |
| Sim Lab | No | $2.75 | 19K | 31 min | https://www.youtube.com/channel/UCG9X2RCc5x-Vb0r772gRu0A |
| Novaterra | No | $2.40 | 17K | 24 min | https://www.youtube.com/channel/UC1XvJPU8-54Gq7zJfq8QFMg |
| Billion Year Sim | No | $3.27 | 13K | 20 min | https://www.youtube.com/channel/UCQaAAwmmqWKoy-UBott9cyQ |
| Last Door Sim | No | $3.68 | 9.6K | 28 min | https://www.youtube.com/channel/UCtnBN_7WHg1KWFJqhZWRr4g |
| Planetarious | No | $2.02 | 7.6K | 28 min | https://www.youtube.com/channel/UCLmdIA5gJWZDKJt-cV1_1Qg |
| Sim Archive | No | $4.68 | 6.3K | 29 min | https://www.youtube.com/channel/UCvSv6rqLXH9kF1bK7R5iFOw |
| Closed Run | No | $1.73 | 4.2K | 24 min | https://www.youtube.com/channel/UC849RZs6248A2ctozTLdaXg |
Group median: RPM **$2.58**, views 14.9K. Only the original is monetized. Low pay per view: the audience is young gamers and sci-fi fans, with top viewers in the UK, Germany and the US.

### B. The flood started this week
Round 16 (one month window) found ~10 channels doing well. A search of **this week only** found 15 more new channels, most getting under 3K:
| Channel | Video | Views |
|---|---|---|
| Simulação_exe (Portuguese) | [Lava planet](https://www.youtube.com/watch?v=ucr8TlECgL4) / [Frozen planet](https://www.youtube.com/watch?v=NT9hlJ5-a7U) | 15K / 11K |
| Billion Year Sim | [Zombie Fungus War](https://www.youtube.com/watch?v=ohxWMq9OkUY) | 16K |
| Steven Cole | [1000x Radiation](https://www.youtube.com/watch?v=PYCAkdIpTIQ) | 3.4K |
| Sim Epoch | [Ocean planet + asteroid](https://www.youtube.com/watch?v=IjqhlFjZIn8) | 2.6K |
| World Engine | [Planet that stopped spinning](https://www.youtube.com/watch?v=F6hf-nrAJCc) | 2.6K |
| Run the End | [Earth as a cube](https://www.youtube.com/watch?v=M7Q4QoSyGKM) | 2.4K |
| Deep Time Lab | [Sideways planet](https://www.youtube.com/watch?v=SA7q2285YjI) | 2.3K |
| Untouched Worlds | [9 Billion Years](https://www.youtube.com/watch?v=_YqGHpIS_gs) | 2.1K |
| htwin | [8 Billion Years](https://www.youtube.com/watch?v=pmlYxiZjjIU) | 806 |
| Simbox | [No Sun](https://www.youtube.com/watch?v=Q1cwmdrQMGc) | 532 |
| Sim Twice | [Volcanic planet](https://www.youtube.com/watch?v=r1scmFeYQ5o) | 454 |
| JOKER OF RANDOM | [100x smaller](https://www.youtube.com/watch?v=470mDw-5HCM) | 440 |
| Berloft | [Never spins](https://www.youtube.com/watch?v=ggDFNeMsdtc) | 306 |
| Eon Sim | [No ocean](https://www.youtube.com/watch?v=9yhkmxIyG8U) | 151 |
| DreAIming | [Super-Earth](https://www.youtube.com/watch?v=s1pq7Ie60DI) | 57 |
| GridSandbox | [Ocean dried up](https://www.youtube.com/watch?v=0c8tQDEZceQ) | 4 |
| The Planet Keeper | [Theia missed Earth](https://www.youtube.com/watch?v=mQ09yBzhObU) | 3 |
Ideas are already repeating (never-spinning planet x3, ocean planet x4, lava x2).

### C. Quality check (0–90s watched)
| Video | Views | How it's made | Quality |
|---|---|---|---|
| [Sim Log — 6 Billion Years](https://www.youtube.com/watch?v=49KW8IeCMZ8) | 568K | Low-poly 3D in a game engine (looks like a simulation game), year/species counters, "World Rules" pop-ups, a "Random Event" button. Calm deadpan narration (tool says human). Hook: "In 6 billion years, 8 animals are going to cross this plain..." | 8/10 |
| [Simbox — No Sun](https://www.youtube.com/watch?v=Q1cwmdrQMGc) | 532 | Isometric low-poly 3D, glowing dark style, data readouts, rules callouts. Calm narration. Strong dramatic hook. | 9/10 |
- Same result as Round 13b: **the 532-view copy is as good as or better than the 568K leader.** Timing won, not quality.
- Production cost: the tool estimates **40–80 hours per video** (game engine or simulation software, 3D assets, UI overlays, a 25–40 min script). This is the heaviest format in the handbook.

### D. Arabic check
Searched "محاكاة كوكب مليار سنة تطور الحياة" (planet simulation, billion years, evolution of life). **No Arabic planet-simulation channel exists.** Classic Arabic space and deep-time videos do well:
- [Galaxeeco — What was on Earth 4 billion years ago 2.5M](https://www.youtube.com/watch?v=MJvqSOzfO1M), [Inside Jupiter 1.96M](https://www.youtube.com/watch?v=_Iwm7wCYutM)
- [Tamim — Carnian Rainfall 619K](https://www.youtube.com/watch?v=JKOA7Nwu3Jc)
- [سفر الليل — Earth 1 billion years ago 75K](https://www.youtube.com/watch?v=0UXdhU5LfpA)
- [Bright Side Arabic — Earth in 100M years 300K](https://www.youtube.com/watch?v=NZ3VRi9_72s)
- The Portuguese copy (Simulação_exe, 11–15K within days) shows the format works in another language.

### Verdict
| Question | Answer |
|---|---|
| Flooded in English? | **Yes, as of this week.** 25+ channels in ~4 weeks; most of this week's copies get under 3K. |
| Does quality save you? | No. A 9/10 copy got 532 views. |
| Money? | Weak. RPM ~$2.60, only the original is monetized. |
| Ebook fit? | Weak. The audience wants entertainment, not a guide. |
| Effort? | Very high (40–80 h per video, game-engine skills). |
| Arabic? | **Open.** No one does it, and Arabic space content gets millions. But Arabic RPM is also low, and the same effort applies. |

**Recommendation:** don't start this format in English. An Arabic version is the only real opening. It's a test, not a business: low RPM, no product fit, and evolution topics can draw religious push-back in Arabic comments (see the "God or evolution" video by بديهية above). A safer Arabic variant is "I simulated Earth/Egypt for X years" built on real science: climate, the Nile, the Sahara turning green.

---

## Round 17b: Correction — re-checking the "flooded" claim channel by channel (Dec 20, 2026)

The user pushed back: several "copies" in Round 17B were not 3D planet-sim channels, or were channels about other things. That was fair. Round 17B used only video titles. This round opens each channel and checks its full upload list and style.

### What each "copy" really is
| Channel | Started | What the channel really does | Style (watched) | Planet-sim results | Real copy? |
|---|---|---|---|---|---|
| [Sim Epoch](https://www.youtube.com/channel/UC4DonifVhsk0BRjbCM4Y-iw) | Dec 9 | Only planet/space "what if" sims (5 videos) | not watched | [Split planet 8.4K](https://www.youtube.com/watch?v=AgiFz4atbaE), [Ocean planet 2.6K](https://www.youtube.com/watch?v=IjqhlFjZIn8), **[Living planet + asteroid 39K in 1 day](https://www.youtube.com/watch?v=kGSM3IrCIrk)** | **Yes, and it's breaking out** |
| [Untouched Worlds](https://www.youtube.com/channel/UCTDcXhlHamPSkWn8bHUCr7Q) | Dec 13 | Only planet sims (7 videos in 5 days) | Low-poly 3D with counters, same as Sim Log, 8/10 | [9 Billion Years 2K](https://www.youtube.com/watch?v=_YqGHpIS_gs), rest 45–448 | Yes, struggling (but only 1 week old) |
| [Eon Sim](https://www.youtube.com/channel/UCzQB-LN1pD5OEj3rLlGMz5g) | Dec 6 | Mostly planet sims, 11 videos in 2 weeks | 2D cartoon + 3D globes mix, 8/10 | [2 Identical Planets 5K](https://www.youtube.com/watch?v=4dbEYujZAVM), [No Moon 1.1K](https://www.youtube.com/watch?v=329h9vGqm1c), rest 66–734 | Yes, struggling (different look: not 3D low-poly) |
| [Deep Time Lab](https://www.youtube.com/channel/UC8P0BBI8_tftZgSnTezTSKQ) | Dec 14 | 1 video only | not watched | [Sideways planet 2.3K](https://www.youtube.com/watch?v=SA7q2285YjI) | Too early to judge |
| [Simbox](https://www.youtube.com/channel/UCc5EWui4zpzqSEoojd1yioA) | Dec 14 | "Simulate anything": zombie mall, island with 99 women, humans vs dinosaurs, black hole | (watched in Round 17: isometric 3D, 9/10) | 1 planet-sim video ([532](https://www.youtube.com/watch?v=Q1cwmdrQMGc)) | **No — mixed channel** |
| [htwin](https://www.youtube.com/channel/UCPh7eDaP7wndI-NHA22Hzhw) | Dec 13 | General "what if": vampires, penguins in the Amazon, ocean mysteries, rats | not watched | 2 of 10 videos are planet sims ([806](https://www.youtube.com/watch?v=pmlYxiZjjIU), [431](https://www.youtube.com/watch?v=EkVlD6KQ8Sk)) | **No — mixed channel** |
| JOKER OF RANDOM | — | Nexlev tags it "gaming", average 258 views | — | — | **No — not the same niche** |
| GridSandbox | — | Nexlev tags it "video games", average 381 views | — | — | **No — not the same niche** |
| Steven Cole, World Engine, Run the End, Sim Twice, Berloft, DreAIming, The Planet Keeper, Simulação_exe | — | Not opened one by one yet | — | — | Unverified, should not have been counted |

### Corrected verdict
- Round 17's "25+ channels, flooded this week" was **overstated**. Verified dedicated copies started in December: **4** (Sim Epoch, Untouched Worlds, Eon Sim, Deep Time Lab). Plus the Round 16 group (Sim Archive, Sim Lab, Novaterra, Billion Year Sim, Last Door Sim, Closed Run, Planetarious, Alien Worlds), which started in November and mostly still get 4K–30K average.
- New December entrants mostly get under 2K, **but Sim Epoch got 39K in one day on its 5th video**. A new channel can still break through.
- **New verdict: CROWDED, NOT FLOODED.** The window is still open, but it's closing.

### Correction on effort
- Round 17 said "40–80 hours per video". That was the video tool's guess, not evidence. The real evidence goes the other way: Eon Sim posted 11 videos in 2 weeks and Untouched Worlds posted 7 in 5 days. These channels clearly use a fast, repeatable pipeline (templated 3D scenes or 2D + 3D mix, AI-assisted scripts).
- Eon Sim also shows the look doesn't have to be full game-engine 3D: 2D cartoon art plus simple 3D globes and counters works for the format.

**Lesson (rule update):** a "copy" only counts if (1) the channel's other uploads are the same format, (2) the visual style matches, and (3) it's not a gaming or mixed channel. Title matches alone are not enough.

---

## Round 18: Second search for channels winning in the last 2 weeks (Dec 20, 2026)

Search: Nexlev, faceless, first upload after Dec 6 2026, 30K+ total views, sorted by **subscribers** (Round 16 sorted by average views), 100 results. Channels already in Round 16 removed.

**Filtered out by our rules:** AI drama/romance (TwistBloom, Voice of Monica, Vengeful Rose, Elvora, Mafia Royals, SagaFeroz, Le Tablier et la Couronne, Duchesse Cachée, Romances de la Corte, Drama Enigma, Dracel, MyStoriesKop), AI fantasy video (Magma Films, Sable Nine, Scrap Hunter), anime/manhwa/gaming/cartoon (Plot Jutsu, SSR Manhwa, Blueprint Manhwa, Night Whys, Seiz, G00d J0b, Lived as Legend, MyLittleLore, Chess Lines, Cavalier Minuit), politics/news (L'insolent TV, Ottawa Minutes, Redline Brief, Liam Bennett, The Side Eye Report), reused footage (CrimeTapeArchive), AI avatar (Ilian Maximilian Hoffmann), parenting persona (Two Kinds of Parents, Tasha's Black Girl Tips), health/fitness (NEWFUERZA), self-promo trailer (Go Deep VR).

**Note on "AI" tags:** Nexlev's isAiChannel flag is shown below, but per Round 17b it isn't proof. Check before judging.

### Worth studying (information-based, original visuals)
| Channel | Lang | Format | Best results | Notes |
|---|---|---|---|---|
| [Fútbol por Dentro](https://www.youtube.com/channel/UCJkOTijnyXnePDDokv-szdg) | es | 3D animated football explainers ("stadiums built where they didn't fit") | [99K](https://www.youtube.com/watch?v=uJBrUDloVnY); English upload of same topic [4K](https://www.youtube.com/watch?v=leGCHzE75Ss) | Monetized, 18.7K subs. **But 149 videos in 2 weeks = mass-upload pattern, a risk flag.** |
| [Meerkat Report](https://www.youtube.com/channel/UCmQvuB5YJmZPZ9KrPQ3JNwQ) | en | Animal top-10 lists | [10 animals with the most depressing lives 631K](https://www.youtube.com/watch?v=mHDtCxHpOBc), then 5–8K | Monetized; one hit so far |
| [Archivos oscuros del mundo](https://www.youtube.com/channel/UCTFJ8Xo7A1xrqEgonacuMOA) | es | CIA manhunt stories (Breachfall format, Round 15) | [How the CIA found the man who never… 476K](https://www.youtube.com/watch?v=znem2eXzedM), [157K](https://www.youtube.com/watch?v=k1gwAMZOQpA), [134K](https://www.youtube.com/watch?v=q0HOHhHCkyk) | **Proof: a format flooded in English still works in another language** |
| [Dime Logic](https://www.youtube.com/channel/UCqkEAyVsPQaqbXJtPYRK6cA) | en | Bitcoin/finance explainers | [Saylor's empire underwater 223K](https://www.youtube.com/watch?v=TGAh3x7aRWo), [66K](https://www.youtube.com/watch?v=i1iiihmzXSI) | Finance = high pay per view; news-driven |
| [MissingMillionsUSA](https://www.youtube.com/channel/UC6bvW4zwAxmfG6zpxdz6DqQ) | en | Fraud cases | [$250M charity fraud 193K](https://www.youtube.com/watch?v=PLtSTf3dT4w), [105K](https://www.youtube.com/watch?v=F79a0dHzDXw), [82K](https://www.youtube.com/watch?v=ll9CpPanYx0) | Same space as Federal Desk (Round 14) |
| [SAND & FURY](https://www.youtube.com/channel/UCP3uJJ0xqvifMteDVkvCj7A) | en | Dakar Rally history | [1200 HP Dakar trucks 137K](https://www.youtube.com/watch?v=aA2gjvi2nig), [Dakar 2027 returns to Africa 64K](https://www.youtube.com/watch?v=q7klYO6Q_98) | Motorsport niche; Dakar 2027 is in Africa |
| [Puerto Rico Uncovered](https://www.youtube.com/channel/UCmom74PSheftNnl6YvMY6oQ) | en | One-country documentary | [Empty Puerto Rico 112K](https://www.youtube.com/watch?v=oVSj4PCy3oE), [Hidden world beneath 108K](https://www.youtube.com/watch?v=I0PLBImd0gQ) | Template for an Egypt version |
| [Stat Race](https://www.youtube.com/channel/UCEa4CtAIIlFPEVUFhEOd6Vw) | es | Local geography (Argentina provinces) | [La Pampa 79K](https://www.youtube.com/watch?v=jwdKCV2b9wc), [17K](https://www.youtube.com/watch?v=Sagd6DHx5lw), [13K](https://www.youtube.com/watch?v=8kk6etjHmXw) | Template for Egypt's governorates in Arabic |
| [Städte im Röntgenblick](https://www.youtube.com/channel/UClhHILVOmCMK-xjMsCDl6jA) | de | Worst neighbourhoods by city | [Hamburg 77K](https://www.youtube.com/watch?v=NgW2sfpZF50), [Cologne 69K](https://www.youtube.com/watch?v=uJ3H0W9PAU4) | Monetized; local-city format |
| [RefCountZero](https://www.youtube.com/channel/UC_NsByh7n5mzftUhNoMGGEA) | en | Software history | [Enterprise JavaBeans 67K](https://www.youtube.com/watch?v=5IE3rqkGtGQ), [SOAP 59K](https://www.youtube.com/watch?v=VWZ2a3SzV3A) | Tech audience = good pay; narrow topic |
| [Docteur Klinex](https://www.youtube.com/channel/UCTrN1Z0TWeJxcte4ZmKWeOA) | fr | Computer curiosities | [61K](https://www.youtube.com/watch?v=KmILgbR3DN0), [57K](https://www.youtube.com/watch?v=dPdn7nWsGTo), [54K](https://www.youtube.com/watch?v=J1PTvIKfrqc) | Consistent; French |
| [Julián Ferrer](https://www.youtube.com/channel/UCss1pqkJ4qgKi00684kUtig) | es | Home DIY "10 things I'd never put in my kitchen" | [109K](https://www.youtube.com/watch?v=yHB8ZLMHVKQ), [92K](https://www.youtube.com/watch?v=8JQZmAeLsOU), [80K](https://www.youtube.com/watch?v=g7I76-Xr1Wg) | Consistent; affiliate fit |
| [Far Worlds](https://www.youtube.com/channel/UCzziKpZNPPBThrn4oD6Wqpw) | en | Alien-life speculation | [3× gravity planet 101K](https://www.youtube.com/watch?v=2OQtWaCa3HM) | Supports the planet-sim niche (Round 17) |
| [Planet Oops](https://www.youtube.com/channel/UC2EcvS78e8zZs_NS24DQXgA) | en | Funny planet-character animation | [28K](https://www.youtube.com/watch?v=11irH-7BXmY), [16K](https://www.youtube.com/watch?v=GibDRD4Ig1A) | Kid-leaning |
| [¿Sobreviviría?](https://www.youtube.com/channel/UCM9baf2_U7xUQgQngyNflDQ) | es | "How long would X last in each prehistoric era" | [Hippo 25K](https://www.youtube.com/watch?v=oL_3iYSmbOY) | Small but clear format |
| [Bilder von damals](https://www.youtube.com/channel/UCKYFIARaon4Wti05Sw3mZfA) | de | Old film-star stories | [Bud Spencer & Terence Hill 85K](https://www.youtube.com/watch?v=LuLpFlnaVzk) | Nostalgia; older audience |
| [MyronBally DE](https://www.youtube.com/channel/UCQDU_MjyNEf86BwZakeg7EA) | de | "What if" map scenarios | [Bavaria leaves Germany 117K](https://www.youtube.com/watch?v=V4vLBKmjILw), [104K](https://www.youtube.com/watch?v=IEtvCauL7mU) | Political-adjacent maps |

### Quick check: Arabic football-explainer opening
- English topic check ("stadiums built where they shouldn't be", last month): few videos, mostly small ([NeT ThrilLs 590](https://www.youtube.com/watch?v=JZpvs45t7GY), [El Atlas del Fútbol 1.4K](https://www.youtube.com/watch?v=HlPbf9r5StM)). Big channels (MLB 177K) do it occasionally.
- Arabic ("ملاعب بنيت في أماكن غريبة", stadiums built in strange places): only tiny, old videos ([619](https://www.youtube.com/watch?v=MbZ-ZuSbnws), [304](https://www.youtube.com/watch?v=d-Q5ynp-Tw4)) plus an 8-year-old [haunted stadiums 23M](https://www.youtube.com/watch?v=b2-7GtSTfr4). **No Arabic channel does 3D football explainers.** Football is the biggest topic in Egypt.

**Lessons:**
1. Taking a format into another language keeps working (Archivos oscuros 476K with the Breachfall format; Stat Race and Städte with local-place formats).
2. The best Arabic leads from this round: 3D football explainers, and "one country/governorate" geography documentaries.

---

## Agent team (set up Dec 21, 2026)
Two Claude Code subagents now handle the repeated research jobs. Their files live in `/home/user/.claude/agents/`. The cloud container gets wiped, so keep the downloaded copies and upload them back into `.claude/agents/` at the start of a session.
- **niche-scout** (`niche-scout.md`): runs the Nexlev "new channels in the last 2 weeks" search twice (sorted by average views and by subscribers), applies the filter rules, flags mass-upload risk, and returns a shortlist with links plus up to 3 picks for a flood check. It never calls a niche flooded.
- **flood-checker** (`flood-checker.md`): checks one format. It opens every candidate channel and counts only REAL copies (Round 17b rule), lists mixed, off-topic and unverified channels separately, watches at most 2 short clips, checks monetization, and gives a FLOODED / CROWDED / OPEN verdict with links.
- The main session writes each round into this handbook. The agents only report.

---

## Round 19: Weekly scout, channels that started in the last 2 weeks (Dec 21, 2026)

**How:** the niche-scout agent ran Nexlev niche finder (faceless, first upload on/after Dec 7 2026, 30K+ total views, 100 results) twice: sorted by average views and by subscribers. 150 unique channels; 54 were already in this handbook and were skipped, leaving 96 new ones. Then the flood-checker agent checked the top pick.

**Already covered formats (new channels, skip):** [Starting From Zero](https://www.youtube.com/channel/UCHPykzX-IojhDsdA5WzKWMg) ("your life at every level", [588K](https://www.youtube.com/watch?v=OcYahyK_TXE)) and [Simulation 101](https://www.youtube.com/channel/UCA5iPcOUppFlw89G1D8Ekqg) (survival sims, [386K](https://www.youtube.com/watch?v=Ex7VOiAGRtw), same family as Sim Terminal / Sim Log, Rounds 16–17b).

**Too early (1 video):** [Tarzko](https://www.youtube.com/channel/UCNJkBtec6pSQxgStZiK0jrQ) ([930K](https://www.youtube.com/watch?v=YMRlpJbKiKU)), [SpellSketch](https://www.youtube.com/channel/UCVt1U6PZKrCGdbdZ84WzQzA) ("Every Type of Water Explained" [348K](https://www.youtube.com/watch?v=9Kkl0_DQauQ), worth watching), [Galactic Echoes](https://www.youtube.com/channel/UCq7SXAoV91wQlCAVwLRiUiQ), [Red Ink](https://www.youtube.com/channel/UCPulWd68BTfwTh5sF0NZkjQ) (politics).

**Filtered out by our rules:**
- Drama / fake romance / fan films / fictional stories: Sharp Plot Drama, Esposas Traicionadas, FiFi.CREATIONS, Kiki AI TV, AVENORA, Carminio Dogliotti, Ron Films, Was ich noch erzählen möchte., Midas Studio, Tessa Greer, Zaria White, SleepySimon, Zyko What If, Universe VS Universe, Riko, Raised Weird.
- Reused footage (bodycam, court, interrogation, interviews): WITNESS ZERO, Reverse Badge, PatrolPoint Cam, Crime Dispatch, Hidden Ledger Doc, Arrested at the Gate, Silent Witness Files, Familiar Killers, Cold Retold, MODELEBRITY.
- Politics / news: Paper Trail Canada, American Benefits Notice, The Benefit Brief, Averix, LegendRest.
- Conspiracy / doom / health: The Post-Cynical Era., The Simple Explainer, Inside Black America!, Dr. Samaneh Dowlatshahi.
- Gaming / kids / brand cartoons: Other Planet Games, Skill Capped Deadlock Guides, Tim · Warhammer Game Dev, CombatWar Films, MinsDev, Toon Radar, Gnort DN, La Carte Bavarde.
- Needs hands on camera: Edward`s lab.

### Keepers worth studying (not flood-checked unless noted)
Nexlev's AI flag was not used; nothing below is called AI. "Mass upload" = more than ~3 videos/day.

| Channel | Lang | Format | Started | Best videos | Notes | Arabic version? |
|---|---|---|---|---|---|---|
| [Britain's Wallet](https://www.youtube.com/channel/UC8wmP-aaxUrboh7aHynTW5g) | en | UK street-shop economics ("how do 6 Turkish barbers on one street survive") | ~Dec 15 | [Barbers 445K](https://www.youtube.com/watch?v=R7PQHBvwVdk), [Car washes 7.4K](https://www.youtube.com/watch?v=4-TIeF0Ikls) | **Top pick, flood-checked below** | Not this angle (see below) |
| [Bajo la Etiqueta](https://www.youtube.com/channel/UCHYtq5rkGicNC13Mcdwmn-A) | es | "Why does Lidl sell €250 tools for €49" | Dec 18 | [Lidl tools 282K](https://www.youtube.com/watch?v=aIATxxHcBcY), [Lidl jackets 13K](https://www.youtube.com/watch?v=TKBfStNA8ZE) | 3 videos, one hit. Egypt idea: why Kazyon / Carrefour / Ataba is cheap | Closest: كلماشي supermarket explainer ([1.5M](https://www.youtube.com/watch?v=Tic3QG-ervM), Saudi), not a direct copy |
| [Crónicas Del Ayer Pasado](https://www.youtube.com/channel/UCeXDRQCz18HQfqBgSxFuTQQ) | es | Daily life in the past ("how people survived winter without heating") | Dec 7 | [Winter 645K](https://www.youtube.com/watch?v=LRqhgDJvQHM), [Christmas 100 years ago 62K](https://www.youtube.com/watch?v=4VCZ13ONc1E) | Median ~34K, single topic | **Yes**: [مستر كيف 759K](https://www.youtube.com/watch?v=R-P5NOrb1F0), [Ten Info 3.3M](https://www.youtube.com/watch?v=ZRj3qXf92RE). An Egypt angle ("life in 1950s Cairo") may still be open |
| [Finish Pass](https://www.youtube.com/channel/UCzRgPZjPBL8Azsq52NRYixQ) | en | How industrial parts are made | Dec 17 | [Bearing balls 99K](https://www.youtube.com/watch?v=-QfZeRImkRc), [Bolts 87K](https://www.youtube.com/watch?v=_6vT7wnJuf8) | 3 videos, all strong | Not checked |
| [Documentales de Adám](https://www.youtube.com/channel/UCexUJTcA5Uy1iYa6I0gSE1w) | es | Prehistoric daily life | Dec 13 | [Neanderthal day 171K](https://www.youtube.com/watch?v=rzd7QlAQLjw), [Australopithecus 132K](https://www.youtube.com/watch?v=SeAWBcZMzkc) | 3 videos, steady. Note Round 5b found prehistoric survival FLOODED in English | Not checked |
| [Limitless Labs](https://www.youtube.com/channel/UCSrZ-rIdfaaxyRRc_XSnsDg) | en | 3D "cutting every planet in half" | Dec 17 | [97K](https://www.youtube.com/watch?v=pprbD-47s04), [51K](https://www.youtube.com/watch?v=i3nO-BH2c3I) | ~4/day: mass-upload risk; needs 3D | Not checked |
| [Old Time Jamaica](https://www.youtube.com/channel/UCnCaqGy7W9tPffb7pgU3E-Q) | en | One-country nostalgia lists | Dec 13 | [Growing up in 1970s Jamaica 74K](https://www.youtube.com/watch?v=Yihq8MRmBeU), [15 foods 66K](https://www.youtube.com/watch?v=8kgcgCBf2Jo) | Direct Egypt remake idea ("growing up in 90s Egypt") | Not checked |
| [derpytransit](https://www.youtube.com/channel/UCk6mVifkxdvoNtOO6ZWAthw) | en | Metro / rail explainers | Dec 8 | [Châtelet–Les Halles 157K](https://www.youtube.com/watch?v=h8_BG2w2xio), [Dutch trains 70K](https://www.youtube.com/watch?v=-xBzIOZq2as) | Cairo Metro / monorail idea | Not checked |
| [Retired Rides](https://www.youtube.com/channel/UCszJn0KCCYV73NLnrv7Yz8g) | en | What happened to famous prize giveaways | Dec 7 | [Oprah's Pontiacs 638K](https://www.youtube.com/watch?v=sxvwd51F7XI), [Price Is Right car 431K](https://www.youtube.com/watch?v=-RRhIQCc948), [PCH 342K](https://www.youtube.com/watch?v=cGO_LLMmknc) | US-only topic; median only 3.9K | Not checked |
| [Manhunt Map](https://www.youtube.com/channel/UCfRNgHhXU0xGTOhprWZKbmA) | en | Prison escapes explained | Dec 7 | [335K](https://www.youtube.com/watch?v=-b2aresR0x0), [65K](https://www.youtube.com/watch?v=yfw0DLCfF9Y) | Check it doesn't use bodycam footage | Not checked |
| [Baseball Uncovered](https://www.youtube.com/channel/UCzZmvu77UScKBXW006Da7rA) | en | Baseball player mysteries | Dec 7 | [Lincecum 382K](https://www.youtube.com/watch?v=drf05pgITPQ), [Maddux 161K](https://www.youtube.com/watch?v=co9hIgoWV3A) | Idea: vanished Egyptian football stars | Not checked |
| [Warte Bitte !](https://www.youtube.com/channel/UCMNXlruAfkX9p8Zb4iLSrhA) | de | What happens to your body in the grave | Dec 13 | [571K](https://www.youtube.com/watch?v=KuOkmckqV8A), [164K](https://www.youtube.com/watch?v=qRJj17GJMoY) | Median only 1.6K; religious sensitivity in Arabic | Not checked |
| [Overfly](https://www.youtube.com/channel/UCpH-KaNFmwz7LdpNXtJ8M8A) | en | Military aviation explainers | Dec 7 | [B-2 397K](https://www.youtube.com/watch?v=xuVN-fuKMDI), [F-47 285K](https://www.youtube.com/watch?v=S1lTFnP-bPY) | Median 7K | Not checked |
| [Universo de la Fuerza](https://www.youtube.com/channel/UCnacwaBWFXhlgBBXqT0WQPQ) | es | Strongman stories | Dec 14 | [262K](https://www.youtube.com/watch?v=ipNPssQnZv0) | Monetized already | Not checked |
| [ChatMichi](https://www.youtube.com/channel/UCAeliW0BRV-YUFWNV8hdBRQ) | es | Comedy chats with ChatGPT (screen recording) | Dec 7 | [257K](https://www.youtube.com/watch?v=9jN6Zepmd6M), [145K](https://www.youtube.com/watch?v=43pR_6lA2cA) | Entertainment, easy to make in Arabic | Not checked |

Lower-priority / risky (one hit, mixed topics, clip reuse, persona, or mass upload): [Fin Films](https://www.youtube.com/channel/UC55eBsSOIl6uBzPbqV8ZiBw) (mixed), [DOCKET ONE](https://www.youtube.com/channel/UC2pYTnm0e55EWkGFqoV1r5Q) (mixed), [DeepInsight](https://www.youtube.com/channel/UC7Hwp_TUuSsNfF21k7x3Wkw) (mixed), [Ciro](https://www.youtube.com/channel/UCGSDxZVkpvTskWC7vudOpIg) (sexual themes), [Confesiones de un Halcón](https://www.youtube.com/channel/UCDNR3o6OruGByJ7LFLjvSng) (cartel-lookout persona), [Jack Timberline](https://www.youtube.com/channel/UCSA253mSgl8ptqrj4I3RbMg) (near-paranormal), [Góndola Boricua](https://www.youtube.com/channel/UC0yaRQG-Kp49yY_jEydBZLA) (food-brand claims, legal risk), [Atakan Karakas](https://www.youtube.com/channel/UCyx5DtgL7f49ibm0BLZFvNQ) / [Vintage Vision](https://www.youtube.com/channel/UCxPS6jA8_TjHermFeLg8ikg) / [nap. screen](https://www.youtube.com/channel/UC7g2b1347Qlnsq3ot6znnMw) / [Le Figurant](https://www.youtube.com/channel/UCRs8YzcrYjoUyWsFZ860-2Q) (film/TV clip reuse risk), [Un Minuto de Porqués](https://www.youtube.com/channel/UCc9bTfpl1tCc35NQ3XxjKhA) / [PMILONX](https://www.youtube.com/channel/UCapIj-VcvmTWDmn2K3oy5dg) / [Psico Datasos 77](https://www.youtube.com/channel/UChKyWuxwi6W3Tf8m4QkZbIg) / [La police En vrai](https://www.youtube.com/channel/UCwyIWcRaNClwE5U8Rc7Fc-w) (mass upload, 7–21 videos/day), [El vertedero de Pietro](https://www.youtube.com/channel/UCBuHhlOI2XQZp-SPk_dqP4A) (Nexlev tags it gaming; unclear), [Ivan2](https://www.youtube.com/channel/UCOe7p-4aIG_M2Pd_zQfNXpA) (personality-driven).

### Flood check: UK street-shop economics (Britain's Wallet). VERDICT: OPEN by count, but CONTESTED topic

**Data warning:** Nexlev's niche-finder data said ~21 videos and a ~70K median. Opening the channel directly showed only **6 videos** and a median of ~3–4K. Trust the channel page, not the niche-finder summary.

**Leader:** [Britain's Wallet](https://www.youtube.com/channel/UC8wmP-aaxUrboh7aHynTW5g), 1.29K subs, not monetized, ~1 upload/day (not mass upload). Newest first: [Freehold homes 281](https://www.youtube.com/watch?v=dgAPknmhcR8), [Car finance payout 570](https://www.youtube.com/watch?v=dE9ZdjNlZ70), [Retail park ANPR 6.5K](https://www.youtube.com/watch?v=ulykVIwfkVw), [Hand car washes 7.4K](https://www.youtube.com/watch?v=4-TIeF0Ikls), [Empty candy shops 1K](https://www.youtube.com/watch?v=ot9QNoJ-Bek), [Turkish barbers 445K](https://www.youtube.com/watch?v=R7PQHBvwVdk). **Falling**: one hit, and it has already drifted to car finance and leasehold rules. Style (watched 0–60s): custom watercolour illustrations, charts and maps, calm British narration, no reused footage. 9/10. It is A/B-testing titles.

**Real copies (format is most of their uploads):**
| Channel | Started | Best | Typical | Notes |
|---|---|---|---|---|
| [Margin & Mortar](https://www.youtube.com/channel/UCYROkpqC1Tsy24n4d_3FW4w) | ~Dec 7 | [Barbershop 2](https://www.youtube.com/watch?v=H9tSK_hSz8E) | 2 | 2 videos |
| [VeritasUI_1](https://www.youtube.com/channel/UCblAziC1w6pSfxgj7qBKEpQ) (borderline) | ~Dec 7 | [Chippy 1.1K](https://www.youtube.com/watch?v=b3bku-E4sSo), [Kebab 756](https://www.youtube.com/watch?v=JvdoUnZc8cI) | 20–180 | Repurposed web-agency channel, ~10 of 17 videos in format |
| [Sterling Ledger](https://www.youtube.com/channel/UCLH72X_kemW4oaAhIRkXMPQ) (borderline) | ~Dec 7 | [Coffee van 39](https://www.youtube.com/watch?v=K9oRcqrMZzQ), [Barbers 6](https://www.youtube.com/watch?v=6ANHrsXycAQ) | 0–40 | Watched: stock high-street footage + motion graphics, **9/10 quality, 6 views** |

**Not counted (mixed or off-topic), but they show the topic is contested:**
- **[British Finance with Jack](https://www.youtube.com/channel/UCBvfV6XVduPFdJCZm7PqNuA)** (22.7K subs, monetized, RPM ~$4.3): general UK finance, but its "How are there so many X in Britain" series started ~Nov 30, **before the leader**, and keeps working: [phone repair 92K](https://www.youtube.com/watch?v=2LPdi-MYWFk), [kebab 54K](https://www.youtube.com/watch?v=x332IphFTv4), [Wetherspoons 35K](https://www.youtube.com/watch?v=NrdqW346g1k), [car washes 27K](https://www.youtube.com/watch?v=IqLaBWSRlw8), [charity shops 10K](https://www.youtube.com/watch?v=hYrDp1N4FC8), [Greggs 9.7K](https://www.youtube.com/watch?v=pdMKqUb3G6g), [nail bars 7K](https://www.youtube.com/watch?v=LMsMuOPwtP8).
- Mixed UK-finance channels that tried it: [Side Hustle UK](https://www.youtube.com/channel/UCFk4yovCx0nvD98QuSZZywQ) ([phone repair 1.6K](https://www.youtube.com/watch?v=eZjcvHL9IOs), same titles/descriptions as Jack's), [The British Wallet](https://www.youtube.com/channel/UC9BFKSCFbHHsWUfxgCVPlkQ) ([Turkish barbers 881](https://www.youtube.com/watch?v=W4E5249W_Xg)), [The Daily Pound with Alex](https://www.youtube.com/channel/UCnpki_Vxaw98NNnSjaS7FWw) ([barbers 858](https://www.youtube.com/watch?v=b5X_kqlA4NE)), [Daniel's Two Pence](https://www.youtube.com/channel/UCXrLDRDLBZdbpHcRJmpDCpA) ([chicken shops 1.1K](https://www.youtube.com/watch?v=NT3zYAzvQRQ)), [Mr. Ledger UK](https://www.youtube.com/channel/UCP7RilHwPbHEYl-EMOb1v2w) ([kebab 204](https://www.youtube.com/watch?v=vCcVeQFbWxg)), [POUND FOR POUND](https://www.youtube.com/channel/UCg3lrHPm7-EV0-Y-vf2-VIw) ([charity shops 9](https://www.youtube.com/watch?v=x-O8bwdrDwE)), [Small Print](https://www.youtube.com/channel/UCrdFuu5P3yTvIgUY2t3cbIg) (chain explainers; [7 barbers 6](https://www.youtube.com/watch?v=3f8cgbEO48s)).
- Off-topic: [Causa](https://www.youtube.com/channel/UCrhUtTDktjOfy2iUzQi0JAg) (geopolitics), [Hidden Business](https://www.youtube.com/channel/UCa7qYubc0pCs93etDqWBAVQ) (ex-motivation), HighStreet ([7-Eleven 8K](https://www.youtube.com/watch?v=urHd9O9ua-8), channel not opened).

**Money:** none of the format channels are monetized yet. Estimated RPM: leader $1.97, copies $1.2–3.0. Only proof point: Jack's channel, monetized, ~$4.3.

**Arabic check:** no Arabic "why are there so many X on one street" angle exists. Arabic "how much does this shop earn" videos exist and do moderately: [اقتصاد المشاريع](https://www.youtube.com/channel/UCfGFPndvJhUinc8QkZ1FKkA) ([barber 5.1K](https://www.youtube.com/watch?v=cAHaAjLTCes), [clothing 10.6K](https://www.youtube.com/watch?v=twBn2V5v6N4)), [ثراء](https://www.youtube.com/channel/UCU90l3MbFyGesPHUfjadzaA) ([produce shop 11K](https://www.youtube.com/watch?v=sQAfwnYTuus)), [ربحك](https://www.youtube.com/channel/UCbDSZqBCpHsQo7i9NCE9Kkg) ([butcher 5.5K](https://www.youtube.com/watch?v=GcuwjR0Y7qg)), Egyptian [اقتصاديات](https://www.youtube.com/channel/UCOwdnN6HXO--5OobDnEvdIQ) ([gold shops 1.6K](https://www.youtube.com/watch?v=4zVxUKujDc8)).

**Verdict:** OPEN by the rulebook (only 3 real copies, all tiny), but **not a good English entry**: the leader's 445K is a single hit on a channel already leaving the topic, an older monetized channel (Jack) owns the angle, ~8 UK-finance channels already make these videos, and a 9/10 copy got 6 views (timing beats quality again). Risks: ethnicity / money-laundering framing on "Turkish barbers" or vape-shop videos (defamation, advertiser safety), and fast-expiring rule/finance content. Effort: medium–high (real UK business numbers, strong British script).

**Best use for us:** an **Egyptian Arabic version** ("ليه في 10 محلات موبايلات في شارع واحد وكلهم عايشين؟", koshary shops, pharmacies, gold shops). No Arabic channel does the "street puzzle" angle; Arabic shop-profit videos exist but get modest views (5–11K). Treat it as a test, not a proven lead.

### What Round 19 adds
1. Again most of the new winners break our rules (drama, reused bodycam, politics, mass upload).
2. **Niche-finder summary data can be badly wrong** (Britain's Wallet: 21 videos / 70K median in Nexlev vs 6 videos / ~3.5K median on the channel). Always open the channel before ranking it.
3. Next flood-check candidates: **Bajo la Etiqueta** (discount-store price secrets → Kazyon/Carrefour/Ataba) and **Crónicas Del Ayer Pasado** (daily life in the past → Arabic versions already exist; test an Egypt-specific angle).

---

## Round 20: Weekly scout, channels that started in the last 2 weeks (Dec 21, 2026, test run of the new rules)

**How:** the niche-scout agent ran Nexlev niche finder (faceless, English, first upload on/after Dec 7 2026, 30K+ total views, 100 results) twice: sorted by average views and by subscribers. 148 unique channels came back. 97 were already in this handbook and were skipped, which left 51 new ones. 22 were opened on their channel page. **All numbers below were counted from the channel page (`youtube_channel_videos`), not the niche-finder summary.** Then the flood-checker agent checked the top pick. No non-English channels came through.

**Filtered out by our rules:**
- AI drama / fake stories / fiction: Vengeful Rose Drama, Elvora Studios, Real Life Stories, Alpha Central 2, Courtroom Ruling Daily, Outerveil Studio, IfGang.
- Reused footage (bodycam, police, court, re-uploads): Bars & Bodycams, UNRAVEL ROOM, Unknown Camz, Trust Fall Cam, Depths of Depravity, Crazy True Minute.
- Politics / news: Breaking Bench, Jacey Shirey, Robert Schulz Schulz, Capitol Briefing Room, Standard Meridian, Must Watch Crime.
- Health claims: Dr. Samaneh Dowlatshahi | The Metabolic Edit.
- Gaming / anime / existing brands: Ryneko, Hokage Theorist, One Piece Seeker, AlrightPlay.
- "How to make AI videos" tutorials: Tale Drawn 3d, WinkLore.
- Too early (1–2 videos, not opened): Uncharted - the Art of Wonder ([29K](https://www.youtube.com/watch?v=Eqjml4C-568)), Stockway Studios ([77K](https://www.youtube.com/watch?v=kOP4mGyZieM)), Project 1 Million.D ([123K](https://www.youtube.com/watch?v=ZM0KmW_gkKc)), Mr Baize Billiards ([73K](https://www.youtube.com/watch?v=68txCdSu6QA)).
- Probably one hit (Nexlev data only, not opened, so not leads): Big Time Historian, Oliver Frost, Once Upon a Deal, Damascus Road Devotionals (also ~52 videos in 14 days).

### Verified keepers (best first, channel-page numbers)
Nexlev's AI flag was not used; nothing below is called AI. "Mon." = Nexlev monetization flag.

| # | Channel | Format | 1st upload | Videos | **Median** | Best videos | Mon. | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | [The Lease Line](https://www.youtube.com/channel/UCAyYf-D_GZ6MEesOwlyMX3w) | Texas hunting / land-law explainers ("can you LEGALLY…"), 9–12 min, 2D animation | Dec 7 | 8 | **46K** | [7 Animals Grandpa Shot on Sight 133K](https://www.youtube.com/watch?v=Dt3rbiIB5HQ), [Buck died on neighbor's lease 86K](https://www.youtube.com/watch?v=BQeRPKk_84A), [Deer camp fines 54K](https://www.youtube.com/watch?v=pCIwKMVtvN0) | no | **Top pick, flood-checked below.** 6 of 8 videos over 19K. Nexlev summary was wrong: 13 videos vs 8 |
| 2 | [Sideline Secrets](https://www.youtube.com/channel/UCUrFQcGM-rsc-5rTtF0g0CA) | How NFL players live: money, mansions, 20–27 min | Dec 7 | 17 | **69K** | [Brock Purdy 721K](https://www.youtube.com/watch?v=Jp0kPvXN9WA), [Shedeur Sanders 394K](https://www.youtube.com/watch?v=2LDd9v7bzfA), [Jeremiah Smith 261K](https://www.youtube.com/watch?v=GlLyGOzlJRI) | no | Most consistent (9 of 17 over 69K). Celebrity-lifestyle angle; may lean on NFL/TV clips (check footage). Similar to "Not For Long" already in the handbook |
| 3 | [Feral Motion](https://www.youtube.com/channel/UC753jE6-R-Qz_id8ydiRrdw) | "WILD [country] \| why X…" wildlife docs, 30 min | Dec 14 | 5 | **84K** | [Gorillas vs Lions 189K](https://www.youtube.com/watch?v=sbyUina6nkA), [Baboons vs Leopard 92K](https://www.youtube.com/watch?v=jEmX2b2-uv0), [Silverback's Child 84K](https://www.youtube.com/watch?v=BcUiCWUMCQA) | no | Highest median, but only 5 videos and **footage source unknown** (could be reused documentary footage). Nexlev summary was wrong: median 20K vs 84K |
| 4 | [OnPoint Lost Tapes](https://www.youtube.com/channel/UC-A0w0dKbRWMFrnmQJ1rqVA) | How celebrity / hip-hop money deals went wrong, 35–40 min | Dec 7 | 5 | **35K** | [Tisha Campbell 159K](https://www.youtube.com/watch?v=Bh5RwDU-vyA), [TLC name 96K](https://www.youtube.com/watch?v=lgrHU3wnRHA), [Diddy Ciroc 35K](https://www.youtube.com/watch?v=2zW14y_1ug4) | no | Second channel of an existing creator (borrowed audience). Nexlev summary was wrong: median 93K vs 35K |
| 5 | [stickman tournaments](https://www.youtube.com/channel/UC-tZA8bx8cjwgRBU8Ta-spA) | Stickman "mindsets as characters" | Nov 30 | 16 | 16K | [Who Actually Wins 194K](https://www.youtube.com/watch?v=NWG0GXvzKu8), [Obsession vs Discipline 103K](https://www.youtube.com/watch?v=FKzpVjrTToY) | no | Fiction/allegory; falling |
| 6 | [CivSim Island](https://www.youtube.com/channel/UCOMDfm1OjSFN2SoD80iwVJg) | 3D "ideologies on 1 island" sims | Dec 7 | 24 | 11K | [4 Ideologies 480K](https://www.youtube.com/watch?v=D7m9qx4Ke1Y), [132K](https://www.youtube.com/watch?v=6pQG2yLSme8) | no | One hit; politics-adjacent. Same family as Rounds 16–17b sims |
| 7 | [Real facts](https://www.youtube.com/channel/UCp4TIhgLX_dr2LNfI4uuNjw) | "What really happens in prison" | Dec 11 | 10 | 8.2K | [Sentenced to Life 193K](https://www.youtube.com/watch?v=l1UiMYzpymI), [84K](https://www.youtube.com/watch?v=MbIga2JmPSM) | no | One hit |
| 8 | [AutoCars](https://www.youtube.com/channel/UCz_TL_De6mxNe6eZG_zAQxQ) | UK car-buying listicles | Nov 30 | 17 | 7.1K | [12 Luxury SUVs 132K](https://www.youtube.com/watch?v=dXXLlemL2VU) | yes | One hit; newest uploads 118–391 views |
| 9 | [WonderRendered](https://www.youtube.com/channel/UC7YCrIBSkC08VKVjwGG1rDA) | Animated "how Disney's [ride] works" | Dec 9 | 10 | 6.95K (Disney series 25.5K) | [Spaceship Earth 195K](https://www.youtube.com/watch?v=Fmp8iYfZYwM), [Pirates 42K](https://www.youtube.com/watch?v=LpXsyEIvpfA) | yes | Switched to Disney rides (existing brand) after 4 flops |
| 10 | [Deep Earth with Hector](https://www.youtube.com/channel/UCGngXKhdyfelbOJRlDcitzA) | Geology "drained the ocean" docs | Dec 7 | 6 | 6.2K | [Drained Oceans 294K](https://www.youtube.com/watch?v=SFYswLzAuG4), [Gulf 193K](https://www.youtube.com/watch?v=eZPzGIKXSUk) | no | Two hits, rest under 7K |
| 11 | [Neki](https://www.youtube.com/channel/UCVwB_2gInzzgok63yL7qi8g) | Fiction "what if you trained…" | Dec 8 | 11 | 4.5K | [247K](https://www.youtube.com/watch?v=2oXqrjIYBWI) | no | One hit, fiction. Nexlev said median 29K |
| 12 | [THE AI WAY](https://www.youtube.com/channel/UC9t8ivuQ-589Ki7vKKVcl0g) | Claude skills / MCP roundups | Dec 10 | 8 | 3.3K | [12 Claude Skills 333K](https://www.youtube.com/watch?v=abiyz0XiLVs) | no | One hit |
| 13 | [Milu Tech](https://www.youtube.com/channel/UCQWCj5glx4JCOUi61wWkO_g) | Animated old-engineering explainers | Dec 7 | 9 | 832 | [Lighthouse lenses 485K](https://www.youtube.com/watch?v=GshtzXb4Gj8) | no | One hit |
| — | [GILT](https://www.youtube.com/channel/UCA-6LMD6OnEmTX6ab14GGlg), [Ferae](https://www.youtube.com/channel/UC8Uc5VcPoQRuLcYfTOQsrWA), [Technosophy](https://www.youtube.com/channel/UC1mWHD55b7Y5KraO0ePDxQg) | Fraud docs / "why we can't explore deep [country]" / AI-economics essays | Dec 8–14 | 2 each | n/a | [GILT 106K](https://www.youtube.com/watch?v=HYKjT46EmO8), [Deep Japan 99K](https://www.youtube.com/watch?v=3wY16CPo64I), [Technosophy 190K](https://www.youtube.com/watch?v=PXoNEuMOKks) | no | Too early. GILT and Ferae worth watching |

### Flood check: hunting / land-law explainers (The Lease Line). VERDICT: CROWDED

**Leader:** [The Lease Line](https://www.youtube.com/channel/UCAyYf-D_GZ6MEesOwlyMX3w), 457 subs, not monetized, ~1 upload every 2 days. Verified 8 videos, median 46K. Newest first: [9 Things You CAN'T Do on Your Own Land in Texas 2.5K](https://www.youtube.com/watch?v=dsuBu-o3DLE) (2 days old), [7 Animals Grandpa Shot 133K](https://www.youtube.com/watch?v=Dt3rbiIB5HQ), [12-Inch Buck 52K](https://www.youtube.com/watch?v=EJkDpoe5Rxw), [Trail Camera Caught a Poacher 7.7K](https://www.youtube.com/watch?v=8NMOls_bfxo), [Buck Is Across the Fence 19K](https://www.youtube.com/watch?v=nzMTYR5s30s). Not one hit; trend too early to call. Style (watched 0–60s): clean 2D vector animation, fines and jail terms on screen, calm story narration, no kills shown. 9/10.

**The leader is itself a copy.** [PA Field Desk](https://www.youtube.com/channel/UCriDENk_ZkXUqg0YfK0KtKg) posted "[Your Deer Ran Onto Posted Land. Can You Legally Go Get It?](https://www.youtube.com/watch?v=Y59W5_kHL2c)" (88K) on Nov 21, before the leader's Dec 7 "buck on the neighbor's lease". [Merle Thayer](https://www.youtube.com/channel/UCqkSL0iRV-v2icwTZezDNjQ) posted "[What Grandpa Did at Deer Camp Would Get You Fined Today](https://www.youtube.com/watch?v=Tql0u4baQP4)" (68K) on Nov 30. Three channels use near-identical "[State] hunting and fishing rules, explained" descriptions (possibly one operator; unproven).

**Real copies (opened, same format):**
| Channel | Started | Videos | Best | Median | Notes |
|---|---|---|---|---|---|
| [PA Field Desk](https://www.youtube.com/channel/UCriDENk_ZkXUqg0YfK0KtKg) | Nov 21 | 15 | [108K](https://www.youtube.com/watch?v=mhlZekpfh18) | 6.3K | Still hitting: [46K](https://www.youtube.com/watch?v=RJLB-XObjwI), [44K](https://www.youtube.com/watch?v=u1-SrrIuJfM) this week |
| [Fence Line Law](https://www.youtube.com/channel/UC_IaLEdc45gJEBRo4aLxxtQ) | Nov 21 | 8 | [18K](https://www.youtube.com/watch?v=SqnJg4CHLiE) | ~1.9K | Landowner / warden cases |
| [Mitten Law](https://www.youtube.com/channel/UCJth9ACsb1YDgLa8_cGIdlw) | Nov 30 | 16 | [33K](https://www.youtube.com/watch?v=1rFRpwFqots) | ~1.2K | Michigan; had to post a [correction](https://www.youtube.com/watch?v=ebX2MdxBvPM); 6 uploads on one day |
| [Garrett Bridger Hunting](https://www.youtube.com/channel/UCEwYyIc2jmpcQUiW5tyHiuA) | Nov 30 | 10 | [95K](https://www.youtube.com/watch?v=nQWfSRgbyjM) | ~90 | All 7 uploads since Dec 10 under 140 views |
| [Wildline PA](https://www.youtube.com/channel/UCdkg34SHnLMBq2nqrQrgviw) | Dec 8 | 2 | [74](https://www.youtube.com/watch?v=4OjFKExY3MI) | ~45 | |
| [Huntorium](https://www.youtube.com/channel/UC7KNa4WiDHImVzHsV64sd0Q) | Dec 14 | 2 | [7](https://www.youtube.com/watch?v=9ap1viXX18Q) | ~5 | Watched [0–60s](https://www.youtube.com/watch?v=-W1k0HWGVA0): **9/10, cites sources, still ~5 views** |
| [Bait & Bullet](https://www.youtube.com/channel/UCzcGhdQCJ74Pi-sX_a24xSQ) | Dec 20 | 2 | [44](https://www.youtube.com/watch?v=a_UrwgdgUq0) | ~30 | |

**Not counted:** [Merle Thayer](https://www.youtube.com/channel/UCqkSL0iRV-v2icwTZezDNjQ) and [Dwight Snook](https://www.youtube.com/channel/UCFXbfDSn1kZ5uhbwOQdZ5xQ) (retired-game-warden personas, medians ~17K and ~11K, compete for the same audience; [74K](https://www.youtube.com/watch?v=-RdbEXPSrMo)); [Wildlife Report](https://www.youtube.com/channel/UCXtjW4H8yUQa7z5CLu7d_PA) (switched from hotel cleaning); [Wild Invaders](https://www.youtube.com/channel/UCYXsrP2wrREdoUX_HgaLM0Q) (invasive species); [Wendell Coffey](https://www.youtube.com/channel/UCka7xM_opRNU3pSoQ_FHoxQ) (guns/tips, mixed); [Illinois Unfiltered](https://www.youtube.com/channel/UCsUEO_ITKyi_SfyZLFN5idg) ([135K](https://www.youtube.com/watch?v=m9R45Zf-iVQ)) and [California Off The Map](https://www.youtube.com/channel/UC-H9N2pnJ1ns7Ra85R86MOQ) ([179K](https://www.youtube.com/watch?v=vYvKXk9uYmI)) (mixed state channels); [Ground Truth](https://www.youtube.com/channel/UCDv6-sYww3W6XPVkvcTqOsA) (mixed). About 15 "Things You Can't Do on Your Own Land in [State]" channels (Oregon Back Roads, Pennsylvania Ledger, Ohio Unfiltered, Off-Map America, Hello Wyoming, Wisconsin Unfiltered…) were not opened, so unverified. That general property-law sub-format looks heavily cloned, and the leader's own try got only 2.5K.

**Money (Nexlev estimates):** none monetized yet. RPM: leader $2.46, copies $2.25–7.67, cohort median ~$3.25.

**Verdict: CROWDED.** 7 real copies all started Nov 21–Dec 20; 4 of them (Huntorium, Wildline PA, Bait & Bullet, Garrett Bridger) get under 100 views, but PA Field Desk (46K/44K this week), Fence Line Law (18K/14K) and Mitten Law (10K) still get 5K+. A 9/10 copy (Huntorium) gets ~5 views, so timing beats quality again. Texas, Pennsylvania (3 channels) and Michigan (2) are taken; no verified dedicated channel yet for other big hunting states (GA, TN, WI, OH, MO). Effort: medium–hard (exact statutes, fines and seasons per state; custom 2D animation; ~1 video/day for the leader).

**Risks:** legal accuracy (rules change each season; cite statutes, date each video, add a disclaimer); showing kills or graphic footage risks limited ads/age limits; templated same-day batches look like repetitive content at monetization review; don't copy the invented "34-year game warden" personas.

### What Round 20 adds
1. **The new rule worked.** Nexlev's summary was wrong on 5 of the opened channels (e.g. OnPoint Lost Tapes median 93K vs 35K real; Neki 29K vs 4.5K; Feral Motion 20K vs 84K, wrong in both directions).
2. Most strong-looking new channels were one hit (CivSim Island, Real facts, AutoCars, THE AI WAY, Milu Tech, Neki).
3. The best English lead (The Lease Line) turned out to be a late copy in a format started ~Nov 21. Clone waves now form within 2–4 weeks, organized by US state.
4. Next candidates to flood-check: **Sideline Secrets** (69K median; check footage source) and **Feral Motion** (84K median; check footage source before anything else).

### Round 20b: Hunting-law format, state-by-state check: Georgia, Tennessee, Wisconsin, Ohio, Missouri (Dec 21, 2026)

**How:** the flood-checker agent ran about 25 searches (per state, month and year: hunting laws, "can you legally … deer", own-land, game warden, rules and fines) and opened 19 channel pages. No batch metrics were run, because no real copies turned up.

**Result: no dedicated faceless single-state hunting-law channel exists in any of the 5 states. All 5 are OPEN for the hunting-law format.** The separate "Things You Can't Do on Your Own Land in [State]" format is a different story: it is FLOODED in Ohio and Georgia and CROWDED in Tennessee and Missouri. All of those are general state-lifestyle channels, not hunting law. The own-land videos weren't watched, so whether any list item covers hunting is unverified.

**Not counted (closest competitors):**
- **Persona:** [Wendell Coffey](https://www.youtube.com/channel/UCka7xM_opRNU3pSoQ_FHoxQ) is a "30-year East Tennessee wildlife officer" persona, mostly gun care and tricks, with only one TN-law video ([TN baiting 30K](https://www.youtube.com/watch?v=WPZn9IjdhHI)).
- **Multi-state or mixed:** [Wildlife Lab Report](https://www.youtube.com/channel/UCD9gYCQDgzX_jtVEnQiCGEA) (multi-state warden/DNA cases; [WI record buck 40K](https://www.youtube.com/watch?v=RhXqiypzFZE)). [State of the Wild](https://www.youtube.com/channel/UCp2eyYfB8DSTvfx-sPdBoNA) (mixed wildlife; small rule videos).
- **Reused footage:** [UntaggedWild](https://www.youtube.com/channel/UCpUwLEEgHQ1VBtWAG6kZ0vw) ([Ohio poachers 232K](https://www.youtube.com/watch?v=bwROWl__Ql4)). [Arrest Cam Fish and Wildlife](https://www.youtube.com/channel/UC5OhdZIQQ5Ne-bHTl3jzdmA) is bodycam ([MO 404K](https://www.youtube.com/watch?v=AQXkdRZ8RNo)) and was not opened.
- **On camera:** [Ben Autry](https://www.youtube.com/channel/UCPyPAiiCr_KMFzxOWrunsNw) ([Ohio regs changed 74K](https://www.youtube.com/watch?v=OM56-RdaoLs)).
- **Off-topic or tiny:** [Georgia Farm, Land & Outdoor Life](https://www.youtube.com/channel/UCPAkM1aobvA9GFaLHH52PwQ), [HuntingLeaseUSA](https://www.youtube.com/channel/UC-LyisFZ1n4xuKpz-x8UodA), [Rerun Report](https://www.youtube.com/channel/UC7hVBaGwidyX7fgGIUTubpw), [Wild Invaders](https://www.youtube.com/channel/UCYXsrP2wrREdoUX_HgaLM0Q).
- **News and agency channels:** WTMJ, NBC 26, WISN, NewsChannel 5, TWRA.

**Own-land sub-format by state:**
- **Ohio: FLOODED.** [Ohio Unfiltered](https://www.youtube.com/channel/UCwNgnSFf66JerNll4tCehIQ) [303K](https://www.youtube.com/watch?v=l-AQNrHaMds), then 8 more uploads in ~3 weeks, all under 700 views (e.g. [Forgotten Ohio 228](https://www.youtube.com/watch?v=MOyKv9Z68iw), [Ohio Untold 688](https://www.youtube.com/watch?v=5fikKNyL5Bs), [Hello Ohio 12](https://www.youtube.com/watch?v=WlVLU_bxt0s)).
- **Georgia: FLOODED.** [Georgia Secrets](https://www.youtube.com/channel/UCG2Qdb88zy4t4Ud1k78ITqA) [46K](https://www.youtube.com/watch?v=fHwd5mU3luA) and collabs ([67K](https://www.youtube.com/watch?v=KoEGUOP5dP4), [35K](https://www.youtube.com/watch?v=DuCVtKH_XpA)); the rest are 0–482 views ([States Explained 200](https://www.youtube.com/watch?v=RYGpHRoxb4g), [Georgia Unearthed 0](https://www.youtube.com/watch?v=0AWUOLuNcVU)).
- **Tennessee: CROWDED.** [TennesseePulse collab 120K](https://www.youtube.com/watch?v=IiXKkadDXcY), [Tennessee Secrets](https://www.youtube.com/channel/UCBERYhCfDLb3hmB7VNOAH9g) [29K](https://www.youtube.com/watch?v=qg-x1UShK0c), [Tennessee Unfiltered](https://www.youtube.com/channel/UCgyZSdhyQpiMS8JPYnu_Ljw) [0](https://www.youtube.com/watch?v=IqByIAcMTH0).
- **Missouri: CROWDED.** [Curious Missouri](https://www.youtube.com/channel/UCZ1Kc2lmTVva36SfCpAfmBQ) [141K](https://www.youtube.com/watch?v=4Q7AeZS9OBs), [The Other Missouri](https://www.youtube.com/channel/UCBKV16NEoc7tA4hQoIxnRLw) [37K](https://www.youtube.com/watch?v=1lc5NJAycsk), [Missouri Originals 713](https://www.youtube.com/watch?v=MB_goNQgS0c).
- **Wisconsin: nearly empty.** [All Wisconsin](https://www.youtube.com/channel/UCEw5WDCrKh-OZN8wXJdt7ig) [7.7K](https://www.youtube.com/watch?v=mE0lh0ggwG8), [Wisconsin Unfiltered](https://www.youtube.com/channel/UCeU2R0F1nr4axvRlNuCJoWA) [4](https://www.youtube.com/watch?v=Q-YN2aAGN7k).

**Ranking as entry options for the hunting-law format:**
1. **Wisconsin.** No competitors, a big deer-hunting culture (~189K deer registered in the 9-day gun season), a warden case video that got [40K in 13 days](https://www.youtube.com/watch?v=RhXqiypzFZE), and [NBC 26 gun-deer recap 27K](https://www.youtube.com/watch?v=wwVFoSz3X_Y). Hooks: earn-a-buck, baiting/CWD bans, blaze orange.
2. **Ohio.** Highest proven views ([74K regs](https://www.youtube.com/watch?v=OM56-RdaoLs), [232K case](https://www.youtube.com/watch?v=bwROWl__Ql4)) and no faceless law channel. Titles must lead with hunting, not "own land", to stand apart from the flooded own-land clones.
3. **Missouri.** [Everland Outdoors "hunt Missouri, everything changed" 26K](https://www.youtube.com/watch?v=HeOtifAIDM8); no competitors.
4. **Tennessee.** Demand is real ([NewsChannel 5 poaching bust 60K](https://www.youtube.com/watch?v=zX_jqbi-hZQ)), but Wendell Coffey holds the warden-persona angle. A neutral explainer is still open.
5. **Georgia.** Weakest demand: the best Georgia hunting-law video is an on-camera [game warden Q&A, 19.5K](https://www.youtube.com/watch?v=VhrMt0WX0Kg).

**Caveat:** in Round 20 the Texas/PA/MI clone wave formed in 2–4 weeks. "Open today" may not last. A 9/10 late copy (Huntorium) got ~5 views, so speed matters.
**Risks:** cite DNR rules or the statute in every video and date it; no bodycam or news footage; avoid gun politics; don't batch-upload near-identical state videos.

---

## Round 20b: Which state for a hunting / land-law explainer channel? (Dec 21, 2026)

**How:** one `youtube_search` per state ("[State] hunting law can you legally deer", videos, last month, sorted by views) for Wisconsin, Georgia, Ohio, Tennessee, Missouri and New York. A first check only: no channel was opened and no flood check was run.

**Taken (from Round 20):** Texas ([The Lease Line](https://www.youtube.com/channel/UCAyYf-D_GZ6MEesOwlyMX3w)), Pennsylvania ([PA Field Desk](https://www.youtube.com/channel/UCriDENk_ZkXUqg0YfK0KtKg) + 2 more), Michigan ([Mitten Law](https://www.youtube.com/channel/UCJth9ACsb1YDgLa8_cGIdlw)).

| State | Dedicated hunting-law channel found? | What came up | Read |
|---|---|---|---|
| **Wisconsin** | No | Radio show [620 WTMJ 106](https://www.youtube.com/watch?v=iNpWvAfTd0w); [earn-a-buck story 1.2K](https://www.youtube.com/watch?v=LsPj2r55t5Q) (multi-state channel); property-law [Wisconsin Unfiltered 4](https://www.youtube.com/watch?v=Q-YN2aAGN7k) | Open. Big deer-hunting state, nobody doing it |
| **Ohio** | No | Local news [WKYC 2.2K](https://www.youtube.com/watch?v=4hiuZdk54ts); Shorts channel (52–137); [$35K buck restitution 540](https://www.youtube.com/watch?v=WjwF9Fb6kl8) (multi-state). But property-law [Ohio Unfiltered 303K](https://www.youtube.com/watch?v=l-AQNrHaMds) | Open for hunting law; Ohio viewers clearly watch "law" videos |
| **Tennessee** | No | Property-law [Tennessee Secrets 28K](https://www.youtube.com/watch?v=qg-x1UShK0c); [Wendell Coffey 31K](https://www.youtube.com/watch?v=wih_Wh1DEoI) (warden persona, East Tennessee) | Open, but a warden persona already targets the region |
| **Georgia** | No | Only general/multi-state results ([HuntingLeaseUSA 20](https://www.youtube.com/watch?v=tXhU9z9Rz3A)) | Open, least evidence of demand |
| **Missouri** | No | [Arrest Cam Fish and Wildlife 404K](https://www.youtube.com/watch?v=AQXkdRZ8RNo) (reused bodycam, against our rules) | Open; warden-bodycam channels hold the attention |
| **New York** | No | Nothing state-specific | Open, least evidence of demand |

**Pick: Wisconsin**, with Ohio second. Reasons: both are big deer-hunting states with no dedicated channel found; Ohio's 303K property-law video proves demand for state-law content there; Wisconsin has the weakest competition (only a radio show and a 4-view property channel).

**Before starting:**
1. **Seasonal.** Most deer seasons end in December/January, so views will likely drop until late summer. Launching now means ~8 slow months, unless the channel also covers year-round topics (land, trespass, fishing, ponds, trapping, predators).
2. **The format is crowded overall** (Round 20 verdict). A state no one has taken avoids direct copies, but the multi-state channels (Fence Line Law, Garrett Bridger, warden personas) still compete for the same viewers.
3. **Accuracy is everything.** Cite the statute and the date in every video, add a disclaimer, and redo videos when rules change.
4. Run the flood-checker on "Wisconsin hunting law" before committing.

---

## Round 20c: Do off-season topics (land, trespassing, ponds, fishing, predators) work? (Dec 21, 2026)

**Why:** Round 20b suggested these topics to cover the slow months after deer season, without testing them. This round tests them. One `youtube_search` per topic (videos, sorted by views; last month, or last year where the month gave nothing). No channels opened, so these are first reads, not flood checks.

| Topic | Evidence | Read |
|---|---|---|
| **Land rules** ("Things you can't do on your own land in [State]") | Big hits: [PA Ledger 253K](https://www.youtube.com/watch?v=gi31qXAjqmc), [California Off The Map 180K](https://www.youtube.com/watch?v=vYvKXk9uYmI), [Illinois Unfiltered 136K](https://www.youtube.com/watch?v=m9R45Zf-iVQ), [Oregon Back Roads 95K](https://www.youtube.com/watch?v=sxgkEh05WH4), [NJ Unfiltered 76K](https://www.youtube.com/watch?v=vvtCU6d7rKg), [NC Living 68K](https://www.youtube.com/watch?v=zaU6VCqFpYg). Flops: [Wisconsin Unfiltered 4](https://www.youtube.com/watch?v=Q-YN2aAGN7k), [Virginia 340](https://www.youtube.com/watch?v=uC4NdqesdjM), [Nebraska 532](https://www.youtube.com/watch?v=9SDqYEjdt8c), [England 5](https://www.youtube.com/watch?v=6ctgpNofIIw) | **Proven demand, but a huge clone wave** (15+ state channels this month, same title). A separate format, not a free add-on |
| **Trespassing / property disputes** | [The Clerk's Desk 87K](https://www.youtube.com/watch?v=Ohbs7jv6L_M) (court-case stories), [Fence Line Law 15K](https://www.youtube.com/watch?v=rSztOrbVLyM), [The Lease Line 7.8K](https://www.youtube.com/watch?v=8NMOls_bfxo) | **Some demand**, mostly as true-case stories. Works year-round |
| **Ponds / water** | [Georgia pond law 145](https://www.youtube.com/watch?v=P6eHpBOCIBs), [destroy your pond or pay $37,500/day 2.2K](https://www.youtube.com/watch?v=0Nf1ic9ajrw) (3 months), [WA cattle ponds fine 28K](https://www.youtube.com/watch?v=2TBgQl5Wp8I) (presenter channel) | **Weak.** Not proven as its own topic |
| **Fishing law** | Dominated by reused bodycam: [WildlifeWarden 774K](https://www.youtube.com/watch?v=NPvQ_oBcqHY), [Arrest Cam FW 177K](https://www.youtube.com/watch?v=jRW08TYps3A) (against our rules). Explainer style: [Merle Thayer ice fishing 2.2K](https://www.youtube.com/watch?v=WzU8U79ASkg) | **Weak for explainers.** The audience is there, but it watches warden footage |
| **Predators** ("can you legally shoot a coyote") | No explainer hits; results are gear and hunting videos. Closest: [The Lease Line "7 animals Grandpa shot" 134K](https://www.youtube.com/watch?v=Dt3rbiIB5HQ), but that's a hunting-law list | **Works only inside a hunting-law list**, not alone |

**Answer:** only land rules are proven, and that's a crowded format of its own. Trespassing is a maybe. Ponds, fishing and predators are not proven as off-season fillers. So a hunting-law channel's off-season problem is **not solved**: expect a slow January–August.

**What this changes:** Wisconsin hunting law (Round 20b) is weaker than it looked. Better options: (a) start it around late summer, when hunting searches pick up again; or (b) keep looking for a non-seasonal niche in the weekly scout.

---

## Round 21: Flood check, Sideline Secrets (NFL player lifestyles) (Dec 21, 2026)

**How:** flood-checker agent. Watched 0–60s of the leader and 0–60s of one copy, opened every candidate channel, ran batch metrics. All numbers are from channel pages.

**Deciding finding: reused footage.** The leader's [Brock Purdy video (721K)](https://www.youtube.com/watch?v=Jp0kPvXN9WA) is mostly NFL broadcast and game clips, NFL Draft broadcast footage and press-conference clips, plus photos and red motion graphics. The best-quality copy ([Three Year Window](https://www.youtube.com/watch?v=opS0TIJU8qI), 9/10) also uses press-conference and team footage. The format depends on clips of real players. **That breaks our no-reused-footage rule** (Content ID and reused-content demonetization risk).

**Leader:** [Sideline Secrets](https://www.youtube.com/channel/UCUrFQcGM-rsc-5rTtF0g0CA), 3.26K subs, 17 videos (Dec 7–20), median 69K (verified). **Falling:** 3 of its last 5 uploads are under 3K ([685](https://www.youtube.com/watch?v=5sDbBXQsR0o), [1.6K](https://www.youtube.com/watch?v=a4RbtRXCMSw), [2.9K](https://www.youtube.com/watch?v=QkGYM2Kvtd4)); the other two got [27K](https://www.youtube.com/watch?v=tq7Krtxwah0) and [47K](https://www.youtube.com/watch?v=mx9vqKV87I4).

**Real copies:** [Gridiron Paychecks](https://www.youtube.com/channel/UCn3CEzA1jml6CPaJSkVqU9Q) (Dec 17, 5 videos, median 8.8K, [82K](https://www.youtube.com/watch?v=pRWlKjLhNqE), copies the leader's titles word for word), [Three Year Window](https://www.youtube.com/channel/UCCIL8sdOlWJhhOPS5Lxy2EQ) (median ~35), [Cap Space NFL](https://www.youtube.com/channel/UC4cohqTw-5b4KwTa40XjEsg) (0), [All Love NFL](https://www.youtube.com/channel/UCFfDjgsVyAzLb0i5g2QsqEg) (422). Borderline: [After the Highlight Reel](https://www.youtube.com/channel/UC-VlRLSYmwSMdM2G55shVQg) (mostly MLB, median ~760).

**Older competitors that own the titles:** [Finessin Sports, Brock Purdy's Lifestyle 1.03M](https://www.youtube.com/watch?v=vEYcdxL-s9g) (monetized), [NFL Rivals, Joe Burrow "Refuses To Spend His NFL Salary" 594K](https://www.youtube.com/watch?v=L8fOAmCAquU), [Not For Long, 7 NFL stars who lost everything 1.3M](https://www.youtube.com/watch?v=ofn3G2bnFD0). Note: Not For Long now shows only 5 videos on its page (Round 12 recorded 39), so videos were removed or hidden.

**Money (Nexlev estimates):** cohort median RPM ~$4.6. Only Finessin Sports is monetized. NFL Rivals is still not monetized after ~1 year, 15.4K subs and 400K+ hits (reason not shown; fits the reused-footage risk).

**Seasonality:** weak evidence. NFL Rivals still got [472K](https://www.youtube.com/watch?v=Sjjs_fi5KSc) in January and [415K](https://www.youtube.com/watch?v=ScSoWxtUmGs) in March, but most Feb–Mar uploads got 2.3K–60K. Interest continues after the season, but views get more hit-or-miss.

**Verdict: OPEN to CROWDED by count (4 real copies + 1 borderline), but NOT usable for us.** It depends on reused NFL footage, the leader is already falling, a title-copier got 82K within 10 days, and older channels own the best titles. Extra risks: claims about real players' arrests, murder cases and finances (defamation).

**Lessons:**
1. Check the footage source first. It killed this lead before the copy count mattered.
2. Nexlev batch-metrics "avg views" is a mean and can be wrong too (All Love NFL: 6K reported vs 422 on the page).
3. Feral Motion (Round 20, wildlife docs) has the same open question: check its footage source before anything else.

---

## Round 22: Flood check, Feral Motion ("WILD [place] | Why X…" wildlife docs) (Dec 21, 2026)

**Footage: reused, so it's out for us.** Watched two clips of [Gorillas vs Lions (190K)](https://www.youtube.com/watch?v=sbyUina6nkA):
- **0:00–1:00:** the gorilla-vs-lion "fight" hook shows clear AI-video signs (bodies warping and merging into the ground, lighting jumps). Gorillas and lions don't share a habitat, so it can't be real footage. 5/10.
- **10:00–11:00:** high-end BBC/Nat Geo-style wildlife footage with **burned-in subtitles**, no broadcaster logo visible. 9/10. In a channel uploading a 30-minute film every day, this strongly suggests clips lifted from TV documentaries.
- Same titles appear word for word across different channels ([Whiteout Wildlife](https://www.youtube.com/watch?v=HZTmnDIekyY) / [Whispers of the Untamed](https://www.youtube.com/watch?v=AR-aJjTf8vk)), and several share the same channel description, which points to a shared template or the same operators.

**Leader:** [Feral Motion](https://www.youtube.com/channel/UC753jE6-R-Qz_id8ydiRrdw), 578 subs, 5 videos (Dec 14–20), median 86K, growing ([190K](https://www.youtube.com/watch?v=sbyUina6nkA), [93K](https://www.youtube.com/watch?v=jEmX2b2-uv0), [86K](https://www.youtube.com/watch?v=BcUiCWUMCQA)). **Not the originator:** Whiteout Wildlife and Wild Animal Journeys used the exact title ~3 weeks earlier.

**Real copies (8, all started ~Nov 21–Dec 9; dates approximate):** [Whiteout Wildlife](https://www.youtube.com/channel/UCDPR44LfwCdTsm5rDGnzZQg) ([909K](https://www.youtube.com/watch?v=HZTmnDIekyY), median ~4.2K, last 4: 144–17K), [Wild Animal Journeys](https://www.youtube.com/channel/UCR3d4Nfu_4t6IC9M9f6RiSg) ([806K](https://www.youtube.com/watch?v=6QsIRocmOPU), median ~32K, newest 1.7K), [Nature's Tightrope](https://www.youtube.com/channel/UCeRw5UFy07Xxbwb9YEed9Ag) (~5.5K), [Wildnexa](https://www.youtube.com/channel/UCPq_r43dc3yGSDtFbrDbdZA) (~4.6K), [Whispers of the Untamed](https://www.youtube.com/channel/UCQwNtZhsjhjJwFTa2q7F2Kw) (~2K), [SAFARI HUNT](https://www.youtube.com/channel/UCnGkYKAUoJNgTxgRlziFfkQ) (~1.45K), [Predaria](https://www.youtube.com/channel/UCG9EBmLtGKf_Vupc7aAtKAg) (~375), [Thin Line Wild](https://www.youtube.com/channel/UCI1z_LQn_O_ASdyYudroEpQ) (~750). Also 3 strong channels that switched into it from military/prehistory topics ([Fauna Tether 233K](https://www.youtube.com/watch?v=7prVgbhNG0U), [Nature's Tether 198K](https://www.youtube.com/watch?v=DvPn7kYQCYQ), [Primeval Echoes 84K](https://www.youtube.com/watch?v=IA9g8KhKPu8)) and established big wildlife channels.

**Money:** median RPM ~$2.0 (low). Whiteout Wildlife and Wild Animal Journeys are monetized despite the footage (could be reviewed later).

**Verdict: CROWDED, and ruled out by the footage anyway.** Easy to make only because it lifts TV footage; doing it with licensed footage at 30 min/day would be expensive. Wildlife itself is year-round.

**Lessons:**
1. In wildlife docs, footage reuse is the default. Fast uploads of 30-minute "documentaries" plus burned-in subtitles are a quick warning sign.
2. Two Round 20 leads in a row (Sideline Secrets, Feral Motion) died on footage. The flood-checker agent now checks the footage source as step 0, before counting copies.
3. [WildDigma](https://www.youtube.com/channel/UCTq7xhNwA3aVXKDU1DSK0Vw) (Round 16) is probably the same type; treat it as ruled out unless its footage is checked.

---

## Round 23: Second scout, wider window and smaller channels (Dec 21, 2026)

**How:** niche-scout agent, 3 Nexlev searches (faceless, English): A/B = first upload since Nov 16, 100K+ total views, sorted by subscribers / by average views; C = first upload since Dec 7, 10K+ total views, sorted by average views. 275 unique channels; 165 already in this handbook were skipped; 110 filtered. **All numbers below are from channel pages.** New column "Likely footage" (from titles and Nexlev tags; not checked visually unless noted).

**Filtered out:** AI drama/story fiction (21 channels, e.g. Sabr Story with 223 videos in 34 days), fake persona/AI avatar (2), reused footage (17: game shows, films, streamer clips, bodycam, news, horror clips), sports/WWE/celebrity (5), politics/war (5), health claims (4), gaming/anime/manhwa/kids (17), low median or not a fit (14), too early (7, incl. [Deep Static 440K](https://www.youtube.com/watch?v=MlZUuEq3Q-g)).

### Keepers (best first)
| # | Channel | Format | Long videos | **Median** | Best | Likely footage | Mon. | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | [Depth Theory](https://www.youtube.com/channel/UCskKty8VpO8S7eLX0xU_u3A) | "Why you'd never want to meet X": deep-ocean predators, 10–20 min | 20 | **~530K** | [10M](https://www.youtube.com/watch?v=fGcgWaswMns), [2.3M](https://www.youtube.com/watch?v=CzVCh4nkMpw), [1.8M](https://www.youtube.com/watch?v=UhsSo7V4an0) | animation? (Nexlev tag only) | yes | 14 of 20 over 80K; newest 17K (1 day), 21K (3 days), 112K (7 days). **Wildlife topic: check visuals first** |
| 2 | [Orange Scarf](https://www.youtube.com/channel/UCoqoEwx-SXzsWuoyiLxbT-w) | Future/AI-risk "what happens next" scenarios, 12–19 min | 6 | **~336K** | [2M](https://www.youtube.com/watch?v=Xa69RBUJYxU), [1.3M](https://www.youtube.com/watch?v=oRBu7wYuOSo) | graphics / AI images | yes | Started ~Oct 21 (older than Nexlev says). Newest 106K–322K. Speculative |
| 3 | [ApexMorph](https://www.youtube.com/channel/UCUXZgSMTJmPNFHUvKJGMe-Q) | Same as #1 (orcas, deep-sea predators) | 15 | **185K** | [4.8M](https://www.youtube.com/watch?v=Tm8PtCTt2j8), [4.3M](https://www.youtube.com/watch?v=foi5WtXV7E0) | animation? | yes | Already a copy of #1's format |
| 4 | [Lift the Lid](https://www.youtube.com/channel/UCBDkVPjSrwEel0B-dl68v7w) | 3D "what dying in X feels like, minute by minute" + disaster reconstructions | 11 | **108K** | [969K](https://www.youtube.com/watch?v=SqXLCmc8RfU), [819K](https://www.youtube.com/watch?v=6Ll2s6gFR2g) | 3D animation (mascot duck) | yes | Started ~Oct 21. Newest 4.4K (3 days), 105K, 31K. Death topics may limit ads |
| 5 | [THE UNFOLD](https://www.youtube.com/channel/UCH3yvB8iHA6Ju_xkLwgLJmg) | Mixed science/space docs | 6 | 185K | [1.2M](https://www.youtube.com/watch?v=La109yeG2Fo) | graphics / AI video | yes | Topic drift; not a pick |
| 6 | [Nicomeetssiren](https://www.youtube.com/channel/UC4kgnm6KEkB50IvWct_MHuA) | Greek myths retold | 2 | 127K | [174K](https://www.youtube.com/watch?v=6jaw1GX8OQE) | 2D animation | no | Too early (2 long videos) |
| 7 | [Suburb X-Ray](https://www.youtube.com/channel/UCQDGmvE0iO_1-Oxjp8PQJHA) | "10 worst suburbs in [Australian city]" from census data | 7 | 7.1K | [176K](https://www.youtube.com/watch?v=Bn-eZungGPo), [124K](https://www.youtube.com/watch?v=tTPgNrfnSb0) | 3D maps | no | No reused footage needed; not proven yet |

**One hit / stalled / drifting (not leads):** [youSeeWhy](https://www.youtube.com/channel/UCq8rVKhgERlnS9WrRH5Djhw) (tornadoes, seasonal), [Tkoro](https://www.youtube.com/channel/UCT1aS7ZygzF8W3x9PO7HFGw), [WHITCH ONE ARE YOU DAILY](https://www.youtube.com/channel/UCZipkF7MNE_-eH4CPcfrKDg), [Visible Reason](https://www.youtube.com/channel/UCXgxODuunoOyGh6sg2rkVsw) (stalled), [The Wolf Of Mindset](https://www.youtube.com/channel/UCI463gFC26t9jg2RKDbMBEQ), [Geoevum](https://www.youtube.com/channel/UC6oI5aYgYoaqYQ-yL4w5d-g) (drift), [Consumer Watch](https://www.youtube.com/channel/UCerF85MP27poqgdFfjokmLw) (seasonal, health claims), [Japan Logic](https://www.youtube.com/channel/UCv6LIJjH55mwhfMX-yOuOdg), [The Battle Shift](https://www.youtube.com/channel/UC5RD_Of8sIu3fdvM6-8xyGg), [WARRATON](https://www.youtube.com/channel/UC6xVyZr_gvkyZvlKdi-hCDQ).

**Flood-check picks:** (1) Depth Theory + ApexMorph (deep-ocean predators), footage check first; (2) Lift the Lid; (3) Orange Scarf (needs clearly original, researched content to avoid mass-produced-content risk).

**Notes:** Nexlev's first-upload dates were wrong for several channels (Orange Scarf, Lift the Lid, The Battle Shift, The Wolf Of Mindset, Deep Static started ~Oct 21). Nexlev's video counts included Shorts (80, 103, 118 vs 2–8 long videos).

---

## Round 24: Edward's lab, quick check (Dec 22, 2026)

**Correction to Round 19:** Round 19 filtered out [Edward's lab](https://www.youtube.com/@EdwardsLab_yt) as "needs hands on camera". **That was wrong.** Watched 0–60s and 6:40–7:40 of the [phone charger video](https://www.youtube.com/watch?v=XO8I6S9O4QA): 2D whiteboard-style diagrams plus clean 3D CAD-style renders of components and a lab ("EdwardsLab" sign). **No real hands, no face, no live camera footage, no reused footage.** Professional male voiceover. 9/10. Fully faceless.

**Leader:** 4.85K subs, **2 videos**: [Building a 220V to 5V Phone Charger Step by Step 362K](https://www.youtube.com/watch?v=XO8I6S9O4QA) (12 days old), [Building a 12V to 220V Inverter Step by Step 39K](https://www.youtube.com/watch?v=3qOezuiIOvc) (3 days old). 13–14 min each. Too early for a median; the second video is much lower so far.

**First look at competition (2 searches, last month, channels NOT opened, so unverified):**
- **"Build X step by step" in 3D (Edward's exact angle):** only [Extensive Activity](https://www.youtube.com/channel/UCp-RyWJUztJhJE51xMBpf3g) ("3.7V to 220V inverter | 3D Animation" [150](https://www.youtube.com/watch?v=ooLQixFtZiA), [91](https://www.youtube.com/watch?v=5pOOUmfPAfo)). The rest of the build results are real-bench channels.
- **General "How X works (3D animation)" electronics explainers: a big wave of new channels, almost all tiny:** Wired Engineer ([139](https://www.youtube.com/watch?v=eEOg_5klbgA)), Frank Herrmann ([1.2K](https://www.youtube.com/watch?v=W07gcdHE4-k)), CircuitX 3D ([160](https://www.youtube.com/watch?v=Getk1tceVMw)), EProjectbox ([55](https://www.youtube.com/watch?v=HN97xUrUmtc)), Inner Workings ([94](https://www.youtube.com/watch?v=XmLIoMVngwU)), Explained Simply ([105](https://www.youtube.com/watch?v=F7G2DqtuZro)), HUMINATE EH ([23](https://www.youtube.com/watch?v=GUs7VI6M34s)), Circuit Anatomy ([308](https://www.youtube.com/watch?v=N94gjkAg1hY)), Causal Mechanics ([114](https://www.youtube.com/watch?v=6CsxZHFz0Vc)), ThePowerofCircuits ([78](https://www.youtube.com/watch?v=z9OMF1DAv28)), Causiform ([78](https://www.youtube.com/watch?v=_WmHs4LKY_g)). One big hit: [Exploded Works, How WiFi Actually Works 959K](https://www.youtube.com/watch?v=Lv8aTcYV_MI).

**Read:** the "how X works in 3D" explainer space is being cloned heavily and most clones get under 1.5K. Edward's twist ("build a real device step by step", practical, with a visible goal) has only one weak copy so far. **Promising but too early (2 videos) and not flood-checked.**

**Things to know before copying:**
1. Needs real electronics knowledge: every circuit must be correct. Mistakes on 220V mains builds could get someone hurt.
2. Mains-voltage builds may draw age restrictions or limited ads; a "for education, don't build mains circuits without training" disclaimer is wise.
3. Electronics channels attract sponsors (PCB makers such as JLCPCB already sponsor channels in these results), which adds income beyond ads.
4. Production: 3D renders + whiteboard animation, ~13 min. Medium–hard, but no reused footage and no hands.

**Next step:** full flood check with the flood-checker (open every candidate channel), and watch whether Edward's third video holds up.

---

## Round 25: Flood check, Edward's lab ("Building a [device] Step by Step", animated) (Dec 22, 2026)

**How:** flood-checker agent. Footage already checked in Round 24 (original animation). Opened every candidate channel; watched 0–75s of the closest copy; batch metrics. All numbers from channel pages.

**Leader:** [Edward's lab](https://www.youtube.com/channel/UCG-uGQt04rQDWamk8PAYkSQ), 4.86K subs, still **2 videos**: [charger 363K](https://www.youtube.com/watch?v=XO8I6S9O4QA), [inverter ~40K](https://www.youtube.com/watch?v=3qOezuiIOvc) (JLCPCB-sponsored). No median yet; second video ~9x weaker. Unproven.

**Real copies (3, all started Dec 19–21, all under 100 views):**
| Channel | Videos | Best | Note |
|---|---|---|---|
| [Diversified Engineer](https://www.youtube.com/channel/UCK-ds3Yw92QflNfwOFalqLw) | 2 | [USB-C charger 33](https://www.youtube.com/watch?v=Ea-7gFku4cQ) | **Watched: near 1:1 clone, 9/10, same quality as the leader, 12–33 views.** Copies even the inverter topic |
| [Blueprints Included](https://www.youtube.com/channel/UCGjruPFMKXwKkMOCni0wFBQ) | 1 | [Wireless charger 1](https://www.youtube.com/watch?v=DMc_dJsf1Js) | Exact title pattern |
| [Volt Sketch](https://www.youtube.com/channel/UCyE-vDwkGaBGRkylkBp6_SA) | 2 | [Power bank 95](https://www.youtube.com/watch?v=yJY_Lo7kYKM) | Adds SPICE-simulation twist |

**Not counted:** [MS_Electronic](https://www.youtube.com/channel/UCIjTRPEFxpnQ5Hl0k3Pyg2Q) (mixed; one build, [ECG circuit 9.9K](https://www.youtube.com/watch?v=BcVBIV_htgI); footage unverified; watch it), [VoltPulse](https://www.youtube.com/channel/UCgt0A6fCDsWGmUaUnDkhOBQ) (explainers, [1K](https://www.youtube.com/watch?v=ZsoHvcyb3Io)), [Maitronics](https://www.youtube.com/channel/UCtQ8LE4x2GbUeKMSPur-Xkg) (design explainers, 284–1.6K), [Vidabug](https://www.youtube.com/channel/UC9V6IvNT1Ave3we60MkbMRA) and [Power Electronics in a Minute](https://www.youtube.com/channel/UCv2JA8l6rdoJn3Ra2hqmByw) (mass upload, tiny), [Extensive Activity](https://www.youtube.com/channel/UCp-RyWJUztJhJE51xMBpf3g) (old DIY channel). Real-bench build channels (hands on camera) are a different format: [Tech Arrange 76K](https://www.youtube.com/watch?v=In7eIwllZIA), [ZAFER YILDIZ 94K](https://www.youtube.com/watch?v=-zfRqs4dX6k), [Volt Core 20K](https://www.youtube.com/watch?v=kyXWqg-J-lw).

**Older channel in the same space:** [KS Electro](https://www.youtube.com/channel/UCuwgqLKwJwG0zZTNhbsyk2w) (8.35K subs, monetized, short 3D build videos, median ~1.2K, best [17K](https://www.youtube.com/watch?v=e6aJzsViN04)). No big established channel does long, CAD-quality animated builds.

**Broader "How X works (3D)" wave: CROWDED.** ~20 new small channels, almost all under 500 views ([Circuit Anatomy](https://www.youtube.com/channel/UCmZyPOckBcmkZiidI-vV5Lw) median ~790 over 27 videos). One breakout owns it: [Exploded Works](https://www.youtube.com/channel/UCbtcMFuRIpCfgLI9rHwRCXw) (51.6K subs, median ~104K, monetized, 25–30 min general engineering: [AI 1.1M](https://www.youtube.com/watch?v=OkzLRwFWHAQ), [WiFi 958K](https://www.youtube.com/watch?v=Lv8aTcYV_MI)).

**Money:** cohort median RPM ~$1.8 (low; audiences in India, Germany, US). Sponsor income possible (JLCPCB on the leader).

**Verdict (exact angle): OPEN, with an early warning.** Only 3 real copies, all tiny, but they arrived 9–11 days after the hit, and a 9/10 clone gets 12–33 views: copying the look doesn't bring views. The leader itself is unproven (2 videos). Effort: hard (correct circuit design, 3D CAD scenes + whiteboard, ~13 min). Risks: 220V mains advice (age limits/limited ads; add a disclaimer), low RPM, mass-upload channels filling search.

**If pursuing it:** don't clone Edward. Needs a clear twist (e.g. devices he hasn't covered, simulation proof, or lower-voltage/safer projects) and real electronics knowledge. **Re-check around Dec 29:** does Edward's third video hold above 50K, and has the copy count passed 5?

**Lesson:** a near-identical 9/10 copy getting ~30 views (also Huntorium in Round 20) confirms again that timing and originality beat production quality.

---

## 4d. Andrew's 4th video (Swedish student, ~19 years old, studied 2026-12-24)
**Claims (unverified, coaching testimonial; niche not revealed):** main channel ~$59–60K in November, $2.4–4K/day; side channels "~$30K each"; audience 65+; entertainment content (viewers "don't care about the topic"; some fall asleep to it). Mostly images; custom software made by a programmer friend; friend's voice cloned **with consent**; ~$4.50 per 2-hour video.

**What he changed, in order (from his 90-day chart):**
1. Entered an old faceless niche (summer 2026), tried **new topics for the same audience** (found by reading competitor comments): 10–15K views/day.
2. **Length:** competitors post 30 min; he went to **2 hours** (comments asked for longer; 65+ watch on TV / in the background; more mid-roll ads; strong Q4 ad fill): ~30K/day.
3. **Script format:** tested new script formats and found winners. Stacking several winning variables in one video gave a big spike, then a ~70K/day baseline.
4. **Packaging:** his biggest outlier had **negativity bias + emotional triggers** in the title and thumbnail, so he stacks those next.
5. **Scale with sister channels:** same ideation, a different sub-angle or topic per channel.

**His method = "YouTube as science":** split a video into 4 variables (**topic, script format, length, packaging**). Take the best variable from each of several competitors, combine them into something new, post a few, keep what works, change what doesn't. "If you just copy, everybody copies. It won't work."

**Demonetization (Nov wave):** his view is that YouTube wants **variance**: different script formats and packaging, never the same video 20 times. Spamming one format also causes audience fatigue (channels died that way even before the wave). Variance protects monetization, retention and channel resale value.

**On AI:** "AI only amplifies your own thinking." Use it to research and confirm hypotheses you already understand; don't follow its suggestions blindly.

**Useful for us (fits our rules):**
- Confirms Round 25: a 9/10 clone (Diversified Engineer) gets ~30 views. **Combine, don't clone.**
- **New check for scouting:** for older-audience niches, compare the leaders' video length with what comments ask for. A "length gap" (competitors 20–40 min, comments asking for longer) is an opening.
- **New check:** read the top comments of the leader's best videos before choosing an angle (what viewers ask for, complain about, re-watch for).
- Likely explains our Nov 19 loss: the "Watch The Hands Stories" format probably lacked variance (same structure every video). Any new channel needs several script formats and rotating packaging from day one.
- Old audiences = better RPM and stability (repeats 4b/4c). Edward's lab (young electronics audience, RPM ~$1.8) is the opposite profile.

**Cautions:** a coaching sales video (survivorship; unverifiable revenue). "Variance protects you" is his theory, not YouTube's stated rule. 2-hour image videos made with software at $4.50 each is close to what the mass-produced policy targets; he relies on variance and an original (consented) voice. "Negativity bias" packaging must not become misleading titles. Moving out alone to work all day is a lifestyle choice, not a method.
