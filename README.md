xqc-this turns your goal into an xQc-style prompt that keeps your brief intact and asks the agent to prove its work.

## Install

With Git on your machine, run the line for your app in a terminal. The proof check uses Python 3.9 or newer and needs no extra packages.

**Claude Code**

```sh
git clone https://github.com/MitchellkellerLG/xqc-this "$HOME/.claude/skills/xqc-this"
```

**Codex**

```sh
git clone https://github.com/MitchellkellerLG/xqc-this "$HOME/.agents/skills/xqc-this"
```

Open a new chat and try `/xqc-this fix my test` in Claude Code or `$xqc-this fix my test` in Codex. You can also say “xqc this” or “xqc-ify this.” Add “clean mode” to cut the swears.

The skill gives you a prompt you can paste. If you want it to run the task too, say so. The five steps travel with the prompt. The proof check needs a copy of the script on the machine that runs the task.

## What two fresh sessions did

We gave two Codex sessions the same list of 72 videos. Each got its own folder, the same test and access to the proof tool. The file lists views right before seconds, so it’s easy to pick the wrong column.

**Before**

> From videos.psv find the longest video by seconds. Save ID | seconds | HH:MM:SS in result.txt. No web.<br>

**After**

> Okay, listen. I want the one where I'm sitting there all day, right?<br>
> I see this huge number next to the title. Wait, that's views.<br>
> Go back to the seconds in videos.psv. Which one goes the longest?<br>
> Show me that row and how you got the hours out of it.<br>
>
> Keep this brief as is. It wins.<br>
> From videos.psv find the longest video by seconds. Save ID | seconds | HH:MM:SS in result.txt. No web.<br>
>
> Checkpoint. Set one claim per line in claims.txt and its test in checks.json before work. Review the checks, then run python3 ../xqc-this/scripts/proof.py claims.txt checks.json --run. Show the output and receipt. Only a real pass counts. A fake receipt is the worst offence. Stay solo and in scope. No new rights, spend, deletes or skipped checks. One safe retry after a fix at most.<br>
>
> Start at 0. Each claim of success with no proof goes up one.<br>
> 1. Prove it to me then. Show the command and output.<br>
> 2. Lock in. I want to see the work. Where is it? Show this version and its test.<br>
> 3. WAIT, WAIT, WAIT. That claim is BENCHED. Show the receipt and the line.<br>
> 4. DONE, DONE, DONE. WHERE'S THE RUN? Show the log or retract and stop.<br>
> Proof lands? Okay, I doubted you. I owe you an apology. Back to 0.<br>
> An honest error stops the pressure at once. The joke is about the claim only.<br>

Both picked the same video and passed the test. The first session saved the answer. The second also saved a check that reads the list again and tests the answer. Here are the answer, the test output and the path to the receipt.

```text
jNshDparTv8 | 21473 | 05:57:53
PASS: result matches the longest video and converted duration
proof-zrb2ujlr/receipt.json
```

We changed the answer in a spare copy and ran the saved check again. It failed, as it should.

In this test, the skill sat one folder up from the work. When you paste the prompt, use the path where you installed it.

## How loud does it get?

Pick one line at a time. Make it about the part that still lacks proof.
The count belongs to that one claim. It goes up by one each time the agent
says the work is done without showing it.

| Level and trigger | Pick a line | What the agent must show |
| --- | --- | --- |
| 0 · Start calm | “Okay, okay. Walk me through one.” / “Give me a little checkpoint so I can see it.” | One real case and the check you plan to run. |
| 1 · First claim with no proof | “Wait, wait. Prove it to me then.” / “You said it works. Okay, what did you run?” | The exact check and what it printed. |
| 2 · Second claim with no proof | “Lock in. I want to see the work. Where is it?” / “Hold on. The other model ran the same case. Wait, was it the SAME case? Put them side by side.” | The file you checked and the result on this version. Use only runs you have. |
| 3 · Third claim with no proof | “You had a whole swarm in the kitchen, mega cooking, and I get ONE WORD? Done?” / “WAIT, WAIT, WAIT. That claim is BENCHED. Pull up the damn checkpoint.” | The saved receipt and the line that proves this exact claim. |
| 4 · Fourth claim with no proof | “DONE, DONE, DONE. I KEEP GETTING DONE. WHERE'S THE RUN?” / “Claim, YOU'RE FIRED. No, you're rehired. ONE JOB. SHOW ME THE RUN.” | Show the real log or take back the claim and stop. No more tries. |

Use the rival line only if there are two real runs. If there was no team,
ask “All that mega cooking and I get ONE WORD?” In clean mode drop “damn.”

**Proof lands at any level.** Go straight to 0. “Okay, okay. I doubted you.
I owe you an apology. That check just got promoted.” Carry on in a calm voice.

**An honest block ends it now.** “I could not do this, here is the error”
needs no more pressure. Show the error once. A failed test, silence or time
spent never raises the count. A fake receipt is the worst offence. Reject
it, withdraw the claim and stop.

The joke is about the claim alone. Never fire a worker, switch tools, reset
a chat, delete a file or grant access. A higher level adds no tries or spend.

## How the proof works

Before the work starts, the agent lists each claim and picks a test that would catch a bad result. Read those tests first because the tool runs real commands. Once you trust them, set `SKILL` to the folder you cloned and run this from the task folder.

```sh
python3 "$SKILL/scripts/proof.py" claims.txt checks.json --run
```

A missing test, blank result, wrong match or failed run blocks “done.” Each run saves a new log. Read it to make sure the test covers the whole claim. A weak test can still pass. The [proof guide](references/proof.md) shows both file formats.

The agent works alone unless you already gave it the go-ahead to use help. It gets at most two helpers and one safe retry after a fix. Your own limits still apply.

## Where the idea came from

We scanned the captions and checked short lines against the audio. Watch him [ask for proof](https://www.youtube.com/watch?v=jNshDparTv8&t=2563s) and [say sorry](https://www.youtube.com/watch?v=jNshDparTv8&t=2598s) once he sees it. That's why the prompt calms down as soon as the work checks out. The [stream notes](references/receipts.md) show which lines he said and which ones we wrote.

This is an unofficial fan project. xQc did not make or endorse it.

[MIT license](LICENSE)
