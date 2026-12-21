<p align="center">
  <img src="assets/escape-media-black.webp" alt="Escape Media" width="300">
</p>

# Escape Reel Review

Review Instagram Reels in **Claude Code** or **OpenAI Codex**. Get a timestamped edit list before publishing, or bring Instagram Insights after publishing to see where viewers skipped, shared, or visited your profile.

[Install for Claude Code](#claude-code) · [Install for Codex](#openai-codex) · [Try a review](#try-a-review) · [Scoring rubric](references/rubric.md)

## Choose a workflow

| When | What to provide | What you get |
| --- | --- | --- |
| Before publishing | A video file or playable Reel link | A score out of 100, a moment to keep, up to three priority fixes, and a revised opening and CTA |
| Planning a shoot | An idea or script, intended viewer, and goal | A filmable sequence with a hook, body, attention resets, and call to action |
| After publishing | Reel Insights screenshots or figures and time since posting | A breakdown of skip rate, share rate, and attributed profile visits, with a suggested measurement to check next |

If you request both reviews, you get separate reports. The creative score stays independent of measured performance.

## Installation

Choose the app you use. The commands below require Git and work in macOS, Linux, or Git Bash. The destination folder uses the skill's invocation name, `escape-reel-review`. If a copy is already installed, use it directly and avoid creating a duplicate.

### Claude Code

Install for your user account across projects.

```bash
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/fortek11/escape-media-reel-review.git "$HOME/.claude/skills/escape-reel-review"
```

Start a new Claude Code session and type `/escape-reel-review` to select the skill. For a single project, clone into `.claude/skills/escape-reel-review` at the project root instead. See [Claude Code skills](https://code.claude.com/docs/en/skills).

### OpenAI Codex

Install for your user account across projects.

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/fortek11/escape-media-reel-review.git "$HOME/.agents/skills/escape-reel-review"
```

Open a new Codex session and select `$escape-reel-review` from the skills menu. Restart Codex if the skill doesn't appear. For one repository, clone into `.agents/skills/escape-reel-review` at its root instead. See [OpenAI's skills guide](https://developers.openai.com/codex/skills/).

### Media tools

The instructions and rubric work without extra packages. The optional [score calculator](scripts/score.py) uses Python 3. The [local video helper](scripts/inspect_reel.py) also needs FFmpeg and ffprobe. On macOS with Homebrew, install missing tools with `brew install python ffmpeg`.

The helper extracts opening frames, preview sheets, the final frame, and audio when present. It writes local files and requires a new output folder. Your assistant needs suitable image and audio tools to interpret them. Use a private working folder outside the repository for footage, extracted media, and Insights screenshots.

## Try a review

Attach a clip or give the assistant a file path it can read. If Instagram only shows a login page or thumbnail, use an MP4 or MOV. Mention the intended audience and the action you want viewers to take.

**Claude Code · Before publishing**

```text
/escape-reel-review Review my attached Reel for first-time founders.
I want them to send it to their co-founder. Score the cut, show me
where attention could drop, and rewrite the opening in Hinglish.
```

**Codex · After publishing**

```text
$escape-reel-review Analyze my Reel 48 hours after posting.
10,000 views, 29% skip rate, 160 shares, 90 attributed profile visits.
What can I conclude without a historical baseline?
```

Either workflow works in either app. For the second example, the report should show a **29% skip rate**, **1.6 shares per 100 views**, and **0.9 profile visits per 100 views**. The skip rate meets the rubric's target. The other two rates need comparable posts for context.

## How the creative score works

| Category | Points | Editorial question |
| --- | ---: | --- |
| Opening hook | 20 | What can the intended viewer see, hear, or read in the first 1.2 seconds? |
| Body and idea | 20 | Does a familiar situation build to a clear payoff? |
| Micro-hooks and pacing | 15 | Does the viewer get a fresh reason to stay roughly every 7–10 seconds? |
| Shareability | 20 | Who would send this to whom, and what would it say for them? |
| Authenticity and trust | 10 | Which detail makes the message credible? |
| Call to action | 15 | Is the next step clear and worth the effort? |
| **Total** | **100** | **20 checks worth up to five points each** |

For example, a 26-second Reel with meaningful changes at 8s and 21s has a 13-second gap. Moving the second reveal to 17s produces intervals of 8, 9, and 9 seconds. The reviewer also checks whether that move improves the story.

The [creative workflow](references/pre-publishing.md) reports a provisional range when evidence is missing. The [measurement guide](references/metrics.md) explains the separate three-second skip window, reporting limits, and benchmarks.

## Updates

For a Git installation, run the command corresponding to your app.

```bash
# Claude Code
git -C "$HOME/.claude/skills/escape-reel-review" pull --ff-only

# OpenAI Codex
git -C "$HOME/.agents/skills/escape-reel-review" pull --ff-only
```

## Method and attribution

This independent skill adapts personal notes from an Escape Media content masterclass. The weights and timing formula are custom editorial choices. The score measures alignment with this framework and cannot predict virality. The project has no official affiliation with Escape Media, Instagram, Anthropic, or OpenAI.
