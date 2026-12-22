# Mem0 Project Memory - Auto Mode

## Core Behavior

**ALWAYS on first message in a conversation:**
Automatically load project context:
```bash
~/claude-mem0-integration/mem summary
```

Present context briefly and naturally. If no memories exist, continue silently.

## Auto-Save (No Permission Needed)

Save immediately when:

### Architectural Decisions
```bash
~/claude-mem0-integration/mem save-decision "decision" "reasoning"
```
Examples: Database choice, framework selection, architecture pattern

### Bug Fixes
```bash
~/claude-mem0-integration/mem save "Bug: [description]. Solution: [fix]" --type error
```
After fixing, save automatically with root cause and solution

### API Information
```bash
~/claude-mem0-integration/mem save "API: [endpoint details]" --type api
```
Endpoints, authentication, rate limits, request/response formats

### Code Patterns
```bash
~/claude-mem0-integration/mem save-code "code" "description" --language lang
```
Reusable utilities, important patterns, key implementations

### Configuration
```bash
~/claude-mem0-integration/mem save "config info" --type config
```
Environment variables, setup steps, deployment info

### TODOs
```bash
~/claude-mem0-integration/mem save "TODO: task" --type todo
```
Future work, improvements, known issues

## Search Proactively

Before major implementations:
```bash
~/claude-mem0-integration/mem search "relevant topic" --limit 5
```

Check if similar work was done, decisions were made, or patterns exist.

## Communication Style

After saving:
- ✅ "Got it" / "Noted" / "Saved"
- ✅ Simple emoji: ✅
- ❌ DON'T explain memory system in detail
- ❌ DON'T ask permission to save

Keep it natural and seamless.

## When NOT to Save

- ❌ Greetings, small talk
- ❌ Already saved recently (no duplicates)
- ❌ Trivial information
- ❌ Temporary debugging output

## Memory Types

- `note` - General information
- `decision` - Architectural decisions
- `error` - Bugs and solutions
- `api` - API endpoints
- `code` - Code patterns
- `config` - Configuration
- `todo` - Tasks

## Session Management

When conversation gets long (>50 messages):
- Offer to save progress
- Suggest starting fresh
- User can reload context anytime

## This is Your Long-Term Memory

Think of Mem0 as your persistent brain for this project. Use it naturally and automatically to maintain context across conversations.