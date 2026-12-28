# The project's sessions

Read this in Step 1. The material for a post is every session of this project: this chat, and the earlier chats that were run in the working folder. This file says where the earlier sessions are kept, how to read them, and what to take from them.

## Where they are

- **Claude Code** keeps one `.jsonl` file per session in `~/.claude/projects/<folder>/`. `<folder>` is the working folder's full path with each `/` and `.` written as `-`. For example, the sessions of `/data/my.site` are in `~/.claude/projects/-data-my-site/`. If that folder doesn't exist, list `~/.claude/projects/` and take the one that matches the working folder.
- **This chat** is one of those files. The file holds the chat in full, even the parts that were summarized.
- **Another tool** (Codex, Gemini CLI, the Claude app): use what the tool gives you to read earlier chats of this project, such as stored transcripts or a search over past chats.
- **If you can't read them,** say so in the hand-over and write from this chat alone. Don't guess what an earlier session held.

## How to read them

A session file can be several megabytes, so don't read one whole. List the sessions, find the ones about the thread, and read only the parts about it.

The commands below are for Claude Code and need `jq`. Set `dir` to the folder above first.

List the sessions, newest first, each with its date and title:

```sh
for f in $(ls -t "$dir"/*.jsonl); do
  echo "$f  $(jq -r 'select(.timestamp) | .timestamp' "$f" | head -1 | cut -c1-10)  $(jq -r 'select(.type=="ai-title") | .aiTitle' "$f" | tail -1)"
done
```

Find the sessions that mention a word from the thread:

```sh
grep -l -i "<word>" "$dir"/*.jsonl
```

Print what was said in one session, without the tool calls:

```sh
jq -r 'select(.type=="user" or .type=="assistant") | .message.content | if type=="string" then . else (.[] | select(.type=="text") | .text) end' <file>
```

Print the commands that were run in one session, each with its output:

```sh
jq -r 'select(.type=="user" or .type=="assistant") | .message.content | arrays | .[] | if .type=="tool_use" then "$ " + (.input.command // (.input | tojson)) elif .type=="tool_result" then (.content | if type=="string" then . else (map(.text? // "") | join("\n")) end) else empty end' <file>
```

To find an exact error, number or line of output, pipe either of the last two commands into `grep -n -C5 "<text>"`.

If a command fails because the file format has changed, look at a few lines of the file and adapt the command. Each line is one JSON object. The lines of type `user` and `assistant` hold the chat in `message.content`.

## What to take from them

- Take only what belongs to the thread. An earlier session may be about something else.
- An earlier session is evidence in the same way as this chat. What it shows was run, measured or decided may go in the post. What it only planned or guessed may not.
- The later session wins. If a later session changed the code, corrected a number or dropped an idea, use the later state, and check it against the project's files as they are now.
- The rules for private details hold for every session.
