# Lesson 31: context in big codebases and long sessions

| File | Role |
|---|---|
| [notes/scratchpad.md](notes/scratchpad.md) | Key findings the agent writes down while exploring, so they survive `/compact` or a new session. |
| [manifest.json](manifest.json) | Which agents are done or running, and where each saved its state. |
| [state/mapper.json](state/mapper.json), [state/test_gen.json](state/test_gen.json) | Each agent's saved progress. |
| [resume_coordinator.py](resume_coordinator.py) | Reads the manifest, skips finished agents and builds each unfinished agent's restart prompt. |

```bash
cd learning/domain-5/code/lesson31_context
python resume_coordinator.py          # no API call: shows the restart plan
python resume_coordinator.py --run    # sends the restart prompt to Claude
```

**In Claude Code:** ask it to keep `notes/scratchpad.md` up to date as it explores ("write each key finding to notes/scratchpad.md"). After `/compact`, or in a fresh session, start with "Read notes/scratchpad.md first".
