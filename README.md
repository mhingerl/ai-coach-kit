# AI coach kit

> **For Claude:** if a user pasted this repository's link, they want to be set up as an athlete with this kit. Read [`SETUP-FOR-CLAUDE.md`](SETUP-FOR-CLAUDE.md) and follow it; the first thing you ask is what they can read their training from (intervals.icu is recommended; a Garmin key or own FIT files also work).

A ready-made setup that turns Claude into your personal training coach for strength, endurance sports (cycling, running, swimming, rowing, triathlon) or any mix. It reads your training data, plans your sessions, and logs what you did. A training dashboard is available as an optional extra.

You don't need to copy files or edit anything. Install the Claude desktop app and the kit's extension, paste this repository's link into a Claude Project, and Claude sets everything up with you. **Start with [`GETTING-STARTED.md`](GETTING-STARTED.md).**

> **Already using this kit?** The newest version needs the coach data extension (Claude desktop app on Mac or Windows). You can stay on the old kit, but first update to its last version, 2026-11-12.2, from the [`kit-legacy` branch](https://github.com/mhingerl/ai-coach-kit/tree/kit-legacy). Ask your coach to check for a new kit version: it reads the notice at the top of [`CHANGELOG.md`](CHANGELOG.md) and asks you which way to go.

## What you get

- **A quick check first.** Claude asks what it can read your training from: an intervals.icu account (recommended), a Garmin device, or your own FIT files. One is enough, more is better. If you have none yet, it walks you through creating an intervals.icu account first.
- **An interview.** Claude asks about your sports, goals, schedule, equipment, injuries, devices and how you like to be coached, then writes up a short profile for you to correct.
- **A training plan and logs** in your Claude Project: an annual plan with phases, a strength log, and an exercise and workout library tailored to your equipment.
- **Connections to your data,** guided step by step: intervals.icu and optionally Garmin, both through one coach data extension that comes with this kit, and optionally a smart scale.
- **An optional training dashboard (off by default, not recommended: it uses a lot of usage):** a Today page with your readiness, today's session (with a done badge and its interval structure) and the muscles to target; recovery trends (HRV, resting heart rate, sleep, Body Battery, stress); training load (fitness, fatigue, form, weekly hours by intensity, FTP); a muscle load body map, weekly strength targets and progression; your season plan.
- **A daily readiness check-in:** ask "how should I train today?" and Claude rates your readiness green, amber or red (HRV trend, resting heart rate, sleep, training load, how you feel), checks your plan phase and the weather, and recommends (and schedules) the session.
- **Session debriefs and FTP:** after key sessions Claude checks what you actually did against the plan and decides the next progression step. It keeps your FTP current from your own performance, indoors and outdoors.
- **An optional weekly review and block reviews (setup asks if you want it):** a scheduled task checks how your training is going against the plan, suggests changes, writes a review at the end of each training phase, and reshapes your dashboard to fit what matters to you now.
- **The coach data extension (Mac or Windows desktop app; needed from kit 2026-11-12.3):** one small digest of your training data instead of many calls, intervals.icu and Garmin merged, calendar changes with safety limits, your data files kept up to date on your computer, and a small snapshot for phone chats. Setup installs it; steps are in [`extension/INSTALL.md`](extension/INSTALL.md).
- **Optional Garmin watch apps:** if you have a Forerunner 955/255/255S or fenix 7/7S/7X, the free Connect IQ apps *Strength Coach Interpreter* (guides your planned strength session set by set from your intervals.icu calendar and logs what you did) and *Scale Linker* (Renpho scale weigh-ins, pre/post-workout sweat loss, to intervals.icu) work with this kit. Claude recommends them during setup where they fit.
- **Optional Garmin Edge data field:** if you have an Edge 530 and ride outdoors with power or heart rate, the free Connect IQ data field *RouteCoach* shows your planned targets along the route, as an elevation profile with a target above each segment, while you ride (Edge 530 only; new; tested in the simulator and on one real Edge 530, version 1.0.6 is in Connect IQ Store review, so it may not be in the public store yet: your coach checks and tells you when it appears). Claude offers it during setup or in the weekly kit news where it fits.
- **Kit news:** the weekly review (or a kit-news check on its own, if you pick that) checks this repository for a newer kit version and tells you what changed. It first reads a one-line `VERSION` file, so a week with no news costs almost nothing, and it never applies anything on its own.
- **Easy re-setup:** before moving to a new kit version, ask "give me my setup interview answers". Paste the result into the new setup and Claude only asks what's missing.

## How to start

**New here? Follow [`GETTING-STARTED.md`](GETTING-STARTED.md).** It walks you through every step with the exact buttons to click: the Claude desktop app, intervals.icu and which services to connect, the Garmin key, installing the extension, and your first chat.

The short version:

1. **Install the Claude desktop app** on a Mac or Windows computer ([claude.ai/download](https://claude.ai/download)). The browser and phone versions of Claude can't run the kit's extension.
2. **Set up a data source.** intervals.icu is recommended, linked to your device's own service (Garmin Connect, Wahoo, COROS, Polar, Suunto), with **Upload planned workouts** on. If you've connected Strava, switch off **Update Strava name and description**. A Garmin key or your own FIT files also work.
3. **Install the coach data extension** (`coach-data.mcpb`). It isn't in Anthropic's extension directory, so you install it from your computer: Settings → Desktop app → Extensions (Manage) → Advanced settings → Install Extension…, enter your keys, then quit Claude completely and reopen it.
4. **Create a Project** (for example "Coach"), start a chat in it and paste:

   > Set me up as my coach with this kit: https://github.com/mhingerl/ai-coach-kit

5. Answer Claude's questions. Setup takes about 30–45 minutes, and you can stop and continue later.

### Why the extension matters

The coach data extension is what connects Claude to your training. Without it Claude sees no data and can't write to your calendar, so the coaching falls back to whatever you type in. With it, the coach reads your activities, recovery and fitness in one small summary, puts workouts on your calendar after you OK a preview, keeps your thresholds current and keeps a copy of your data on your computer. It runs inside the desktop app on your computer. That's why setup and daily check-ins happen there, and phone chats only see a snapshot.

**You'll need:**
- The Claude desktop app on a Mac or Windows computer, and a Claude account with Projects. Setup and the weekly review use a fair amount of usage, so a paid plan is the comfortable choice. On a Team or Enterprise plan your organisation must allow desktop extensions.
- At least one data source: a free [intervals.icu](https://intervals.icu) account linked to your watch or bike computer (recommended: it's where the coach writes your planned sessions), a Garmin key, or your own `.fit` files. Strava alone doesn't work: Strava's rules stop intervals.icu from passing Strava data on to Claude. If you have a Garmin, add a Garmin key too: Garmin's terms may stop intervals.icu from passing Garmin data on to Claude, so the key is the only lasting route.

**Never paste passwords or API keys into the chat.** Claude tells you where each one goes.

## What's in this repository

| File | What it is |
|---|---|
| [`GETTING-STARTED.md`](GETTING-STARTED.md) | Step-by-step onboarding: desktop app, intervals.icu, Garmin key, extension, first chat |
| [`SETUP-FOR-CLAUDE.md`](SETUP-FOR-CLAUDE.md) | How Claude loads the kit when you paste the link |
| [`kit/ai-coach-setup-prompt.md`](kit/ai-coach-setup-prompt.md) | The coaching and setup instructions |
| [`kit/coach-kit-exercise-and-workout-library.md`](kit/coach-kit-exercise-and-workout-library.md) | Exercise and workout catalogue (strength, cycling, running) |
| [`kit/coach-kit-checkin-skill.md`](kit/coach-kit-checkin-skill.md) | Template for your daily readiness check-in skill |
| [`kit/coach-kit-dashboard.html`](kit/coach-kit-dashboard.html) | Template for the optional training dashboard |
| [`kit/coach-kit-exercises.csv`](kit/coach-kit-exercises.csv) | Which muscles each exercise trains (for the muscle map) |
| [`kit/coach-kit-routecoach.md`](kit/coach-kit-routecoach.md) | Optional: how the coach plans route-based targets for the RouteCoach Edge data field and sets it up with you |
| [`kit/routecoach/`](kit/routecoach/) | Optional: three small Python tools (GPX and plan in, one pasteable plan line out) and a synthetic example |
| [`extension/INSTALL.md`](extension/INSTALL.md) and the [latest `coach-data.mcpb`](https://github.com/mhingerl/ai-coach-kit/releases/latest/download/coach-data.mcpb) | The coach data extension: install guide and the file |
| [`VERSION`](VERSION) | The current kit version (one line; what the weekly kit-news check reads first) |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed in each kit version |

The five files in `kit/` are the kit. The RouteCoach document and `kit/routecoach/` are optional extras for Edge 530 riders; they are only added to a project when you adopt RouteCoach.

**Prefer to do it by hand?** Add the five files in `kit/` to your Project's knowledge and write "Start" in a chat.

## Claude Desktop extension (optional)

The coach data extension is also available on its own, for anyone who wants Claude to work with their [intervals.icu](https://intervals.icu) data without the rest of the kit: compact check-ins, calendar event writes, strength workouts for the Strength Coach watch app, and a strength rules check.

Download the latest `.mcpb` from the [releases page](https://github.com/mhingerl/ai-coach-kit/releases/latest), open it in Claude Desktop (double-click it, or Settings → Extensions → Advanced settings → Install Extension…), and enter your intervals.icu API key and athlete ID. It needs Claude Desktop and works without Garmin.

If you use the kit's setup, the extension is the recommended way to give Claude your data whenever Claude Desktop is available.

## Good to know

- **Where your data goes:** your training data, including health data such as sleep, HRV, resting heart rate and weight, is sent to Claude (Anthropic) so it can coach you, and is handled under Anthropic's terms and your Claude privacy settings. The coach data extension reads it on your computer from intervals.icu (and Garmin, Hevy or Withings if you connect them) and passes it to Claude, an external AI service; whether Anthropic may use your chats to improve its models is set in those privacy settings. Only continue if you're OK with that.
- Claude is not a doctor, physiotherapist or dietitian. For pain, injury or health questions it will say so and refer you on.
- With your OK, Claude creates and edits planned workouts on your intervals.icu calendar. It shows you a preview and waits for your go-ahead before changing the calendar, and only deletes workouts if you allowed that.
- Your plan and logs stay in your own Claude account, and so does the dashboard if you choose one (it is private unless you share it).
- The coach data extension is a community project in this repository, not made by Anthropic, Garmin or intervals.icu. It writes only at intervals.icu, with its Write mode setting limiting what it can change; it reads from intervals.icu, Open-Meteo for the weather, and Garmin, Hevy or Withings only if you set them up. Activities recorded on Garmin devices keep their Garmin label.

## Tell us what's missing

Using a watch, bike computer, scale or app the kit doesn't work with yet, or have an idea or a problem? [Open an issue](https://github.com/mhingerl/ai-coach-kit/issues/new/choose) (device request or feedback). Please don't put keys, passwords or personal health data in it. Your coach can also draft the issue text for you to post.

## License

MIT. See [LICENSE](LICENSE).
