# Workshop with Claude Code · Run your own agent team

This page is for teams with Claude Code. It needs a paid Claude plan. No Claude Code? Stay with the [workshop guide](README.md) and paste the agent cards into any AI chat. The mission and the result are the same.

Korean version: [claude-code.ko.md](claude-code.ko.md)

## Get ready

1. Download [mission-folders.zip](mission-folders.zip) and unzip it. Teams 1–5 use `mission-a`. Teams 6–10 use `mission-b`.
2. Open the folder. In a terminal:

   ```
   cd mission-a
   claude
   ```

   In the Claude desktop app, open the Code tab and choose the folder.
3. Claude asks if you trust this folder. "No, exit" is chosen first. Press ↓, then Enter on "Yes, I trust this folder".
4. Look at the bottom of the screen. If it says `auto mode on`, press Shift + Tab until it says `manual mode on`. Now Claude asks you before it changes a file.

| File | What it is |
| --- | --- |
| `facts.md` | What we know |
| `CLAUDE.md` | Our rules. Claude reads it every time you start. |

When Claude asks before it writes a file or opens a website, read the question first. Then say yes or no. If you see "Teach auto mode about your environment?", choose "Not now".

## Step 1 · Ask

```
What is our mission? What do we know, and what don't we know?
```

Open `facts.md`. Is the answer right?

## Step 2 · Write it down

Choose one rule with your team. This is an example.

```
Add this line under "Our team rules" in CLAUDE.md: End every answer with one thing a person must check.
```

Start a new chat and ask again. Does Claude follow the new rule?

```
/clear
```

```
Tell us the mission in three sentences.
```

## Step 3 · Make three agents

Mission A

```
Make three subagents in .claude/agents. Keep each one short.
- rule-finder: finds which laws matter when guests sleep on a farm. It makes a table: law, what it says, source, what we must still check. It saves laws.md.
- guest-planner: plans one night for a guest, from booking to going home. It marks each step: ready, not ready, or not allowed yet. It saves guest.md.
- checker: reads result.md and checks it against facts.md, CLAUDE.md and the sources. It never rewrites. It says Pass, Fix or Stop, with one reason for each problem. Its tools are only Read, Glob, Grep, WebSearch and WebFetch.
```

Mission B

```
Make three subagents in .claude/agents. Keep each one short.
- customer-finder: describes one imagined first-time customer, and three guesses why they may not come back. For each guess it writes one question for a real customer. It saves customer.md.
- message-writer: writes the 30-day plan, three messages and one box card, and the minutes Joseph needs each week. It saves messages.md.
- checker: reads result.md and checks it against facts.md and CLAUDE.md. It never rewrites. It says Pass, Fix or Stop, with one reason for each problem. Its tools are only Read, Glob and Grep.
```

Open the folder `.claude/agents` and read the three files. These are your agent cards. (Can't see it? On a Mac press Cmd + Shift + . in Finder. Or ask Claude to show you the files.) Change one line in your own words.

Then close Claude with `/exit` and start it again, so it finds the new agents.

Mission A teams can also connect a Korean law tool before they start again. See [Tools](tools.md).

## Step 4 · Run it, check it, fix it

Mission A

```
Use rule-finder and guest-planner. Then put their work together in result.md, one page. Then use checker on result.md. Show us what it found. Don't fix anything yet.
```

Mission B

```
Use customer-finder. Then use message-writer with its result. Then put their work together in result.md, one page. Then use checker on result.md. Show us what it found. Don't fix anything yet.
```

This takes a few minutes. While you wait, do one thing from your Stitch box.

Read what the checker found. Do you agree? The checker is an AI too, so one person looks up the most important fact. Then tell Claude what to fix.

```
Fix number 1 and number 3. Leave the rest. Then use checker again.
```

What mistake did you find? Add one line to `CLAUDE.md` so it doesn't happen again.

## Step 5 · A person says yes

Read `result.md` aloud together. Change what doesn't sound like you. Only then write this, with your own reason.

```
We approve. Copy result.md to final.md and add this last line: We put our name on this because ...
```

## More · Let Claude design the team

If you have time, try the harness plugin. Claude suggests a team for your own work.

```
/plugin marketplace add revfactory/harness
```

```
/plugin install harness@harness-marketplace
```

```
/reload-plugins
```

```
Build a harness for this project. My work is: [one sentence].
```

## Remember

- No real names, phone numbers or passwords in any file.
- Teenagers don't sign up. Use a university teammate's screen together.
- AI results are drafts.

The order of this workshop was inspired by [revfactory/harness-lab](https://github.com/revfactory/harness-lab). The missions and text are our own.
