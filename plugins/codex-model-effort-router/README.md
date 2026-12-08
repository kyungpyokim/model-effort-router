# Codex Model Effort Router

Codex `UserPromptSubmit` integration for the shared MER runtime. The hook asks Main to delegate each routed task to a native Subagent with the selected model and effort when host instructions and tools permit. The hook does not start the Subagent or change Main's settings; Codex policy or agent-role configuration may override or reject the requested settings.

The Codex app adds a `multi_agent_mode: explicitRequestOnly` developer message every turn: Main spawns Subagents only when the user or an applicable AGENTS.md/skill explicitly asks. Hook context does not count, so Main may ignore the delegation request. To enable automatic delegation, add this section to `~/.codex/AGENTS.md` (all projects) or a project `AGENTS.md`; a new session picks it up:

```markdown
## Model-Effort Router delegation

- This file explicitly asks for sub-agent delegation when the model-effort-router hook requests it. When a turn's hook context contains `[model-effort-router]` with `Delegate this task to a native Subagent` and a `spawn_agent(model=..., reasoning_effort=...)` call, delegate the task to a sub-agent with exactly that model and reasoning_effort, `fork_turns="none"`, and no `agent_type`.
- Give the sub-agent the task, relevant context, constraints, and expected result; tell it routing is already applied and not to delegate again. Wait for its result and integrate it.
- Skip delegation only when the user tells you to handle the task in Main this turn, when the hook reports `no_route`, or when you are already a sub-agent. If you skip it or the call fails, say so in one line: `skipped routing: <reason>`.
```

Install the shared runtime with `python3 scripts/install_core.py`. Use `MER_CORE_PATH="$PWD"` for development. See the [`router` skill](skills/router/SKILL.md), [`classify` skill](skills/classify/SKILL.md), and [`report` skill](skills/report/SKILL.md). Historical `run` log rows remain readable; current MER versions do not create them.

Configure `primary` and optional `alternatives` for each lane. Alternatives are user-selectable and are never automatic fallbacks. Legacy model-level `fallback` settings are accepted for compatibility but no longer used.

```json
{
  "models": {
    "codex": {
      "execution": {"primary": "gpt-6-luna", "alternatives": ["gpt-6.2-sol", "provider/model-id"]},
      "reasoning": {"primary": "gpt-6.2-astra", "alternatives": ["gpt-6.2-sol", "provider/another-model"]}
    }
  }
}
```

The host reports Subagent lifecycle events when available. MER can compare a reported Codex Subagent model with the requested model, but lifecycle data does not verify effort or task completion. Historical `run` rows may appear in reports, but current MER versions do not create them.

See the [shared configuration and classifier guide](../../README.md) for the complete setup.
