# Coach data extension

A Claude Desktop extension that is the kit's connection to your training data: one compact digest instead of many separate calls, intervals.icu and Garmin merged, calendar changes with safety limits, and your kit data files kept up to date on your own computer. From kit 2026-11-12.3 it is required: it replaces the separate intervals.icu connector (icuvisor) and the Garmin extension. The old kit version keeps working with those, but receives no updates.

**File:** [`coach-data.mcpb`](https://github.com/mhingerl/ai-coach-kit/releases/latest/download/coach-data.mcpb) (the latest GitHub release) · **Version:** 0.20.0 · **SHA-256:** `c870579ae699b1c92e8aa300a0615cd581290ec6c6192af6263437f3e1d733c3`

It runs only in the Claude desktop app (Mac or Windows), not on the phone or the web. For phone and web chats the extension writes a small snapshot your coach saves into your Project (see below).

## Install

New to the kit? [`GETTING-STARTED.md`](../GETTING-STARTED.md) covers everything before this (desktop app, intervals.icu, Garmin key) with the same steps.

1. Download [`coach-data.mcpb`](https://github.com/mhingerl/ai-coach-kit/releases/latest/download/coach-data.mcpb).
2. In the Claude desktop app open **Settings → Desktop app → Extensions (Manage)**; in older app versions **Settings → Extensions**.
3. This extension isn't in Anthropic's extension directory, so install it from your computer: **Advanced settings → Extension Developer → Install Extension…** and choose the file. (Double-clicking the downloaded file, or dragging it onto the Claude window, also works. Dropping it into a chat doesn't: there it is only attached as a file.) Claude may warn that it hasn't been reviewed by Anthropic; click **Install**.
4. Fill in the settings screen:
   - **intervals.icu API key** and **athlete ID** (recommended; leave both empty if you use only Garmin or FIT files; one source of the three is enough) (intervals.icu → Settings → Developer Settings; the ID looks like `i12345`). Claude Desktop keeps the key in the system keychain. Never paste it into a chat.
   - **Garmin API key** (optional): from Garmin Connect on the web, Settings → Personal API.
   - **Own FIT files folder** (optional): a folder with `.fit` files you exported yourself (Garmin Connect, a head unit, a watch). Read only; the files are decoded on your computer.
   - **Write mode** (leave it as it is unless you want less): `full` (default) lets the coach create and update planned workouts and notes, pair activities, set carbs, update thresholds and delete single future events it created; `safe` is the same without deleting; `off` makes it read-only. You can change it any time in the extension's settings; restart the app afterwards.
   - **Time zone**, for example `Europe/Vienna`. There is no default.
   - **Weather location** (optional): latitude and longitude, for example `52.52, 13.40`. There is no default place; without one the check-in skips the weather and says so.
   - **Late-session cut-off** (optional): `HH:MM` or `off`. Left empty, it is 3 h before your usual sleep start (from your sleep data), else 20:00.
   - **Data folder** (optional): pick an empty folder on your computer. The extension keeps your kit's data CSV files there and writes only inside it.
   - **Hevy API key** (optional, Hevy Pro only): hevy.com → Settings → Developer. Adds strength sessions with sets and body weight.
   - Leave the **Polar** and **Withings** fields empty unless you read [Other services](#other-services-whoop-polar-withings) first.
5. Save, and check that the extension is switched on.
6. **Quit the Claude app completely and reopen it.** Closing the window isn't enough: on a Mac use Claude menu → Quit Claude (`⌘ Q`); on Windows right-click the Claude icon in the system tray → Quit. Then ask your coach: "check the coach data extension" (it runs `coach_status`).

Check the file first if you like: on a Mac, `shasum -a 256 ~/Downloads/coach-data.mcpb` must print the SHA-256 above.

## What it does

| Tool | What you get |
|---|---|
| `coach_checkin`, `coach_digest` | The daily check-in in one call (digest; Garmin-recorded activities keep their source and device label, pairing, Watch logs, weather for each planned day ahead); the digest alone |
| `coach_thresholds`, `coach_activity` | FTP and other thresholds; one activity in detail |
| `coach_events` | Calendar entries with their full text |
| `coach_event_save`, `coach_event_delete` | Create or update workouts, notes, races, weekly targets, training phases, sick, injured and holiday entries, one at a time or several in one batch (dry run first, with the parsed workout steps); delete one future entry the coach created (Write mode `full`, the default) |
| `coach_link`, `coach_activity_update`, `coach_activity_add` | Pair an activity with its planned event; change a completed activity (carbs, notes added or corrected, feel, RPE, name, tags, type, gear, strength sets; dry run first); add a comment, log a manual session, or mark a planned workout done |
| `coach_activities_bulk` | Assign a bike or shoes to several activities; remove duplicate recordings, always keeping one (Write mode `full`, dry run first) |
| `coach_thresholds_update`, `coach_settings` | Update FTP or threshold values; read sports, zones, gear, load settings and custom items; change zones or how much an activity type counts toward fitness and fatigue (Write mode `full`, dry run first) |
| `coach_library` | The intervals.icu workout library: list, preview workout text, save or move a workout, rename a folder, delete one item (never a folder), create a multi-week plan, apply a plan from a Monday |
| `coach_coaching_file` | Your coaching rules as notes in the intervals.icu library folder "Coaching file", the same folder the official Intervals.icu connector reads (dry run first) |
| `coach_analyze` | Fixed-rule analyses: trends, baselines, correlations, zone time per sport, load balance, plan compliance; a week, month or year review (done, missed, upcoming); a fitness and form projection from your planned workouts with race-day form; FTP setting against eFTP; fatigue markers with a submax fatigue test verdict |
| `coach_sync`, `coach_snapshot`, `coach_log_append` | Data files in your data folder (dry run first; never deletes); a 3 KB summary for phone and web chats; append a row to one of your log CSVs |
| `coach_garmin_data` | Garmin sleep, HRV, daily summaries, heart rate, SpO2, Body Battery, stress, steps, weight, hydration, food log and more (needs the Garmin key) |
| `coach_hevy_workouts`, `coach_hevy_exercise` | Hevy strength sessions with sets, top set and tonnage; the history of one exercise (needs the Hevy key) |
| `coach_connect` | Sign in to Polar or Withings, or disconnect a service and delete its stored tokens (see [Other services](#other-services-whoop-polar-withings)) |
| `coach_status`, `coach_selftest` | What is connected and whether the data looks right |
| `coach_wellness_update`, `coach_weighins` | Write any wellness field of a day (overwrite protection, read-back); read Scale Linker weigh-ins |
| `coach_strength_save`, `coach_watch_log` | Write a strength session in the Strength Coach watch app's format; compare the plan with the Watch log. Loads in kg or lb; sets added on the watch are listed apart |
| `coach_route_plan` | A RouteCoach plan from a GPX file: shows the climbs, builds the target segments and writes them into that day's ride (dry run first; Edge 530 only) |
| `coach_streams`, `coach_best_efforts`, `coach_power_curve` | Second-by-second data of an activity; best efforts; power curve with the date and session of each best |
| `coach_season`, `coach_season_propose` | Season view; a deterministic season plan (phases, weekly load) |
| `coach_api_read`, `coach_api_write` | Any other intervals.icu (and Garmin) endpoint, your own data only; writes as a dry run first |

Your keys stay in the system keychain. The extension talks only to intervals.icu, to Open-Meteo for the weather (only the location you entered is sent), and to Garmin, Hevy, Polar or Withings if you set them up. Every change is shown as a dry run first. Only calendar events and library items it created can be edited or deleted unless you ask for a specific one; activities are deleted only as duplicate copies, always keeping one. The general write tool (`coach_api_write`) follows the same rules.

## Other services: WHOOP, Polar, Withings

These sign in with OAuth through a developer app of your own, read only, and stay off unless you switch them on. Their API terms decide what is allowed:

- **WHOOP is blocked.** WHOOP's API terms (4.2(c), from 6 Oct 2026) don't allow its data to be used with an AI application, so the extension never reads WHOOP (from 0.18.0 the settings screen has no WHOOP fields). If you connected WHOOP with an older version, `coach_connect` with disconnect still deletes the stored tokens.
- **Withings needs Withings+.** Withings' terms (6.4.1, from 13 Oct 2026) allow sharing your data with other services only with an active Withings+ subscription. Withings works only if you list `withings` in **Experimental services to switch on** *and* switch on **I have Withings+**. Switch that off again if your subscription ends. Withings also needs a public https redirect address of your own (it refuses localhost).
- **Polar** is experimental: list `polar` in **Experimental services to switch on**, add the client ID and secret, then ask your coach to connect it (`coach_connect`).

`coach_status` lists each service as enabled or not and says why: `blocked`, `opt_in_needed` or `confirmation_needed`.

## If you used icuvisor or the Garmin extension before

After the new extension works (ask your coach to run `coach_status` and `coach_digest`), you can remove icuvisor and the Garmin extension in the Extensions settings. Keep both until you have seen one full check-in work.

## Phone and web chats

Ask your coach to "update my snapshot" on the computer. It runs `coach_sync` and `coach_snapshot` and saves the result in your Project as `claude/data/snapshot.md`, which chats on your phone can read. The snapshot covers the last 14 days plus baselines; it is a copy, so it is only as fresh as the last update.

## Updating

When a new version is announced in the changelog, download the latest file from the [releases page](https://github.com/mhingerl/ai-coach-kit/releases/latest) (the link at the top always points to it) and install it the same way; your settings stay.
