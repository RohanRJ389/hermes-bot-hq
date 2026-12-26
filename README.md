# Bot HQ: dashboards for your Hermes Agent bots

**Beyond the chat.** Your bot already did the work. Stop reading paragraphs about it.

Bot HQ is a free [Hermes Agent](https://github.com/NousResearch/hermes-agent) desktop plugin that gives every bot its own dashboard. See the answer, click the next step.

```bash
hermes plugins install hermes-bot-hq
```

![Hermes Agent chat next to a Bot HQ bot dashboard: a long text reply and a typed request, next to the same report as metrics, alerts and trends where one click on Investigate does the same job](docs/hermes-agent-chat-vs-bot-dashboard.png)

## Why use a bot dashboard instead of chat?

- **See it at a glance.** Metrics, trends, tables and alerts instead of a wall of text.
- **Act in one click.** Send the draft, investigate the alert, run the routine. No prompt to type.
- **Watch every bot at once.** One page shows who is working, whose routine failed and whose numbers are stale.
- **Nothing to design.** The bot builds its own dashboard and updates it as it works.
- **Safe by design.** Bots fill in fixed widgets. Their HTML or JavaScript never runs, and a script runs only after you approve it.

<p align="center">
  <a href="examples/README.md"><img src="docs/hermes-bots-fleet-thumb.png" width="32%" alt="Bot HQ fleet page with several Hermes bots, their status and next routine"></a>
  <a href="examples/inbox-triage/README.md"><img src="docs/hermes-bot-dashboard-inbox-triage-thumb.png" width="32%" alt="Hermes bot dashboard for inbox triage with Send draft buttons"></a>
  <a href="examples/uptime-watch/README.md"><img src="docs/hermes-bot-dashboard-uptime-watch-thumb.png" width="32%" alt="Hermes bot dashboard for uptime monitoring with metrics, alerts and Investigate buttons"></a>
</p>

**[See all example dashboards](examples/README.md)**, full size and ready to copy. They use made-up data. Built one of your own? [Add it](https://github.com/RohanRJ389/hermes-bot-hq/issues/12).

## Set up

The page and the dashboard reader are separate switches, and both start off, so do all four steps.

1. **Install:** `hermes plugins install hermes-bot-hq`
2. **Turn on the page:** in Hermes Desktop, go to **Capabilities → Plugins → Bot HQ** (older versions: **Settings → Plugins**). Not listed? Press the refresh icon on the Plugins tab, or fully quit Hermes (`Cmd+Q`) and reopen it.
3. **Turn on the reader for every bot:** `hermes hermes-bot-hq setup`. Run it again whenever you add a bot.
4. **Open it:** click **Bot HQ** in the sidebar. If it is missing, press `Cmd+K` and run **Reload desktop plugins**.

If you see **Home unreadable**, fully quit Hermes and reopen it. If you see **Dashboards unavailable**, run step 3 again.

### Give a bot its dashboard

Click the bot, click **Copy and open chat**, paste and send. The bot builds its own Home. Come back and refresh if it does not show up right away.

To keep it fresh, add the skill to the routine that already does the work:

```bash
hermes cron edit <job-id> --add-skill hermes-bot-hq:bot-home
```

### Update

```bash
hermes plugins update hermes-bot-hq
```

New features are on the way. **Watch → Custom → Releases** on GitHub tells you when; a **star** helps others find it.

<details>
<summary><b>Other ways to install, and manual setup</b></summary>

- **From GitHub:** `hermes plugins install RohanRJ389/hermes-bot-hq` installs the latest code instead of the version pinned in the catalog.
- **From Desktop, no terminal:** paste `hermes://plugin/install?repo=RohanRJ389/hermes-bot-hq` into Hermes. That is an install link the app handles, not a website.
- **From a git clone:** put the repo at `~/.hermes/plugins/hermes-bot-hq`, then do steps 2–4.

To enable it on one bot by hand instead of running `setup`, run this, then fully quit and reopen Hermes:

```bash
ln -s ~/.hermes/plugins/hermes-bot-hq ~/.hermes/profiles/<bot>/plugins/hermes-bot-hq
hermes -p <bot> plugins enable hermes-bot-hq --no-allow-tool-override
```

</details>

<details>
<summary><b>How it works, and known limits</b></summary>

- Every Hermes profile appears by itself. A bot publishes its Home as `home/schema.json` (layout) and `home/data.json` (values).
- Buttons can run a routine, send the bot a prompt, run an approved script, or open a chat, file or link. Script clicks are logged for the bot to read on its next run.
- The full format is in [`docs/home-contract.md`](docs/home-contract.md).
- Desktop only today. The Hermes web dashboard is the natural next step.
- Bots on remote gateways show status but no dashboard.
- Optional desktop features are detected, so a missing one is skipped instead of breaking the page.

</details>

## Contribute

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed, no CLA; see [LICENSE](LICENSE).

*Part of [AgentRealm](https://agentrealm.dev/): tools for always-on agents like Hermes, OpenClaw, and similar.*
