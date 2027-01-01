# Example Hermes bot dashboards

Four complete Homes to copy for your own Hermes bots. All names and numbers are
made up, and the images are drawn by the plugin's own code. Each bot needs its
own access to what it works on, such as your mail or monitoring.
Together they use every widget and button type Bot HQ has.

[Fleet page](#all-your-bots-on-one-page) · [Uptime Watch](#uptime-watch) · [Inbox Triage](#inbox-triage) · [Research Desk](#research-desk) · [Personal Finance](#personal-finance) · [Copy one](#copy-one) · [Add yours](#add-yours)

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

The scripts in `actions/` only update the page. **Acknowledge** marks a row and
**Done** hides it. The click is logged for the bot to read on its next run.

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

## Personal Finance

Tracks a monthly budget, upcoming bills and savings goals. **Review this month**
asks the bot to check your spending. Files: [`personal-finance/`](personal-finance/).

![Hermes bot dashboard for personal finance: monthly summary, budget by category, upcoming bills and savings goals](../docs/hermes-bot-dashboard-personal-finance.png)

It has no `actions/` folder, so copy just the two files:

```bash
mkdir -p ~/.hermes/profiles/<bot>/home
cp personal-finance/schema.json personal-finance/data.json ~/.hermes/profiles/<bot>/home/
```

## Add yours

Built a Home for a different kind of bot? Share it here so others can copy it.
Add a folder with `schema.json`, `data.json` and any `actions/`, using made-up
data, and open a pull request. See
[issue 12](https://github.com/RohanRJ389/hermes-bot-hq/issues/12) and
[CONTRIBUTING.md](../CONTRIBUTING.md).
