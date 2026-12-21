---
title: Home
layout: home
nav_order: 1
description: A portable security-research workflow for Claude Code, OpenAI Codex, Cursor, and Devin.
permalink: /
---

<!-- The Pages site uses _layouts/home.html. This overview also works on GitHub. -->

# AgentBugHunter
{: .fs-9 }

A shared [Agent Skills](https://agentskills.io) catalog for authorized security
research in Claude Code, OpenAI Codex, Cursor, and Devin. [@tal7aouy](https://github.com/tal7aouy)
maintains this edition. The package is `claude-bughunter` and the CLI is `cbh`.
{: .fs-6 .fw-300 }

[Get started](#quickstart){: .btn .btn-primary .mr-2 }
[Browse the skill catalog](./skills.md){: .btn }
[View on GitHub](https://github.com/tal7aouy/AgentBugHunter){: .btn }

---

## What you get

- **85 skills** across recon, 58 web-app vuln-class + framework skills, enterprise
  platform attack, red-team tradecraft, and reporting — all **auto-loading by topic**,
  no invocation by name.
- **681 disclosed-report patterns** curated from public HackerOne reports — 633 now individually cited & auditable.
- **Enterprise attack matrices** — M365/Entra, Okta, SharePoint, vCenter, SSL-VPN,
  Android APK, supply-chain — with current 2024–2026 CVE chains.
- **Reporting + validation** — 7-Question Gate, VRT mapping, evidence hygiene,
  and a client-facing red-team deliverable format.
- **Burp MCP integration** and an engagement-folder scaffold.

## Quickstart

```bash
git clone https://github.com/tal7aouy/AgentBugHunter.git
cd AgentBugHunter
python3 -m pip install -e .
cbh install --harness all --scope user
cbh doctor --harness all
```

Then open Claude Code, Codex, Cursor, or Devin and describe what you're testing —
the relevant skill loads automatically:

```
> I'm testing acme.com, an in-scope HackerOne target. Start recon and
  rank the attack surface.
```

See the full [Installation guide](https://github.com/tal7aouy/AgentBugHunter/blob/main/INSTALL.md)
and [Usage guide](https://github.com/tal7aouy/AgentBugHunter/blob/main/USAGE.md).

## Stay in scope

This bundle is for assets you **own** or are **authorized to assess** (in-scope
bug-bounty programs, signed-RoE pentests, CTFs, your own lab). It ships
validation gates that auto-trigger on ambiguity. See the
[Security policy](https://github.com/tal7aouy/AgentBugHunter/blob/main/SECURITY.md).

---

## Sponsored by

[ApiSmart](https://www.apismart.ai/) unifies leading LLM, image, and video models
through one OpenAI-compatible API. Use one key to switch models, simplify billing,
and improve reliability with automatic failover.
