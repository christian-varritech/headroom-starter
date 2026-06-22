# Headroom Starter

**Ship AI features faster with token compression that just works.**

A production-ready starter for integrating [headroom](https://github.com/chopratejas/headroom) — the 60-95% token compression library that's taking over AI development.

## Why This Exists

Every AI developer hits the same wall: token costs explode when you're shipping RAG, agent conversations, or log analysis to LLMs. Headroom compresses outputs, logs, files, and RAG chunks **before** they reach the model — same answers, way fewer tokens.

This repo gives you a fork-it-ready foundation to build your own compressed AI pipeline in hours, not days.

## Quick Start

```bash
# Install the library
pip install headroom

# Or use the MCP server
npx -y @headroom/mcp-server
```

## What You Get

- ✅ **Library integration** — Python/TypeScript SDKs
- ✅ **MCP server** — Drop into any AI agent workflow
- ✅ **Proxy mode** — Compress on the fly without code changes
- ✅ **RAG optimizer** — Shrink your knowledge base chunks
- ✅ **Log compression** — Feed full logs to agents affordably

## The Numbers

| Input Type | Typical Compression | Token Savings |
|------------|---------------------|---------------|
| Code logs | 70-85% | $15 → $3 per 100K tokens |
| RAG chunks | 60-75% | 10K docs in same context window |
| Agent conversations | 50-65% | 3x longer session history |
| File analysis | 80-95% | Whole repos in one prompt |

## Architecture

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│ Your App    │ →  │  Headroom    │ →  │ LLM API     │
│ (logs/RAG)  │    │  Compressor  │    │ (Claude/GPT)│
└─────────────┘    └──────────────┘    └─────────────┘
     100K tokens         25K tokens        Same answer
     $3.00 cost          $0.75 cost        75% savings
```

## License

MIT — fork it, ship it, make it yours.

## Built by

**Varritech** — We build AI infrastructure that doesn't break the bank.

[Christian Varriale](mailto:christian@varritech.com)

---

**Bold ideas wait for no one.** 🚀
