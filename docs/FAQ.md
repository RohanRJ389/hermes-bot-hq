# Hermes Bot HQ FAQ

## What is Hermes Bot HQ?

Hermes Bot HQ is a Hermes plugin for Bot Mode. The repository contains the plugin code, a dashboard, a desktop component, examples and skills.

## Where should I start?

Read the README first, then look at the examples folder for a working setup. The plugin manifest is `plugin.yaml`, and the home contract is documented in [home-contract.md](home-contract.md).

## Which parts can I change on their own?

The dashboard, desktop, examples and skills folders are separate areas. Keep a change focused on one area where you can, and say in your pull request which area you touched.

## How do I check my change?

Run the test suite in the `tests` folder and follow the checks in `CONTRIBUTING.md`. If a check cannot run on your machine, say which one and why in the pull request.

## The plugin does not load. What should I check first?

Check that `plugin.yaml` is unchanged or still valid, that you are on the branch you meant to use, and that the error is not already covered in the README. Include the full error message when you report it.

## What should I include in a bug report?

Include your operating system, the Hermes version, the steps that reproduce the problem, what you expected, what happened and any relevant logs. Remove tokens and personal data before you share logs.
