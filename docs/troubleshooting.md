# Troubleshooting

Use this guide when Bot HQ does not load, a bot does not appear, or a report is not delivered as expected.

## The dashboard does not open

- Confirm Hermes is running and that the dashboard is enabled in your Hermes configuration.
- Check that Bot HQ is installed in the Hermes plugins directory and that the dashboard files were copied during setup.
- Restart Hermes after installing or updating the plugin, then reload the dashboard page.
- Note any browser console errors and the Hermes version when you report the problem.

## A bot is missing from the team view

- Check that the bot profile exists and that its identity file has the fields Bot HQ expects, including its name and role.
- Confirm the bot is not paused or archived in its profile.
- Look for spelling differences between the profile name, the identity file and any room or assignment settings.
- Restart Hermes so profile changes are picked up, then check the team view again.

## Messages or reports do not arrive

- Verify the destination room or channel still exists and that the bot has permission to post there.
- Check whether the bot was asked to report to a person, a room or both, and whether that setting matches where you are looking.
- Search the Hermes logs for delivery errors around the time the report should have arrived.
- Do not share tokens, private room links or full message contents in a public issue.

## Setup fails

- Run setup from a clean checkout if files are missing or only partly copied.
- Check file permissions on the Hermes home and plugins directories.
- Copy the exact setup error, your operating system and your Python version.

## Still stuck

Search existing issues first. If you open a new issue, include the Bot HQ version or commit, Hermes version, operating system, steps to reproduce, expected behaviour, actual behaviour and relevant log lines with secrets removed.
