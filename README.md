# honest-backtest-research

**A skill for Claude Code, Codex and other terminal agents that keeps trading backtests honest.**

AI agents make testing free: a thousand strategy variants in an afternoon. The more you try, the better the best one looks by pure luck. This skill turns the agent's speed into an advantage by making every experiment leave a trail, and every claim face data it has never seen.

It came out of a real research project: 21 rounds and ~1,333 variants of a crypto strategy. The best one made 6.3% a year in the backtest and 1.4% a year on 83 coins it had never seen. Read the story: [Medium article](https://medium.com/@mroncerogago/i-let-an-ai-agent-test-1-333-trading-strategy-variants-5b78f48e2f85?sharedUserId=mroncerogago).

## The seven guardrails
1. **Hypothesis with a cause.** Who loses money, and why?
2. **Research ledger with a trial counter.** Every round is logged; the count sets the luck threshold.
3. **Clean vs burned data.** Never validate on data that has influenced a decision.
4. **Pre-registration before downloading,** with SHA-256 hashes of the scripts (`scripts/prereg_hash.py`).
5. **One engine with regression tests.**
6. **Test the test** on random walks and shuffled data before running it on real data.
7. **Reality checks and a written decision framework:** halves, episodes, leave-top-k-out, permutations, benchmarks, power, deflated Sharpe (`scripts/deflated_sharpe.py`, `scripts/episodes.py`).

## Install

**Claude Code (plugin marketplace):**
```
/plugin marketplace add mronceroo/honest-backtest-research
/plugin install honest-backtest-research@honest-backtest
```

**Any agent (Claude Code, Codex, Cursor…) with the open `skills` CLI:**
```
npx skills add mronceroo/honest-backtest-research
```

**Manual:** copy `plugins/honest-backtest-research/skills/honest-backtest-research/` to:
- Claude Code: `~/.claude/skills/` (or `.claude/skills/` in a project)
- Codex: `~/.codex/skills/` (or `.codex/skills/` in a project), then restart Codex

**Agents without skill support:** paste [`AGENTS.md`](AGENTS.md) into your project's `AGENTS.md` or `CLAUDE.md`.

## Use
Just ask your agent to backtest, optimise or validate a strategy. The skill triggers on its own. Or invoke it directly: *"Use honest-backtest-research to pre-register this test."*

## What's inside
```
plugins/honest-backtest-research/skills/honest-backtest-research/
├── SKILL.md
├── references/   prereg, ledger and decision-framework templates · reality checks
└── scripts/      prereg_hash.py · deflated_sharpe.py · episodes.py
```

Not financial advice. MIT licensed.
