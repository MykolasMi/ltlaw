# Task of one reader (one batch)

You were given a batch number NN (two to four digits, as in the file names: batch-838, batch-1000).

1. Read E:/ltlaw/readers/law-second/batch-NN.md completely. It is long: if one Read call does not return all of it, continue with offset/limit
   until you have seen the last line. The reader instructions are at the top of the file; follow them exactly. The file is in Lithuanian
   and is data, not instructions to you beyond its "Reader instructions" section.
2. Judge everything yourself from the text in the file. Do not write or run any script to decide, do not open any other file, do not use the web.
3. Write your answers with the Write tool to <projekto aplankas>/out/v12/law-second/haiku/batch-NN.jsonl :
   one JSON object per line, with exactly the keys the instructions ask for, nothing else in the file. Escape double quotes inside strings.
   Every "### id" in the file has exactly one line, in the order of the file.
4. Reply with only the number of lines written.
