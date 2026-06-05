# New Tools to Explore

Tracking Claude/Anthropic features and integrations worth exploring but not yet actively used.

## To Try

| Tool | Why | Status | Notes |
|------|-----|--------|-------|
| DoAnything | Long-running autonomous agents (weeks/months) with own email, web browsing, project management | Alpha just launched | doanything.com by @thegarrettscott. Powered by Opus 4.5. Agents have: email (send/receive), phone (AI voice), browser (any website), deep research, code execution, file/doc creation, website building, image gen, subagent spawning, slides. Key differentiator: agents work *independently* for extended periods, not just single tasks. Sam Korus: "Playing with Do Anything is like the first time you used chatgpt." Relevant for ehoy multi-agent vision. |
| Zo Computer | Hosted AI personal server — unified workspace, file storage, automations, MCP hosting | Shiny object | zo.computer. ehoy-adjacent vision but hosted product with caps. Founder @zocomputer is Twitter mutual. See #128. Verdict: constraints at limit will chafe (5-50 service caps, credit-based AI, no BYOK). But SSH + container export is decent. Worth scoping if need hosted compute for MCPs. |
| Claude for Excel (beta) | Spreadsheet automation | Untested | Saw it, adding to workflow when spreadsheet tasks come up |
| Computer Use Environment | Full Linux VM for deliverables | Partially understood | Has `/mnt/skills/` with detailed instructions for docx/pptx/xlsx/pdf creation. Separate from Windows filesystem — Claude's computer, not Minh's. Good for generating polished outputs. |
| Persistent Artifact Storage | Stateful artifacts across sessions | No use case yet | MCP read-write is more flexible + locally savable. Revisit if a use case emerges. |
| AI-Powered Artifacts | Artifacts calling Claude API | Quirky potential | Could be useful for specialized sub-agents inside artifacts. No specific need yet. |

## Considered but Deprioritized

| Tool | Reason |
|------|--------|
| Memory User Edits | Ship of Theseus concern — edits might get filtered out as memory evolves. Prefer letting memory accumulate naturally. |

## Already Using Well

**Connectors (frequently used):**
- Google Drive — Connected
- Gmail — Connected
- Google Calendar — Connected
- GitHub — Connected
- Linear — Connected

**Desktop MCPs (active):**
- Filesystem MCP — every chat, primary for local read/write
- Windows-MCP — GUI automation, see details below
- Slack MCP (korotovsky) — HUD workspace DMs/channels. Desktop: read+write. CC: read-only. See `ehoy-data/slack/README.md`
- supermemory-mcp (LOCAL DEV) — semantic search
- PDF Tools — available

### Windows-MCP Deep Dive

**Repo:** https://github.com/CursorTouch/Windows-MCP

**Tools we use:**
| Tool | Usage |
|------|-------|
| State-Tool | Every session for chat title/URL/time. Primary interface. |
| Click-Tool | GUI automation |
| Type-Tool | Text input |
| Shortcut-Tool | Keyboard shortcuts |
| Powershell-Tool | Shell commands |

**Tools to explore:**
| Tool | Potential use | Notes |
|------|---------------|-------|
| Clipboard-Tool | Copy/paste workflows, form filling, data extraction | Haven't used yet |
| Scrape-Tool | Web content extraction without browser switch | Alternative to web_fetch for visible pages |
| Resize-Tool | Window management for multi-app workflows | |
| Drag-Tool | File operations, UI interactions | |

**State-Tool parameters:**
| Parameter | Effect |
|-----------|--------|
| `use_vision=True` | Include screenshot (slower, needs vision model) |
| `use_dom=True` | Extract browser DOM elements only (web automation) |
| (default) | Just a11y tree — fast, works with any LLM |

**Known quirks:**
- State-Tool may fail to read Claude Desktop's Document element (chat title/URL) when other apps are open. Maximize Claude or close other windows first.
- English as default Windows language preferred — other languages may break Launch-Tool.
- Type-Tool types entire content at once — not great for IDE coding.
- Can't select specific text sections in paragraphs (a11y tree limitation).
- Latency: 0.7-2.5 sec between actions depending on system load.

**Related project:** [Windows-Use](https://github.com/CursorTouch/Windows-Use) — agent built on Windows-MCP. Worth checking for patterns.

**Other:**
- Claude Code CLI + Cursor extension
- Past Chats Search (`conversation_search`, `recent_chats`) — for logging and summary
- Personal Preferences (heavily iterated)
- Memory System (passive accumulation)
- Deep Research (for heavy breadth search — Claude should proactively suggest when intent seems better served by it)

## Configured / Will Explore Later

| Tool | Status | Notes |
|------|--------|-------|
| Notion | Configure | Has potential, not actively using yet |
| Stripe | Configure | Has potential, not actively using yet |
| Zapier | Configure | Has potential, not actively using yet |
| Claude in Chrome | INCLUDED | Browsing agent, will explore |
| Hugging Face | Disconnected | — |

## Hardware Experiments (Future)

| Project | Notes |
|---------|-------|
| Claude vending machine | Physical hardware + Claude integration |
| Claude fridge | Physical hardware + Claude integration |

Task #75 tracks this.

---

*Created 2026-01-04*
