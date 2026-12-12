# mods: a Discord bot template

A prefix bot (`mods <command>` by default, and you can [change the prefix](#change-the-prefix) in one step) with an AI chat, a coin economy and shop, moderation, mini-games, image tools,
music (`mods play`, `/play`, `/playfile`) and a browser music player (`mods panel`).

## Quick start

1. Create a bot at https://discord.com/developers/applications, copy its token, and invite it to your server.
   In the bot settings, turn on the **Message Content** intent.
2. Get a Gemini API key from https://aistudio.google.com/.
3. Install and run:

   ```
   pip install -r requirements.txt
   export DISCORD_TOKEN=your-token
   export GEMINI_API_KEY=your-key
   export OWNER_ID=your-discord-user-id
   python bot.py
   ```

   On a host like Render, add the same values as environment variables and use `python bot.py` as the start command.
   See `.env.example` for every setting.

## Change the prefix

Every command starts with a prefix word. The default is `mods` (so you type `mods help`). To use your own word, for
example your bot's name, run this once, before you start the bot:

```
python change_prefix.py nova
```

Now commands are `nova help`, `nova play ...`, and talking to the AI is `nova <anything>`. The script changes the
real prefix and every help message and example in the bot, so nothing still says `mods`.

- The prefix must be one word with only lowercase letters and numbers (like `hey`, `nova`, `bot2`).
- It saves your untouched file as `bot.original.py`. To pick a different prefix later, copy `bot.original.py`
  over `bot.py` and run the script again (this also undoes any other edits you made to `bot.py`, so choose your
  prefix first).
- The bot's display name and picture are set in the Discord Developer Portal, not in the code.
- Wherever this README says `mods <something>`, use your own prefix instead.

## Settings

Everything is an environment variable. Only `DISCORD_TOKEN` and `GEMINI_API_KEY` are required.

| Variable | What it does |
| --- | --- |
| `OWNER_ID` | Your Discord user ID. Owner-only commands and bypasses use it. |
| `MOD_ROLE_ID`, `LUCK2_ROLE_ID`, `LUCK4_ROLE_ID`, `GIVE_ME_ROLE_ID` | Default roles for the shop and `mods give me`. Any server can set its own with `mods setup ...`. |
| `COMMAND_CHANNEL_ID` | Limits commands to one channel. Admins can change it per server with `mods setup channel #channel`. |
| `DATA_FILE` | Where data is saved (default `botdata.json`). |
| `UPSTASH_REDIS_REST_URL`, `UPSTASH_REDIS_REST_TOKEN`, `REMOTE_DATA_KEY` | Optional free Upstash Redis storage so data survives restarts on hosts with temporary disks. |
| `PUBLIC_URL` | Your public web address, needed for the web music player and sketch links. |
| `OPENAI_*` | Optional image generation. |
| `MUSIC_SOURCE`, `YTDLP_COOKIES`, `YTDLP_PROXY`, `YTDLP_YT_CLIENTS`, `MUSIC_HELPER_KEY` | Music options. YouTube often blocks cloud hosts, so `MUSIC_SOURCE=soundcloud` can be more reliable there. |

## Music

- `mods play <song or link>`, or the slash command `/play song platform` (Auto, YouTube, SoundCloud, or a Spotify track link).
- `/playfile` plays an uploaded `.mp3` or `.ogg` (also `.wav`, `.flac`, `.m4a`, `.opus`) in your voice channel.
- `mods panel` gives a private web player. You can pick a voice channel there, so you don't have to be in one.
  Set `PANEL_REQUIRE_VOICE = True` in `bot.py` to require being in the same channel as the bot.
- Voice needs the `davey` package, because Discord voice is end-to-end encrypted.

## First things to do

- `mods or your prefix help` lists all commands.
- `mods or your prefix setup` shows the per-server settings (command channel, shop roles, and so on).
