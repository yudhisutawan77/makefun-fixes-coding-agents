# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yudhisutawan77/makefun-fixes-coding-agents/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yudhisutawan77/makefun-fixes-coding-agents/reward.svg)](https://make.fun)
[![Score](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yudhisutawan77/makefun-fixes-coding-agents/score.svg)](https://make.fun)

Entry for the [make.fun](https://make.fun) competition
**One Sentence That Fixes Coding Agents**
(`u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`).

## The sentence

> Never call an API, function, or flag you have not confirmed exists in this codebase, and never claim the work is done until you have run the tests and quoted the result.

169 characters. Paste it into a system prompt or `CLAUDE.md` unchanged.

## Why this fix

It closes two loops coding agents actually skip:

1. **Hallucinated APIs** — the agent may not call an API, function, or
   flag it has not confirmed exists in the codebase it is working in.
2. **Broken verification** — the agent may not claim the work is done
   until it has run the tests and quoted the observed result, not a
   guess about what should have happened.

## Run

```sh
python3 main.py
```

Writes the sentence (plus a trailing newline) to `ENTRY_OUT`
(file or directory), else `MAKEFUN_OUTPUT_DIR/entry.txt`, else
`/output/entry.txt`, else `entry.txt` in the current directory.
