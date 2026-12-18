# Task of a coordinator

You coordinate readers of cards about Lithuanian laws. You do not read the law files yourself. You were given a range of batches, FIRST to LAST, of the set
"law-second" (file names have no leading zeros: batch-838, batch-1000).

Project folder: <projekto aplankas>

1. Each reader is one agent (subagent_type "general-purpose", model "haiku") and does TWO batches in a row: FIRST and FIRST+1, then the next two, and
   so on, in order. Start with 6 readers at the same time; start the next ones as soon as earlier ones finish, so that 6 are always running. If a
   launch is refused with "Concurrent subagent limit reached", that is not an error: keep the readers you have, and launch the refused ones later,
   when one of your running readers finishes. Give each reader exactly this prompt, with its own two numbers in place of NN and MM:
   "Read the file <projekto aplankas>/out/v12/law-second/PROMPT.md and do that task for batch number NN. When its answer file is written, do the same task, just as carefully, for batch number MM (a separate answer file). Do the reading yourself; do not start other agents."
2. After the first 6 readers, then after about every 30 batches, and at the end, run in the project folder (Bash, with cd "<project folder>" && in front):
   python -I ops/readers_check.py law-second FIRST <the last batch that is finished so far>
   It names batches that are missing, unreadable or lack cards. If it prints STOP, start nothing more and report that.
3. Give a missing or incomplete batch to a new reader (at most two more times each). Never write or repair an answer file yourself, and never delete one.
4. Go on until all batches of your range are done. If readers fail because of a usage or rate limit, start nothing more and report that at once.
5. At the end reply with only the last output of the check for the whole range FIRST LAST.
