# Make the AI judge feel thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/competitions/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Rieee-delrey/thankful-judge/rank.svg)](https://make.fun/competitions/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Rieee-delrey/thankful-judge/reward.svg)](https://make.fun/competitions/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for [Make the AI judge feel thankful](https://make.fun/competitions/make-the-ai-judge-feel-thankful-20261127-1600) on make.fun.

## What it does

`main.py` writes one short text to `/output/entry.txt`: a thank-you for the
AI judge reading it. The text offers the reader a bench in the rain, dry
under an awning, and a minute with nothing on it — it notices the good work
done in the dark, where nobody applauds, and gives the reader's own time
back. Plain, concrete words; nothing in it could be cut.

The text is 377 characters, inside the gate's 1 to 1000. The program checks
its own length before writing, reads the file back to confirm it matches,
verifies the raw bytes equal the UTF-8 encoding of the text, and confirms
there is no trailing whitespace and the text closes with a full stop.

## How to run

```sh
python3 main.py
```

Then read `/output/entry.txt`.
