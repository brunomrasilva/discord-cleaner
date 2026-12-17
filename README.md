# Discord Cleaner

A small GitHub Actions job that deletes messages from **one explicitly configured Discord text channel** every six hours.

## Configuration

In the repository, open **Settings → Secrets and variables → Actions**.

Create:

- Repository secret `DISCORD_BOT_TOKEN`: the token of your Discord bot.
- Repository variable `DISCORD_CHANNEL_ID`: the numeric ID of the channel to clean (the `#lilao-dj` channel).

Do not put the bot token in source code, commits, or chat messages.

## Discord bot permissions

Invite the bot to the server and grant it access only to the target channel where practical. It needs:

- View Channel
- Read Message History
- Manage Messages

No privileged Gateway intents are required. The script uses Discord's API to fetch the channel history and delete messages.

## Schedule

GitHub Actions runs at 00:00, 06:00, 12:00 and 18:00 UTC (21:00, 03:00, 09:00 and 15:00 in São Paulo, UTC-3). GitHub may start scheduled workflows a little later than the exact minute. You can also run it manually from **Actions → Discord channel cleanup → Run workflow**.

## Deletion behavior

The script targets only the channel ID stored in `DISCORD_CHANNEL_ID`. It uses Discord's bulk deletion for eligible recent messages and individual deletion for messages older than 14 days, as required by Discord's API. A very large history may take time and be subject to Discord rate limits.

**Warning:** this is destructive and removes messages from the configured channel. Verify the channel ID before adding the token and enabling the workflow.
