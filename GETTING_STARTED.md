# Getting Started

A complete, non-technical installation and usage guide for the Local SEO Blog Engine.

If you can install software and copy-paste commands, you can run this engine. No coding required. No API keys to buy. Plan 45-90 minutes for first-time setup, then 8-12 minutes per article afterward.

---

## What this engine does (in plain English)

You type a blog topic and your client's basic information into a file. The engine reads:

- A vertical-specific niche pack (the engine ships with self-storage as the reference example; you can fork it for HVAC, dental, plumbing, or any local-SEO vertical)
- The current Google search results for your topic (live)
- Your client's own facility data, voice, and customer reviews

Then it writes a complete blog article that:

- Reads like a 15-year operator in the target vertical wrote it (not like AI)
- Includes proper SEO meta tags and structured data
- Cites real industry sources
- Quotes real customer reviews from your client
- Passes AI-detection tools below 5%
- Scores 80+ on SEO quality rubrics

Output: a single file you hand to your CMS publisher. Done in 8-12 minutes per article.

---

## Step 1: Install VS Code (if you don't have it)

VS Code is a free code editor from Microsoft. It is the home base for the engine.

1. Go to https://code.visualstudio.com/
2. Click "Download" - it auto-detects your operating system (Windows, Mac, Linux).
3. Run the installer. Use defaults; no special configuration needed.
4. Open VS Code once after installing to confirm it works.

If you already have VS Code, skip to Step 2.

---

## Step 2: Install the Claude Code extension in VS Code

The Claude Code extension is what runs the engine inside VS Code.

1. Open VS Code.
2. On the left sidebar, click the **Extensions** icon (looks like 4 squares with one floating).
3. In the search bar, type: `Claude Code`
4. Find the official extension **published by Anthropic** and click **Install**.
5. Once installed, click the Claude icon that appears in the left sidebar.
6. Sign in with your Anthropic account (or sign up if you don't have one).

You'll need a Claude.ai subscription with Claude Code access (Pro, Max, or higher). The engine is designed to work within typical Pro-tier usage limits for moderate volume (4-12 articles per month). For higher volume, the Max plan or pay-as-you-go pricing covers it.

**Verify it works:** open the Claude panel in VS Code, type a quick message ("hello"), and confirm Claude responds. If yes, you're set.

---

## Step 3: Install Python (if you don't have it)

The engine uses small Python scripts for things like checking that URLs work and validating SEO data. You don't write any Python; you just need Python installed so the scripts can run.

### Windows

1. Go to https://www.python.org/downloads/
2. Click "Download Python 3.12" (or any 3.11+ version).
3. Run the installer.
4. **IMPORTANT:** check the box "Add python.exe to PATH" before clicking Install. This is the easy-to-miss step.
5. Click Install.

### Mac

1. Open Terminal (Cmd+Space, type "Terminal", Enter).
2. If you have Homebrew: `brew install python@3.12`
3. If not, go to https://www.python.org/downloads/ and download the macOS installer.

### Linux

Most Linux distros have Python preinstalled. Open a terminal and run:
```
python3 --version
```
If it shows 3.11 or higher, you're done. If not, your distro's package manager handles it (`sudo apt install python3.12` on Debian/Ubuntu).

**Verify it works:** open a terminal (or VS Code's terminal: View > Terminal) and type:
```
python --version
```
You should see something like `Python 3.12.0`. If you see "command not found," Python is not on your PATH. On Windows, re-run the installer with "Add to PATH" checked.

---

## Step 4: Download the engine

You have two options:

### Option A: Download the zip (simplest; no Git needed)

1. Download the repo as a zip from GitHub, or `git clone` it.
2. Extract it to a folder you'll remember. For example:
   - Windows: `C:\engines\local-seo-blog-engine\`
   - Mac: `~/engines/local-seo-blog-engine/`

### Option B: Clone from GitHub (if the engine is hosted on GitHub)

1. Open VS Code.
2. From the menu: View > Command Palette (or `Ctrl+Shift+P` / `Cmd+Shift+P`).
3. Type "Git: Clone" and select it.
4. Paste the repository URL.
5. Pick a folder to clone into.
6. When VS Code asks if you want to open the cloned folder, click Yes.

---

## Step 5: Open the engine in VS Code

1. Open VS Code.
2. File > Open Folder (or `Ctrl+K Ctrl+O` / `Cmd+O`).
3. Navigate to the `local-seo-blog-engine` folder you just extracted or cloned.
4. Click "Select Folder" (Windows / Linux) or "Open" (Mac).

VS Code will open the folder. You'll see the file tree on the left. Look for these key folders:

- `.claude/` - the agent and command definitions (don't edit unless you know what you're doing)
- `knowledge/` - the 32-file knowledge base (read-only reference)
- `clients/` - where you store one yaml file per client
- `briefs/` - where you write the topic brief for each article
- `output/` - where the engine writes finished articles
- `docs/` - documentation
- `tools/` - Python utility scripts

**Verify the engine is loaded:** open the Claude Code panel (left sidebar). You should see the engine's commands available when you type `/`.

---

## Step 6: Run the smoke test (optional but recommended)

This confirms the Python tools work on your machine.

1. Open VS Code's terminal: View > Terminal.
2. Type:
   ```
   python tests/smoke_test.py
   ```
3. You should see `8/8 tests passed`.

If any tests fail, see [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md). Most failures are about Python not being on PATH; re-do Step 3.

---

## Step 7: Pick (or build) your niche pack

The engine is vertical-agnostic at its core but needs a niche pack for the specific vertical you're writing for. A niche pack is a folder under `knowledge/niche/<slug>/` with 9 files that capture the vertical's customer personas, terminology, seasonality, SERP patterns, regulatory landscape, authority signals, competitor archetypes, and topic clusters.

### Option A: Use the bundled self-storage pack

The repo ships with a complete self-storage niche pack at `knowledge/niche/self-storage/`. If you're writing for a self-storage operator, you're done. Skip to Step 8.

### Option B: Build a new niche pack for your vertical

If you're writing for HVAC, dental, law, plumbing, or any other local-SEO vertical:

1. Copy the blank template:
   ```
   cp -r knowledge/niche/_template knowledge/niche/<your-vertical-slug>
   ```
   (Replace `<your-vertical-slug>` with a short identifier like `hvac`, `dental`, `personal-injury`, etc.)

2. Open the new folder in VS Code and fill in each of the 9 files. Plan 15-30 hours of focused research for a quality pack. Use `knowledge/niche/self-storage/` as a reference.

3. Read [docs/BUILD_A_NICHE_PACK.md](docs/BUILD_A_NICHE_PACK.md) for the full walkthrough on how to research and structure a niche pack efficiently.

The niche pack is reusable across all clients in that vertical. You build it once; you write articles for many operators with it.

---

## Step 8: Onboard your first client

The engine cannot produce quality articles without client-specific data: the operator's voice, their facility specs, their customer reviews, their local market. You collect this once per client, then reuse for every article you write for them.

### Method A: Guided interview (recommended)

1. In the Claude Code panel, type:
   ```
   /client-onboard your-client-slug
   ```
   Replace `your-client-slug` with a short identifier (e.g., `acme-storage-austin`). No spaces; use hyphens.

2. The engine walks you through 5 data domains, asking questions one at a time:
   - **Voice fingerprint** - how the operator actually speaks
   - **Business dossier** - facility facts, prices, hours, security
   - **Per-location context** - neighborhoods, employers, climate
   - **Review corpus** - real customer reviews (verbatim)
   - **Content guardrails** - topics off-limits, legal review needs

3. Plan 4-6 hours total for a single-site operator. You can do it in chunks; the engine saves your progress after each domain.

4. The output is a file at `clients/your-client-slug.yaml`. Review it for accuracy.

### Method B: Manual fill (faster if you have all the data ready)

1. In VS Code, navigate to `clients/_template.yaml`.
2. Copy it: `clients/_template.yaml` -> `clients/your-client-slug.yaml`.
3. Open the new file and fill in every field with the operator's actual data.
4. Save.

The template has comments explaining what goes in each field. Take your time on the voice fingerprint section - that's the field that most determines whether the article sounds like the operator or like AI.

**Tip:** for the review corpus, ask the operator to forward you the last 50 Google / Yelp / Facebook reviews. Paste them into the yaml verbatim. Sanitize last names (e.g., "John S." instead of "John Smith"). The engine will automatically strip phone numbers, emails, and full addresses.

---

## Step 9: Write your first brief

A brief tells the engine what article to write. Briefs live in the `briefs/` folder.

1. In VS Code, copy `briefs/_template.md` to `briefs/your-first-article.md` (any name works).
2. Open the new file.
3. Fill in:
   - `target_keyword` - the exact phrase someone would type into Google
   - `intent_archetype` - leave as `auto` to let the engine decide
   - `client_slug` - the slug from Step 7 (e.g., `acme-storage-austin`)
   - `primary_persona` - look at `knowledge/niche/<your-niche>/customer_personas.md` for the named personas in your niche pack; pick the closest match
   - `business_goal` - one sentence on why this article exists
   - The optional sections (target unit, working angle, internal link targets, custom notes)

4. Save the file.

Example brief:
```markdown
# Brief: Climate-Controlled Storage Worth It in Austin?

target_keyword: is climate controlled storage worth it austin
intent_archetype: auto
client_slug: acme-storage-austin
primary_persona: downsizer-relocation
business_goal: Drive informed shoppers to our climate-controlled units page

## Target unit / qualifier
10x10 climate-controlled

## Working angle
The case that climate-controlled IS worth it for Austin's specific climate
(humid summers, occasional freeze) for furniture, electronics, and documents,
but NOT for general storage. Honest ROI breakdown.

## Internal linking targets
- /units/climate-controlled-10x10
- /pricing
- /facility/austin
```

---

## Step 10: Generate the article

Now the moment of truth.

1. In the Claude Code panel, type:
   ```
   /blog briefs/your-first-article.md
   ```

2. Watch the engine work. You'll see it announce each stage:
   - SERP research (live web search for your keyword)
   - Outline drafting
   - Voice writing (the operator-voice draft)
   - E-E-A-T amplification (injecting Experience, Expertise, Authority, Trust markers)
   - AI detection scrubbing (removing AI tells)
   - Schema generation (parallel) and Meta tag generation (parallel)
   - Quality audit (the 5-gate verdict)

3. Total time: 8-12 minutes. Don't close VS Code or interrupt.

4. When done, the engine prints a summary like:
   ```
   Delivery bundle ready: output/your-first-article-2026-05-10/DELIVERY.md
   SEO score: 87/100
   AI-detection: 4/100
   Word count: 1842
   ```

5. Open `output/<slug>/DELIVERY.md` in VS Code. This is the article + meta + schema + image briefs + audit, all in one file.

---

## Step 11: Read the delivery bundle and publish

The DELIVERY.md file has 10 sections:

1. **Meta and SEO data** - title tag, meta description, URL slug, Open Graph
2. **Article body** - the article itself
3. **JSON-LD structured data** - paste this into your CMS's structured data field or page header
4. **Image briefs** - what photos to upload and what alt text to use
5. **Internal linking plan** - which words link to which pages
6. **Source citations** - the URLs the article cites
7. **Implementation checklist** - what to verify before publishing
8. **Post-publication validation** - what to test after publishing
9. **Audit report** - the full quality verdict
10. **Bundle metadata** - cost, time, scores

Hand DELIVERY.md to whoever publishes to your CMS. They paste each section into the right CMS field. No translation work.

---

## The 5 slash commands explained

| Command | When you use it |
|---------|-----------------|
| `/blog briefs/<file>.md` | Generate a complete article. Your main command, used 90% of the time. |
| `/topic-research "<keyword>"` | Quick SERP intelligence on a keyword without writing the article. Use when planning your content calendar to triage what's worth pursuing. |
| `/client-onboard <slug>` | The 4-6 hour guided interview that builds a new client.yaml. Run once per new client. |
| `/benchmark briefs/<file>.md` | Generate the same brief through the full engine AND through a vanilla LLM (no knowledge base, no agents). Produces a side-by-side comparison report. Use this for sales calls and case studies. |
| `/deliver <slug>` | Re-assemble the delivery bundle from a completed pipeline run. Useful if you accidentally lost DELIVERY.md or need to regenerate it from the pipeline outputs. |

---

## Common tasks playbook

### "I want to write 4 articles this month for my client."

1. Already onboarded the client? Skip to step 2. If not, do Step 7 above.
2. Plan 4 keywords. Use `/topic-research` on each to confirm they're winnable.
3. Write a brief for each (`briefs/article-1.md`, `briefs/article-2.md`, etc.).
4. Run `/blog briefs/article-1.md`. Wait for delivery bundle.
5. Hand to the publisher.
6. Repeat for articles 2, 3, 4.

Total time: ~6 hours of your time across the month. The engine does the heavy lifting.

### "My client added a new location. How do I update their data?"

1. Open `clients/<slug>.yaml`.
2. Find the `locations:` section.
3. Copy the existing location entry as a template.
4. Update the values for the new location (city, neighborhoods, employers, etc.).
5. Save.

The engine picks up the change on the next `/blog` run.

### "My client says the article doesn't sound like them."

1. Open `clients/<slug>.yaml`.
2. Find the `voice:` section.
3. Add 2-3 more `signature_phrases` they actually use.
4. Update `example_speech` with a real sentence they would say.
5. Re-run the same brief: `/blog briefs/<file>.md`.
6. Have the operator review the new draft.

If after 2 voice-fingerprint rebuilds the operator still says "not me," the issue is usually that they cannot articulate their voice in writing. Workaround: have them mark up an existing competitor article with what they would change. Use that markup to update the voice section.

### "The audit returned FAIL. What do I do?"

1. Open `output/<slug>/07_audit_report.md`.
2. Read the verdict's "Required fixes" or "Reroute decision" section.
3. The audit names which agent to re-invoke and what specific guidance to give.
4. If it says "rerun voice-writer with [guidance]", that means: in the Claude panel, ask Claude to "rerun the voice-writer agent on this brief with the following guidance: [paste guidance]."

Common fixes:
- Missing E-E-A-T markers -> the client.yaml is thin on the relevant field. Add to client.yaml, then re-run.
- Citation failures -> a cited URL went 404. Find a replacement source and update the article.
- AI-detection still failing -> the voice fingerprint is too generic. Update the `voice:` section in client.yaml.

### "I want to demo this to a prospect on a sales call."

See [docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md). It's an 8-section call playbook with timing, talking points, and objection responses.

### "How do I update the engine to a new version?"

1. Download the new release zip from GitHub (or `git pull`).
2. Replace the engine folder with the new one. **Save your `clients/` and `briefs/` folders first** - these are your data; they should not be overwritten.
3. Run the smoke test: `python tests/smoke_test.py`.
4. Read the new version's release notes.

---

## Cost expectations

The engine runs entirely inside Claude Code. There is no third-party API to pay for. Your only cost is Claude usage, which is covered by your Claude Code subscription:

| Plan | What you get | Notes |
|------|--------------|-------|
| Claude.ai Free | Limited usage | Won't sustain regular article generation |
| Claude.ai Pro | Sonnet at higher quota | Sustains 4-12 articles per month comfortably |
| Claude.ai Max | Higher quota with Sonnet/Opus | Sustains 30+ articles per month |
| Pay-as-you-go API | Per-token billing | Predictable; ~$2-5 per article via Sonnet |

For most operators, **Claude Pro or Max is sufficient**. The engine respects prompt caching, which keeps costs low across multiple articles for the same client.

---

## What to do when stuck

1. **Read [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** - covers the common issues.
2. **Re-read [CLAUDE.md](CLAUDE.md)** - the engine's brain. Most "the engine did something weird" issues are explained by CLAUDE.md's operating rules.
3. **Check the smoke tests** - run `python tests/smoke_test.py`. If they fail, the tools are broken (not the agents).
4. **Open a GitHub issue** (if the engine is on GitHub) with: the slash command you ran, the brief, the client.yaml (sanitized), and the output folder.

---

## Quick reference card

```
INSTALL                              ONE-TIME PER CLIENT
1. VS Code                           1. /client-onboard <slug>
2. Claude Code extension             2. (4-6 hr interview)
3. Python 3.11+                      3. clients/<slug>.yaml saved
4. Open engine folder

PER ARTICLE (8-12 min)               KEY COMMANDS
1. Write briefs/<name>.md            /blog briefs/<file>.md
2. /blog briefs/<name>.md            /topic-research "<keyword>"
3. Read output/<slug>/DELIVERY.md    /client-onboard <slug>
4. Hand to publisher                 /benchmark briefs/<file>.md
                                     /deliver <slug>

THE BRAIN                            THE LIBRARY
CLAUDE.md                            knowledge/ (32 files)
                                     docs/
```

---

## Where to go next

- [README.md](README.md) - high-level engine overview
- [CLAUDE.md](CLAUDE.md) - the engine's operating rules (read this when something behaves unexpectedly)
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - how the multi-agent pipeline works internally
- [docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md) - sales call playbook
- [docs/PRICING_GUIDE.md](docs/PRICING_GUIDE.md) - what to charge clients
- [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) - common issues and fixes

Welcome to the engine. Now go ship articles.
