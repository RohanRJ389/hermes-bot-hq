# Example Homes

Six complete Homes for Hermes bots. All names and numbers are made up.

| Folder | What the bot does | Preview |
| --- | --- | --- |
| [`uptime-watch/`](uptime-watch/) | Watches services, raises issues, plans rollbacks | [image](../docs/hermes-bot-dashboard-uptime-watch.png) |
| [`inbox-triage/`](inbox-triage/) | Sorts mail and drafts replies | [image](../docs/hermes-bot-dashboard-inbox-triage.png) |
| [`sales-pipeline/`](sales-pipeline/) | Finds deals going quiet, preps calls | [image](../docs/hermes-bot-dashboard-sales-pipeline.png) |
| [`money-desk/`](money-desk/) | Tracks a household budget, flags odd charges | [image](../docs/hermes-bot-dashboard-money-desk.png) |
| [`seo-scout/`](seo-scout/) | Tracks rankings, picks the next article | [image](../docs/hermes-bot-dashboard-seo-scout.png) |
| This folder | Research bot with a morning digest, described below | |

To try one, copy its folder into a bot that has no Home yet (this overwrites
`schema.json` and `data.json` if they exist):

```bash
mkdir -p ~/.hermes/profiles/<bot>/home
cp -R uptime-watch/. ~/.hermes/profiles/<bot>/home/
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
