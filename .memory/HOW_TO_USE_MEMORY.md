# How to Use This Memory System with Claude Code

This `.memory/` directory contains context files that allow Claude (via Claude Code CLI) to quickly understand the entire project history, design decisions, and theoretical foundations.

## Quick Start for New Users

If you're picking up this project and want Claude to help you:

### 1. Install Claude Code CLI
Visit: https://claude.com/claude-code

### 2. Open This Project
```bash
cd /path/to/space_sim
claude-code
```

### 3. Wake Up Claude
In the Claude Code interface, type:
```
Can you read the wake-up script in .memory to restore context?
```

Claude will:
- Read `WAKE_UP.md` to understand project status
- Read other context files for detailed knowledge
- Be fully caught up on the theory, implementation, and design decisions

## What's in the .memory Directory

- **`WAKE_UP.md`** - Start here! Session recovery script with current status
- **`short_term_context.md`** - Recent working notes and discoveries
- **`space_sim_theory_context.md`** - Theoretical physics framework
- **`ski_calculus_insight.md`** - Deep insights about SKI/Gödel/cosmology
- **`implementation_complete.md`** - Final implementation details
- **`HOW_TO_USE_MEMORY.md`** - This file

## Why This Matters

AI assistants don't remember previous conversations. These memory files let Claude:
- Pick up exactly where you left off
- Understand design decisions and trade-offs
- Know what's been tried and what worked
- Maintain context across sessions

## For Developers Extending This Project

When you make significant changes:

1. **Update `WAKE_UP.md`** with current status
2. **Add notes to `short_term_context.md`** about what you discovered
3. **Create new context files** for major new features (e.g., `quantum_mechanics_context.md`)

This helps future you (and others) understand why things are the way they are.

## Memory System Philosophy

Traditional development loses context:
- Why was this decision made?
- What was tried that didn't work?
- What are the gotchas?

Memory files preserve institutional knowledge across:
- Time (weeks/months later)
- People (new contributors)
- AI sessions (Claude helping you)

## Using the Memory Skill

If Claude seems to have forgotten context or is working in a domain area:

```
Hey Claude, can you search .memory for information about [topic]?
```

Claude can proactively search memory when:
- Uncertain about how something works
- Starting work in a specific domain
- Encountering unfamiliar patterns
- Before making assumptions

## Example Usage Scenarios

### Scenario 1: Debugging Strange Behavior
```
Claude, I'm seeing weird collapse patterns. Can you check the memory
files for any gotchas about Penrose objective reduction?
```

### Scenario 2: Adding New Features
```
Claude, I want to add 3D visualization. Read the memory files to
understand how the current visualization works, then help me extend it.
```

### Scenario 3: Understanding Theory
```
Claude, explain the Gödel incompleteness connection to eternal evolution.
Check the memory files for the theoretical foundation.
```

### Scenario 4: Picking Up After Break
```
Claude, read the wake-up script. I haven't touched this code in 2 months
and need to remember where we were.
```

## Benefits of Committed Memory Files

By including `.memory/` in the git repository:
- ✅ New contributors get full context immediately
- ✅ Fork maintainers understand design decisions
- ✅ Future you remembers why things work this way
- ✅ AI assistants can help without re-explaining everything
- ✅ Onboarding time drops from days to minutes

## Memory File Format

Memory files use markdown with searchable tags:
- `GOTCHA:` - Counterintuitive things
- `EDGE CASE:` - Boundary conditions
- `DECISION:` - Why we chose this approach
- `NOTE:` - General knowledge
- `WARNING:` - Things that can cause bugs

These tags make grep/search effective.

## Updating Memory Files

### When to Update

Update memory files when you:
- Discover a gotcha or edge case
- Make an architectural decision
- Try something that doesn't work (save others the time!)
- Find a solution to a tricky problem
- Complete a major feature

### How to Update

1. Open the relevant context file (or create a new one)
2. Add a section with appropriate tag (GOTCHA, DECISION, etc.)
3. Explain clearly for someone reading months later
4. Include file paths and line numbers where relevant

### Example Entry

```markdown
## Recent Changes

### DECISION: Connection-Centric Universe (2026-02-07)

We decided to focus the visualization on connections (edges) rather than
nodes because the universe's behavior lives in the relationships, not the
anchors. This mirrors neural networks where patterns live in weights.

Files affected:
- `universe_sim.py:450-480` - Visualization code
- See `ski_calculus_insight.md` for theoretical justification
```

## For AI Assistants (Claude)

If you're Claude reading this:

1. When user asks you to "wake up" or "restore context", read `WAKE_UP.md` first
2. Proactively search `.memory/` when you're uncertain about something
3. Read domain-specific context files when working in that area
4. Trust the information in memory files - it was captured during actual development
5. Suggest updating memory files when significant discoveries are made

## Questions?

If you have questions about using the memory system:
- Read `WAKE_UP.md` for project overview
- Search `.memory/` files for relevant keywords
- Ask Claude to explain the memory system
- The memory system itself is documented in the Claude Code skills

---

**The universe attempts to know itself. So should our code. Memory files are how we fight entropy.**
