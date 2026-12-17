import asyncio
import os
import sys

import discord


async def main() -> None:
    token = os.environ.get("DISCORD_BOT_TOKEN")
    channel_id_raw = os.environ.get("DISCORD_CHANNEL_ID")

    if not token:
        raise RuntimeError("Missing DISCORD_BOT_TOKEN secret.")
    if not channel_id_raw:
        raise RuntimeError("Missing DISCORD_CHANNEL_ID repository variable.")

    try:
        channel_id = int(channel_id_raw)
    except ValueError as exc:
        raise RuntimeError("DISCORD_CHANNEL_ID must be a numeric channel ID.") from exc

    client = discord.Client(intents=discord.Intents.none())

    try:
        await client.login(token)
        channel = await client.fetch_channel(channel_id)

        if not isinstance(channel, (discord.TextChannel, discord.Thread)):
            raise RuntimeError(
                f"Channel {channel_id} is not a supported text channel or thread."
            )

        print(f"Starting cleanup for #{getattr(channel, 'name', channel_id)} ({channel_id}).")
        deleted = await channel.purge(
            limit=None,
            bulk=True,
            reason="Scheduled cleanup of the configured Discord channel",
        )
        print(f"Cleanup completed. Deleted {len(deleted)} messages.")
    finally:
        await client.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as error:
        print(f"Cleanup failed: {error}", file=sys.stderr)
        raise
