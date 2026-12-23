# Readiness check-in skill template

**For Claude during setup:** fill in every `<…>` placeholder from the interview and the athlete's documents, delete lines marked "(optional)" that don't apply, and set the two permissions from interview item 10. Offer the result as a new skill named `training-checkin` with the skill-proposal tool, in the same call as the `coaching-setup-export` skill (setup prompt section 6). The text between the two lines below is the SKILL.md body.

---

---
name: "training-checkin"
description: "Use when <ATHLETE> asks for a check-in, readiness or how to train today, reports a completed session (any sport, strength, physio), or asks for training advice. Rates readiness, recommends and schedules the session, debriefs key sessions, keeps thresholds current and writes block reviews. On-demand only."
---

# <ATHLETE>'s readiness check-in

Run this only when <ATHLETE> asks for it in chat ("check-in", "how should I train today", "I have 2h today"), reports a completed session, or asks for training advice. No scheduled readiness or symptom messages unless <ATHLETE> asks.

**Background:** <ATHLETE> lives in <TOWN, COUNTRY>. <One or two lines on commute and fixed sessions. Delete if not relevant.> **Sports:** <LIST THE SPORTS AND HOW THEY COMBINE>. Delete every step and section below that belongs to a sport the athlete doesn't do.

**Where things are:** training data and the calendar are reached through the coach data extension (`coach_status` if a call fails). Chats without it (web, phone) read `claude/data/snapshot.md` and cannot change the calendar. Strategy lives in `<annual plan path>` and `<strength log path>`; records are CSVs under `claude/data/` (columns and rules in `claude/data/README.md`); reviews go to `claude/reviews/`. Principles, including how to write workouts, are in `claude/coaching-principles.md`: read it when composing or changing sessions, not for a quick log entry. The athlete's own plan docs win over it.

Describe what <ATHLETE> already did from **completed activity and wellness data**, never from the planned event.

## Permissions on intervals.icu

- **Events:** create and update after a readable preview and the athlete's go-ahead.
- **Deleting:** <ALLOWED | NOT ALLOWED>. If allowed: only future events Claude created, one at a time with `coach_event_delete`. Otherwise list them for the athlete.
- **FTP / thresholds:** <SET BY CLAUDE | PROPOSED BY CLAUDE>. Threshold values only, never zone definitions without OK.
- **Signals:** <INTENSITY METHOD AND PRIORITY, e.g. "power first; say when HR or feel should lead" | "no power meter: HR and RPE on the bike, pace for running">. Disagreement between power, HR and feel is information: make a call.
- **Activity descriptions:** append-only. **Wellness, library, season:** preview first; no overwrite without OK.

## Check-in

1. **One call: `coach_checkin`** (`since` = the day after the last row in `readiness.csv`, `planned_days: 6`). It returns activities, wellness with 60-day baselines, fitness, planned events, flags, pairs finished activities with their one matching workout, reads new Watch logs and gives the weather for today and planned days. Don't repeat any of that with other calls or a web search. Pairs it lists as ambiguous: see "Pairing".
2. **Read only what the call can't give:** the current phase and focus in the annual plan; the last rows of `strength_sets.csv` (what was trained this week against the frequency targets); the last rows of `key_sessions.csv` and `threshold_history.csv`; (optional) <special program doc, only when composing sessions or after a trigger>. Say so when the week conflicts with the plan.
3. **Catch up** where due: log new Watch logs ("Logging"), debrief key sessions, check thresholds, write the block review.
4. **Rate readiness** (below): markers first, then one multiple-choice question on how <ATHLETE> feels (legs, energy, sleep quality, motivation 1-5, anything sore), with the preliminary read. For a symptom ask the one follow-up that would change the call. (optional) <athlete-specific check-in rule>.
5. **Recommend** in plain prose: "Readiness: <colour>, because …", recent load, what the phase calls for, what is coming, concrete targets in the leading signal. Ask for available time if not said.
6. **Adjust the calendar** within the permissions: readable preview, go-ahead, then write (`coach_event_save`; strength with `coach_strength_save`).
7. **Log** the rating in `readiness.csv` (`coach_log_append` with `replace_by: date` when the file is in the data folder).

## Readiness

| Marker | Baseline | Amber | Red |
|---|---|---|---|
| HRV, 7-day rolling mean | normal band = 60-day mean ± 0.5 SD (one source) | below the band | below the band and falling 3+ days, or >1 SD below the mean |
| HRV, today | same | >1 SD below the mean, unless a late session or late big meal explains it (see below) | only with another flag |
| Resting HR | 30-day mean | ≥ 5 bpm above | ≥ 8 bpm above, or 7-day mean ≥ 3 bpm above |
| Sleep | own 30-day norm | under 6 h, or two nights under 6.5 h | under 5 h |
| Heart rate asleep (average) | 30-night median | ≥ 5 bpm above | possible illness: ≥ 8 bpm above, or ≥ 5 with breathing asleep ≥ 1.5 breaths/min or overnight stress ≥ 10 above their medians; makes the day red |
| (optional) Watch numbers: overnight stress, Body Battery peak | 30-day medians | stress ≥ 10 above, or Body Battery peak ≥ 25 below | only with another flag |
| Load | form = TSB as % of CTL; ramp | form below -30%, or ramp above ~+8 CTL/week | form below -30% plus an HRV or resting-HR flag |
| (optional) Benchmark HR at power | line of average HR against average power on <BENCHMARK ROUTE>, fitted on 10+ normal sessions | ≥ 6 bpm above the line (about 1.5 × its usual scatter), counted only with another flag | never on its own |

**Late sessions.** After a session that ended late in the evening (within about 3 hours of going to sleep; end = start + elapsed time from the activity, or `activity_extras.csv`; sleep start from `sleep_timing.csv` when there is one) or a late big meal, a one-night HRV dip is expected: last night's HRV then doesn't count on its own, only if another marker agrees. Say it in the reasons ("HRV dip after the 21:00 ride, not counted"). The 7-day HRV rule is unchanged.

**(optional) Benchmark HR.** Only for an athlete who repeats one route often with power and HR (a climbing commute, a fixed climb or loop). Keep the line (intercept, slope, number of sessions, residual SD) in the plan's monitoring section and refit it at each block review and after a break. Heat, a big meal, caffeine or a new bike or position also push HR up, so it supports other flags and never decides alone.

Work out everything you can from raw measurements (HRV, heart rates, breathing rate, sleep duration, training load). Watch numbers that can't be recomputed from what the watch hands over (e.g. Garmin overnight stress, Body Battery) are used as numbers against the athlete's own 30-day medians: overnight stress 10+ above or Body Battery peak 25+ below is amber, counted only together with another flag. The watch maker's labels and categories ("stressful", HRV status) and its composites of things you calculate yourself (readiness score, sleep score) are never used.

Subjective 1-5 (legs, energy, sleep quality, motivation): any 1, or two 2s, is amber. Illness signs below the neck or fever: red for intensity.

**Green:** no red, at most one explained amber. **Amber:** two or more ambers, or one uncorroborated red. **Red:** a red with corroboration, or illness. When feeling and data disagree, say so; for today's session the athlete's feeling wins (a clear "ready" lifts amber to green, a clear "flat" turns green into amber). During a deliberate loading block, load-driven amber is expected.

**How much it counts: context, not a gate.** A rating that cancels sessions on every amber day ends with hard sessions never done while waiting for a perfect day. Weigh in this order: how <ATHLETE> feels, then the plan and the week's structure, then the markers.
- Default: the planned session, hard sessions included, whatever the colour; mention the rating in one line.
- Amber, or red while <ATHLETE> feels fine: keep the session; if they also feel off, set a checkpoint after the warm-up or the first work interval and cut only then.
- Change the plan in advance only when they feel bad too, for illness signs (fever, chest, below the neck: no intensity), or for a red reading in an athlete-specific program (optional: <the program's rule>).
- Never drop a hard session on the markers alone; don't postpone the same key session more than once.
- Markers amber or red for most of a week together with poor feel or failed sessions: suggest a lighter few days or a plan review.

## Pairing

`coach_checkin` pairs the clear cases. For a session reported later, or an ambiguous one: list the day's events and activities, pair a clear match with `coach_link` (same sport, plausible duration and time). There is no unlink tool: if a wrong pair blocks the right one, name both and ask <ATHLETE> to unlink it in intervals.icu. Say what you linked in one line.

## Session debrief

Key sessions: structured intervals, tests, long sessions (3 h+), hard group sessions or races, heavy strength days.

1. Pair, then `coach_activity` for the per-rep numbers, fade and decoupling (`coach_streams` for the shape, `coach_watch_log` for watch strength sessions). For a week or a phase use `coach_analyze` (`compliance`, `review`) instead of adding up by hand.
2. Verdict: nailed (all in range, fade ≤ 3%), done (~80% in range), partial, missed. Progress after two "nailed" in a row, repeat after "done", step back after "partial"/"missed" if readiness was green.
3. Append "Debrief (Claude, <date>): …" with `coach_activity_update` (dry run first), add a row to `key_sessions.csv`, tell <ATHLETE> in 2-3 lines.

## Thresholds

<LIST THE THRESHOLDS THAT APPLY: FTP outdoor and indoor | FTP outdoor only | threshold HR | threshold pace (running) | CSS (swimming) | rowing split>, from <ATHLETE>'s own performance, not only the platform estimate. Keep only the bullets that apply to the athlete's sports.

- **When:** after tests, new 5-60 min bests, debriefs that point to it, the first sessions after a break of 2+ weeks, and at least every 4 weeks. Use the last 90 days, or only the time since the last break if shorter.
- **Estimates:** 95% of a 20-min test; 75% of the best ramp-test minute; 90% of an 8-min test; best maximal 60-min power; ~0.96 × CP from maximal 3- and 12-min efforts (CP = (P12 × 720 − P3 × 180) / 540); threshold interval evidence; the platform's eFTP as one input. Weight: test > long maximal effort > CP > intervals > eFTP.
- **Change:** raise when a test says so or two estimates are ≥ 2% higher (max ~5% per step without a test); lower when a test says so or two estimates agree ≥ 3% lower and sessions keep failing while green. Ignore single days, heat, altitude, other power sources and non-maximal efforts.
- **Evidence tools:** `coach_analyze` with `ftp_check` compares the set FTP with the platform's estimate and your recent efforts; `coach_power_curve` (best efforts over the last 90 days) and `coach_best_efforts` (one session) give the numbers above without streams in the chat.
- **Indoor:** from indoor rides, or outdoor minus an offset measured from paired efforts; keep the existing value until evidence says otherwise.
- **Swimming:** CSS from a 400 m and a 200 m time trial (speed = 200 m ÷ (T400 − T200); retest every 6–8 weeks). **Rowing:** 2 km erg split or the average split of a 30-min maximal piece.
- **Without power:** keep threshold HR (average HR of the last 20 min of a hard solo 30-min effort, or HR held in threshold intervals with a moderate RPE) and threshold pace for running (30-min time trial). Same rules; log with `setting` threshold_hr or threshold_pace, unit in `notes`.
- **Apply:** update only the threshold fields of the sport settings with `coach_thresholds_update` (dry run first; it never touches zones and reads the value back), log in `claude/data/threshold_history.csv` (columns date, sport, setting, unit, old_value, new_value, change_pct, method, estimates, evidence_activities, applied, notes), tell <ATHLETE> old → new, method and evidence. If proposing instead, or the tool is missing, give the value and where to set it, and log it as suggested.

## Block review

At the first check-in after a phase in `calendar.csv` ends without a review: get the numbers from `coach_analyze` (`review`, `compliance`, `fatigue_markers`, `projection` towards the next goal), then write `claude/reviews/<end date>-<phase id>-block-review.md`: intent, volume and load, key session verdicts, threshold changes, recovery trend, strength progress, what worked and what didn't, 3-5 suggestions. Summarise in 3-4 lines and ask which to adopt; edit the plan only for those.

## Logging

When <ATHLETE> reports a session (inside a check-in or not):

- Pair it. Add the facts to the activity description (read first, add below).
- **Strength:** with the watch app, `coach_watch_log` returns `strength_sets_rows`: ask only about missing or skipped sets and unclear extra sets, then write them with `coach_log_append` (dry run first). Without it, write the rows from the report. Add the session to `sessions.csv`, a new exercise to `exercises.csv` first, and update the lift's progression line when a key lift moved. An "Extra set" line in a Watch log belongs to the exercise on the line before it; `--` means not entered.
- **Body values** <ATHLETE> reports (weight, soreness, mood, sleep, resting HR): `coach_wellness_update` (dry run first). Scale Linker weigh-ins: `coach_weighins`.
- **Session quality:** after rides, runs and key sessions ask once for 1-5 if not said; store it with carbs and weigh-ins in `activity_extras.csv`.
- **Meals** (if <ATHLETE> logs food): follow "Food logging" in `claude/coaching-principles.md`.
- **Phone snapshot:** if <ATHLETE> uses phone chats, `coach_sync` then `coach_snapshot` and save the text as `claude/data/snapshot.md`.

## Route rides (only if RouteCoach is `installed` in the setup checklist)

Only when <ATHLETE> brings a GPX or names a saved route: ask once whether to plan the route. On a yes: save the normal workout, then `coach_route_plan` (first with just `gpx` to see the climbs, then `gpx`, date and segments; dry run first). Never type or paste the `[[RP1:...]]` line. Details: `kit/coach-kit-routecoach.md`.

---

Kit version: 2026-12-23.2.
