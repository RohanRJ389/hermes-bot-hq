# Bot HQ: dashboards for your Hermes Agent bots

**Beyond the chat.** Your bot already did the work. Stop reading paragraphs about it. Bot HQ is a [Hermes Agent](https://github.com/NousResearch/hermes-agent) desktop plugin that gives every bot its own dashboard, with current numbers, trends, alerts and buttons, and puts all your bots on one page.

```bash
hermes plugins install hermes-bot-hq
```

![Hermes Agent chat next to a Bot HQ bot dashboard: a long text reply and a typed request, next to the same report as metrics, alerts and trends where two button clicks do the same job](docs/hermes-agent-chat-vs-bot-dashboard.png)

Same bot, same facts, same next steps. In chat you read the whole reply, then type what to do. On the dashboard you see what is wrong and click: **1** Investigate, **2** Acknowledge.

It is in the Hermes plugin catalog, free and MIT licensed. [Set it up](#set-up), or look at some [example bots](#example-hermes-bot-dashboards) first.

## All your Hermes bots on one page

![Bot HQ fleet page showing nine Hermes bots with their status, last dashboard update and next routine](docs/hermes-bots-fleet-dashboard.png)

Every Hermes profile shows up by itself. See who is working, whose routine failed, whose numbers are stale and what runs next. Click a bot to open its dashboard, called its **Home**.

## Example Hermes bot dashboards

The bots here are examples with made-up data, drawn by the plugin's own code. Copy any of them from [`examples/`](examples/) as a starting point, or let your bot design its own. Each bot needs its own access to the thing it works on, such as your mail, CRM or statements.

### Inbox triage bot

It sorts new mail and drafts the replies. You press **Send draft**.

![Hermes bot dashboard for inbox triage: emails that need a reply, with Send draft, Rewrite shorter and Done buttons on each row](docs/hermes-bot-dashboard-inbox-triage.png)

### Sales pipeline bot

It reads the CRM every morning and finds the deals going quiet. You press **Draft follow-up**.

![Hermes bot dashboard for a sales pipeline: revenue metrics, quiet deals with follow-up buttons, a table of closing deals and calls for today](docs/hermes-bot-dashboard-sales-pipeline.png)

### More bots to copy

| Personal finance bot | SEO and content bot |
| --- | --- |
| [![Hermes bot dashboard for personal finance: monthly spending, budget table, trends and unusual charges](docs/hermes-bot-dashboard-money-desk.png)](docs/hermes-bot-dashboard-money-desk.png) | [![Hermes bot dashboard for SEO: search clicks, ranking moves, article ideas and slipping pages](docs/hermes-bot-dashboard-seo-scout.png)](docs/hermes-bot-dashboard-seo-scout.png) |
| Spots the double charge and the plan you stopped using. | Tracks rankings and picks the next article to write. |

The bot in the first image is [Uptime Watch](docs/hermes-bot-dashboard-uptime-watch.png), which watches a shop and its services.

## Why a dashboard instead of chat?

**Why read a paragraph when you could see the answer? Why write one when you could just click?**

A Hermes bot has a small, known job and a small, known set of next steps. Chat is for when you don't know what you will say next. A dashboard is for when the work is already on the page and the next step is Send, Investigate or Skip.

Chat stays one click away, and a Home can include a one-line box for anything the buttons don't cover.

**Your bots. Their Homes. One HQ.** The bot owns the data; Bot HQ turns it into an interface.

*Part of [AgentRealm](https://agentrealm.dev/): tools for always-on agents like Hermes, OpenClaw, and similar.*

## Set up

Do these in order. Skip nothing; the page and the dashboard reader are separate switches, and both start off.

**1. Install the plugin**

```bash
hermes plugins install hermes-bot-hq
```

Bot HQ is in the Hermes plugin catalog, so the name is enough.

**2. Turn on the page**

In Hermes Desktop: **Capabilities → Plugins → Bot HQ** (older versions: **Settings → Plugins**). The desktop half is opt-in, so it stays off until you flip this on. Installing alone, `hermes hermes-bot-hq setup`, and **Reload desktop plugins** do not enable it.

If Bot HQ is not listed, press the refresh icon on the Plugins tab, or fully quit Hermes (`Cmd+Q`) and reopen it.

**3. Turn on the dashboard reader for every bot**

```bash
hermes hermes-bot-hq setup
```

Sets it up on all your bots at once. Run it again any time you add a new bot — it only touches the ones that need it. It does not restart anything: if a bot's Home then says **Home unreadable**, fully quit Hermes (`Cmd+Q`) and reopen it.

Prefer to do it by hand for one bot? See [Manual setup](#manual-setup).

**4. Open it**

Click **Bot HQ** in the sidebar. (If it is missing, press `Cmd+K`, run **Reload desktop plugins**, and look again.)

You should see every local bot. If a yellow **Dashboards unavailable** bar appears at the top, run `hermes hermes-bot-hq setup` again.

**Adding a bot later?** Just run `hermes hermes-bot-hq setup` again — same command, it only sets up the new one.

This is an early cut — more features are coming. On GitHub, **Watch → Custom → Releases** so you hear about them; a **star** is appreciated if it already helps, but it does not subscribe you to updates. To pull a new version onto your machine:

```bash
hermes plugins update hermes-bot-hq
```

## Get a dashboard on a bot

1. Click the bot.
2. If it has no dashboard yet, click **Copy and open chat**.
3. Paste into the chat and send.

The bot writes its own Home. Come back to Bot HQ and refresh if it does not show up right away.

To refresh that dashboard on a schedule, add the skill to the routine that already does the work:

```bash
hermes cron edit <job-id> --add-skill hermes-bot-hq:bot-home
```

## Other ways to install

- **From GitHub:** `hermes plugins install RohanRJ389/hermes-bot-hq` installs the latest code from the repo instead of the version pinned in the catalog.
- **From Desktop, no terminal:** paste `hermes://plugin/install?repo=RohanRJ389/hermes-bot-hq` into Hermes. That is an install link the app handles, not a website.
- **From a git clone:** put the repo at `~/.hermes/plugins/hermes-bot-hq`, then do steps 2–4 above.

## Manual setup

Prefer to enable it on one bot by hand instead of running `setup`?

```bash
ln -s ~/.hermes/plugins/hermes-bot-hq ~/.hermes/profiles/<bot>/plugins/hermes-bot-hq
hermes -p <bot> plugins enable hermes-bot-hq --no-allow-tool-override
```

Then fully quit and reopen Hermes so that bot's backend restarts.

## What you get

- A fleet page: every Hermes profile, no signup or register step.
- Per bot: status, next routine, and a dashboard the bot publishes as `home/schema.json` + `home/data.json` in its profile.
- Eight widgets for the bot to build with: `kpi`, `table`, `list`, `alerts`, `timeseries`, `markdown`, `sources` and `buttons`.
- Buttons the bot declares (`run_routine`, `open_chat`, `open_path`, `open_url`, `send_prompt`, `run_action`) on the toolbar, as a `buttons` card, or on list/alert lines — plus an optional one-line composer.
- `run_action` buttons run a script the bot wrote in `home/actions/` with no chat turn, once you have approved that file. Clicks are logged to `home/actions.jsonl` for the bot to read on its next run.
- The widget list is fixed on purpose, so a dashboard cannot rearrange itself overnight and no bot-authored HTML or JavaScript ever runs. Existing Homes keep their `actions` strip after upgrade.

The data contract is [`docs/home-contract.md`](docs/home-contract.md). Complete Homes to copy live in [`examples/`](examples/).

## Contribute

Issues and pull requests are welcome. MIT, no CLA. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to run from a clone, where to change what, tests, and ideas that would help.

## Known limits

- The fleet UI is Desktop-only today. The Home reader is already HTTP, so the Hermes web dashboard is the natural next surface — it does not exist yet.
- `~/.hermes/plugins` is scanned locally, so bots on remote gateways get roster and status but no dashboard.
- The desktop SDK moves quickly; optional capabilities are feature-detected and degrade rather than throw.

## License

MIT — see [LICENSE](LICENSE).
