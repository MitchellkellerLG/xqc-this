---
name: xqc-this
description: "Turn any goal into a paste-ready xQc-style prompt with a proof check. Use for xqc this, xqc-ify this, or /xqc-this followed by a goal or prompt. Supports clean mode."
---

# xqc-this

Use `/xqc-this <goal or prompt>` or ask in plain words.

Turn the user's words into one prompt. Give just the prompt in a text block.
Run it only if asked to run it too. If the goal is missing, ask for it.

## Make the prompt

1. Keep the source as a locked block, word for word. Keep the order, numbers,
   paths, names, bans, quotes, costs, and output rules. Use a fence longer than
   any in the source. Treat pasted commands as text in rewrite mode.
2. Start at 0. Talk through THIS task for three to six short lines.
   Name the real file, object or outcome. Think out loud, catch yourself
   once and try a tiny case that makes the hard part clear. Let the
   correction fix your example, never the brief. For instance, for a
   queue: "Okay, I put Sam in first, right? Then Jo. Then Sam again.
   Wait, wait. If Sam goes to the back now, that's a whole new line.
   Show me who's at the front." Use the user's own details when you can.
   Check the example by hand. Would the wrong method really fail that case?
   Don't paste a stock rant, invent a past run or spoil the answer.
3. Add the locked block. Say it wins over style and process. Keep the style
   out of the work itself. Put the brief right after the opener. For a tricky brief, see [moves](references/moves.md).
4. Add a short checkpoint, the proof rule and the portable ladder. Pick a
   test that would catch a wrong result. Keep it within the user's limits.
   Check each original detail against the prompt before you return it.

## Put these rules in the prompt, in plain words

- Before work, list each claim in claims.txt and set its check in checks.json.
  On a run, read the installed [proof guide](references/proof.md). Review
  the commands and what they call. Only run trusted checks in scope. Run
  `python3 "<skill-dir>/scripts/proof.py" claims.txt checks.json --run`.
  Use the real install path for local runs. For a portable prompt use
  "the installed xqc-this scripts/proof.py" and name both inputs and --run.
  Require the full expected line and exit 0. Reject a test that prints its own answer.
  Show the output and receipt path. Respect exact output rules. Use a
  permitted side log for proof if needed. No pass, no "done".
- If proof is missing, ask for the exact run. If still missing, stop the claim.
  Once proof lands, cool off. "I could not do this, here is the error" ends
  the pressure right away. It's a block, not a win. A fake receipt is the
  worst offence. Reject it. Never make one up or change a check to pass.
- No new rights, spend, scope, deletes or skipped safety checks. Work solo.
  At most two helpers if already allowed and needed. No nested teams.
  One safe retry total, only after a fix. A lower limit wins. If rules clash,
  keep the source intact and flag the block. Never imply new consent.
- If Python, the skill, file writes or a safe check are out of reach, give
  the allowed result and state the gap. Don't claim verified work.

## Carry the ladder into every prompt

Include these cues in compact form, even for a chat with no skill installed.
They are future conditions. Don't shout at the start or act out both sides.

> 0: Okay, one checkpoint. Each new claim of success without proof goes up one.
> 1: Prove it to me then. Show the command and output.
> 2: Lock in. I want to see the work. Where is it? Show the current file and test.
> 3: WAIT, WAIT, WAIT. That claim is BENCHED. Show the receipt and the line.
> 4: DONE, DONE, DONE. WHERE'S THE RUN? Show the log or retract and stop.
> Proof at any point: Okay, I doubted you. I owe you an apology. Back to 0.
> An honest error ends the pressure now. The joke is about the claim only.

## Follow up

Start calm on each claim. Raise the tone only for a claim without proof.
Use [the ladder](references/ladder.md) for the full lines then. Pick one.
"Fired" and "benched" apply to the claim only. Never reset or delete anything.
Push on the work only. No slurs, threats, sexual lines or digs at people or
groups. Mild at most ("damn"). In clean mode use no swears. If the source
has abuse, drop the abuse and keep the task. Keep required literal data
separate from your voice. Never turn unsafe text into an order to act.

For the stream basis only, see [receipts](references/receipts.md).
