# Getting started

This guide takes you from nothing to your first coaching chat. Work through it in order and skip any step you've already done. It takes about 20 minutes, plus 30–45 minutes for the setup chat with your coach afterwards.

| Step | What | Needed? |
|---|---|---|
| 1 | [Claude desktop app](#1-get-the-claude-desktop-app) | **Yes** |
| 2 | [intervals.icu account and connections](#2-set-up-intervalsicu) | Recommended |
| 3 | [Garmin key](#3-garmin-users-create-a-garmin-key) | Garmin users only |
| 4 | [Coach data extension](#4-install-the-coach-data-extension) | **Yes** |
| 5 | [Project and first chat](#5-create-your-coach-project-and-start) | **Yes** |

**Never paste passwords or API keys into a chat.** Keys go only into the extension's settings screen (step 4).

**Where your data goes:** your training data, including health data such as sleep, HRV, resting heart rate and weight, is sent to Claude (Anthropic) so it can coach you, and is handled under Anthropic's terms and your Claude privacy settings. The coach data extension reads it on your computer from intervals.icu (and Garmin, Hevy or Withings if you connect them) and passes it to Claude, an external AI service; whether Anthropic may use your chats to improve its models is set in those privacy settings. Only continue if you're OK with that.

---

## Why the desktop app and the extension matter

The coach is only as good as the data it sees. The **coach data extension** (`coach-data.mcpb`) is the part of this kit that connects Claude to your training. Without it Claude has no data: it can't read your rides, runs, sleep or HRV, and it can't put a workout on your calendar.

With the extension, your coach can:

- read your activities, recovery (HRV, resting heart rate, sleep) and fitness in one small summary, so a daily check-in is quick and uses little of your usage;
- put planned workouts on your intervals.icu calendar, which then sync to your watch or bike computer. It always shows you a preview first and waits for your OK;
- keep your FTP and thresholds current from what you actually ride and run;
- keep a copy of your data on your own computer, plus a small snapshot that phone chats can read.

The extension runs **on your computer, inside the Claude desktop app** (Mac or Windows). Claude in a web browser or on your phone can't run it. You can still chat with your coach on the phone, but there it only sees the snapshot from the last time you updated it on the computer, and it can't change your calendar. So do the setup and the daily check-ins in the desktop app.

The extension is a community project from this repository. It is not made by Anthropic, Garmin or intervals.icu, which is why installing it goes through the advanced settings (step 4) and not the extension directory.

---

## 1. Get the Claude desktop app

1. Download the app for Mac or Windows from **[claude.ai/download](https://claude.ai/download)** and install it.
2. Open it and sign in with your Claude account (or create one).
3. A paid plan is the comfortable choice: setup and the weekly review use a fair amount of usage. On a Team or Enterprise plan, your organisation's owner must allow desktop extensions first.

Already using Claude in the browser? Sign in to the desktop app with the same account: your Projects and chats are the same in both.

## 2. Set up intervals.icu

[intervals.icu](https://intervals.icu) is a free training platform. It collects activities from your watch or bike computer, and it holds the calendar the coach writes your planned sessions to. It's recommended, not required: a Garmin key (step 3) or a folder of your own `.fit` files also work, but then the coach can only give you sessions in the chat instead of putting them on a calendar.

### Already have an account?

Check three things, then go to step 3:
- Recent activities show power, heart rate or pace data (not only a name and a duration).
- Your device's own service is connected (see the list below), not only Strava.
- The Strava description setting is off (see below), if you've connected Strava.

### New to intervals.icu

1. Go to **[intervals.icu](https://intervals.icu)** and sign up (free).
2. Open **Settings → Connections** and connect the service your watch or bike computer uploads to:

   | You record with | Connect |
   |---|---|
   | Garmin | Garmin Connect |
   | Wahoo | Wahoo |
   | COROS | COROS |
   | Polar | Polar Flow |
   | Suunto | Suunto |
   | Zwift, MyWhoosh, ROUVY and other indoor apps | that app (optional, if it isn't already uploaded through your device's service) |
   | Something else | upload `.fit` files by hand, or ask your coach |

3. In that service's section, switch on:
   - **Download activities** (your rides and runs);
   - **Download wellness data** (sleep, HRV, resting heart rate; where the service offers it);
   - **Upload planned workouts** (so the workouts your coach plans appear on your watch or bike computer).
4. Click **Download old data** (or **Import all … data**) to pull in your history. A few months is enough for the coach to work out your baselines.
5. Open **Settings → Basic Settings** and check your time zone, weight and resting heart rate.

### Strava: connect it if you like, but not as your only source

Strava's rules stop intervals.icu from passing Strava activities on to other apps, including Claude. Activities that reach intervals.icu **only** through Strava show up in its calendar, but your coach can't see their data. Always connect your device's own service as well (table above).

If you do connect Strava, **switch off "Update Strava name and description"** (Settings → Connections → Strava). Your coach writes its session debriefs and notes into the activity description on intervals.icu. With that setting on, intervals.icu copies them to Strava, where your followers can see them.

### Find your API key and athlete ID

You'll need both in step 4. In intervals.icu go to **Settings**, scroll down to **Developer Settings**:
- **Athlete ID** looks like `i12345`.
- **API Key**: click *(view)* to show it.

Leave the tab open. You'll copy them straight into the extension's settings, never into a chat.

## 3. Garmin users: create a Garmin key

Skip this if you don't have a Garmin device.

The key gives your coach your overnight recovery data (sleep, HRV, stress, Body Battery) directly from Garmin. It's recommended even when you use intervals.icu: Garmin's terms may stop intervals.icu from passing Garmin data on to Claude, so this is the only lasting route.

1. Open [Garmin Connect](https://connect.garmin.com) in a web browser and sign in.
2. Go to **Settings → Personal API** and create a key.
3. Keep it ready for step 4.

## 4. Install the coach data extension

1. **Download** [`coach-data.mcpb`](https://github.com/mhingerl/ai-coach-kit/releases/latest/download/coach-data.mcpb). The link always points to the newest version.
2. **Open the extension settings** in the Claude desktop app:
   - Open **Settings**: click your name at the bottom left → **Settings** (on a Mac also `⌘ ,`).
   - Go to **Desktop app** and click **Manage** next to **Extensions**. (In older app versions: **Settings → Extensions**.)
3. **Install it from your computer.** The extension isn't in Anthropic's extension directory, so *Browse extensions* won't find it:
   - Click **Advanced settings**.
   - In the **Extension Developer** section, click **Install Extension…**
   - Choose `coach-data.mcpb` from your Downloads folder.
   - Claude shows the extension's details and may warn that it hasn't been reviewed by Anthropic. Click **Install**.
4. **Fill in the settings screen:**
   - **intervals.icu API key** and **athlete ID** (from step 2). Leave both empty if you don't use intervals.icu.
   - **Garmin API key** (from step 3), if you have one.
   - **FIT folder**, only if you use your own `.fit` files.
   - **Time zone**, for example `Europe/Berlin`.
   - **Data folder** (optional): pick or create an empty folder, for example `Documents/Coach data`. Your training data is kept there.
   - **Write mode**: leave it as it is (`full`). Your coach explains it during setup.

   Click **Save**. Claude keeps the keys in your computer's keychain. Check that the extension is switched **on**.
5. **Quit Claude completely and reopen it.** Closing the window isn't enough:
   - Mac: Claude menu → **Quit Claude** (`⌘ Q`).
   - Windows: right-click the Claude icon in the system tray (bottom right, near the clock) → **Quit**.

Problems? See [Troubleshooting](#troubleshooting). More about the extension, its settings and updates: [`extension/INSTALL.md`](extension/INSTALL.md).

## 5. Create your coach Project and start

1. In the desktop app, click **Projects** in the sidebar → **New project**. Name it, for example, "Coach".
2. Start a chat **inside that project** and paste:

   > Set me up as my coach with this kit: https://github.com/mhingerl/ai-coach-kit

3. Your coach first checks that the extension works and shows you some of your recent data. Then it interviews you (sports, goals, schedule, equipment, injuries, how you like to be coached), writes your plan, and sets up your daily check-in. You can stop at any point and continue in a new chat in the same project.

After setup, open a chat in the project and ask "how should I train today?" for your daily check-in.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| No **Extensions** or **Advanced settings** in Settings | Update the Claude desktop app (Mac: Claude menu → Check for Updates). Extensions aren't available on the web or in the phone app. On a Team or Enterprise plan, ask your owner to allow desktop extensions. |
| The coach says it has no data tools | The app wasn't fully restarted, or the extension is switched off. Check it's on in the extension settings, then quit completely and reopen (step 4.5). |
| "Not connected" for intervals.icu | Check the API key and athlete ID (it starts with `i`) in the extension's settings. Copy them again from intervals.icu → Settings → Developer Settings. |
| Activities have no power or heart rate | They probably came in through Strava only. Connect your device's own service in intervals.icu (step 2). |
| Planned workouts don't appear on the watch | In intervals.icu, Settings → Connections → your device's service, switch on **Upload planned workouts**. |
| Coaching notes show up on Strava | Switch off **Update Strava name and description** in intervals.icu (step 2). |

Still stuck? Ask your coach "check the coach data extension", or [open an issue](https://github.com/mhingerl/ai-coach-kit/issues/new/choose). Please don't put keys or personal health data in it.
