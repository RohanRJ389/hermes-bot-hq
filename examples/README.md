# Example Hermes bot dashboards

Six complete Homes to copy for your own Hermes bots. All names and numbers are
made up, and the images are drawn by the plugin's own code. Each bot needs its
own access to what it works on, such as your mail, CRM or statements.

[Fleet page](#all-your-bots-on-one-page) · [Uptime Watch](#uptime-watch) · [Inbox Triage](#inbox-triage) · [Sales Pipeline](#sales-pipeline) · [Money Desk](#money-desk) · [SEO Scout](#seo-scout) · [Research Desk](#research-desk) · [Copy one](#copy-one)

## All your bots on one page

Every Hermes profile shows up by itself. See who is working, whose routine
failed, whose numbers are stale and what runs next.

![Bot HQ fleet page showing nine Hermes bots with their status, last dashboard update and next routine](../docs/hermes-bots-fleet-dashboard.png)

## Uptime Watch

Watches services, raises issues and plans rollbacks. Files: [`uptime-watch/`](uptime-watch/).

![Hermes bot dashboard for uptime monitoring: service health, issues with Investigate and Acknowledge buttons, 24-hour trends and recent deploys](../docs/hermes-bot-dashboard-uptime-watch.png)

## Inbox Triage

Sorts new mail and drafts the replies. You press **Send draft**. Files: [`inbox-triage/`](inbox-triage/).

![Hermes bot dashboard for inbox triage: emails that need a reply, with Send draft, Rewrite shorter and Done buttons on each row](../docs/hermes-bot-dashboard-inbox-triage.png)

## Sales Pipeline

Reads the CRM every morning and finds the deals going quiet. You press **Draft follow-up**. Files: [`sales-pipeline/`](sales-pipeline/).

![Hermes bot dashboard for a sales pipeline: revenue metrics, quiet deals with follow-up buttons, a table of closing deals and calls for today](../docs/hermes-bot-dashboard-sales-pipeline.png)

## Money Desk

Tracks a household budget and spots the double charge. Files: [`money-desk/`](money-desk/).

![Hermes bot dashboard for personal finance: monthly spending, budget table, trends and unusual charges](../docs/hermes-bot-dashboard-money-desk.png)

## SEO Scout

Tracks rankings and picks the next article to write. Files: [`seo-scout/`](seo-scout/).

![Hermes bot dashboard for SEO: search clicks, ranking moves, article ideas and slipping pages](../docs/hermes-bot-dashboard-seo-scout.png)

## Copy one

To try one, copy its folder into a bot that has no Home yet (this overwrites
`schema.json` and `data.json` if they exist):

```bash
mkdir -p ~/.hermes/profiles/<bot>/home
cd uptime-watch
cp -R schema.json data.json actions ~/.hermes/profiles/<bot>/home/
```

The page shows as **Stale** because the sample dates are old. The buttons are
real: `run_routine` needs a routine with the name in `schema.json`, and
`send_prompt` starts a real turn. Change the routine names, paths and links to
yours, then ask the bot to fill `data.json` with its own numbers.

The scripts in `actions/` only update the page. **Acknowledge** marks a row,
**Done**, **Handled**, **It's fine** and **Skip** hide it, and the click is
logged for the bot to read on its next run.

## Research Desk

A complete pair, taken from a research bot that publishes after each morning
digest. Copy both files and the `actions/` folder into a bot's profile to see
the page render, then let the bot take over `data.json`:

```bash
mkdir -p ~/.hermes/profiles/<bot>/home
cp -R schema.json data.json actions ~/.hermes/profiles/<bot>/home/
chmod +x ~/.hermes/profiles/<bot>/home/actions/*
```

`schema.json` declares a toolbar, seven widgets (including a `buttons` card
and line buttons on findings), and a composer. `data.json` fills five of the
data widgets and leaves themes empty on purpose, so you can see how an
unfilled widget renders.

The findings line buttons show both kinds of click. **Genuine** is a
`run_action`: `actions/genuine` records the verdict and marks the row good
with no chat turn. Your first click asks you to approve that script.
**Escalate** is a `send_prompt`, because the bot has to write the email to
the owning team. Full reference: `../docs/home-contract.md`.
