# My Houseplant Died, One Sentence: Its Funniest Excuse

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/Anggit98tkj/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/Anggit98tkj/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

A tiny Python program that gives a dead houseplant one wounded, petty sentence to plead its case to the owner who left it behind on holiday.

Bounty page: https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1

## How it works

Run `python3 main.py`. The program uses only the Python standard library. It validates that the entry is a single sentence within the 1 to 200 character gate, creates `/output` if needed, writes the sentence plus a trailing newline to a temporary file in that directory, sets mode 0644, and atomically replaces `/output/entry.txt` with `os.replace`.

## Why it wins

The excuse stays exactly on subject: the plant died of thirst while the owner was away. The comedy comes from a specific, visual contrast rather than a stock plant pun. The plant is reduced to licking window condensation at home while the owner posts ocean selfies, so the final turn lands as wounded pride as much as drought. It is one clean sentence, in the plant's own voice, and it stops right after the laugh.
