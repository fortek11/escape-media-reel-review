# Escape Media notes translated into a 100-point review

The five notebook pages and spoken walkthrough supply the criteria. This implementation gives 20 points each to stopping, delivering and earning a share, 15 each to sustaining attention and directing action, and 10 to authenticity. Keep weights fixed across cuts so revisions are comparable.

Each numbered check earns 5 for clear, specific execution, 2.5 for partial, delayed or ambiguous execution, and 0 for absent or actively counterproductive execution. Check 9 uses the timing formula instead. Judge the intended viewer's experience. Credit one effective technique fully. Avoid multiple deductions for a single issue unless each has a distinct observable consequence.

## Opening hook · 20

1. **Stop** — a concrete reason to pause lands by about 1.2s. Partial if first effective by 3s, zero if later or absent. Use the clip's end for shorter clips.
2. **Recognition** — the intended viewer quickly recognizes their identity, desire, conflict or situation. A familiar scene can do this without naming a niche.
3. **Reason to stay** — a question, contrast, surprise, emotion or visible result creates a specific expectation.
4. **Execution** — the strongest cue is understandable at feed speed. Text, visuals and audio reinforce one another where used. One channel can carry the whole hook.

Check text length, contrast and reading time. “Business owners 😮😮” can identify the viewer while leaving the promise vague. Test a sharper line tied to the actual payoff. A spectacular shot and a disarmingly rough phone clip can both interrupt scrolling. Listen for an arresting first word, comic effect, impact, music or intentional silence. Only describe music as trending with current evidence.

## Body and idea · 20

5. **Simplicity** — one immediately understandable truth, fear, situation or desire, with little prerequisite explanation.
6. **Relatability** — a real-world detail, exchange or example makes the situation recognizable. Name the moment.
7. **Exaggeration** — a reaction, escalation, comparison or reveal heightens that truth. A quiet but vivid demonstration can do this. Keep factual claims accurate.
8. **Payoff** — the body resolves the specific opening promise with an answer, demonstration, transformation or punchline before asking for action. Identify the payoff time or the missing answer.

## Micro-hooks and pacing · 15

9. **Cadence** — use 0, the times of meaningful renewals after the opening, and duration as ordered boundaries. For each gap g in seconds, count max(0, g − 10) overdue seconds. Award 5 × (1 − total overdue seconds / duration). Keep precision until totaling. Show any gap over 10s even if the numerical deduction is small. Seven to ten seconds is a planning interval. Earlier purposeful changes are fine. A clip up to 10s needs no extra renewal.
10. **Renewal quality** — a new reason to stay arrives through a reveal, turn to camera, change of angle, illustrative B-roll, animation, effect, sound, question or shift in stakes. Exclude empty cuts and repeated zooms. For a short uninterrupted beat, judge whether the action or dialogue develops through the payoff. A longer static stretch with no development earns zero here.
11. **Economy** — each beat advances the story and remains legible. Mark filler, repeated setup, rushed proof or an ending that lingers. A held shot can build tension.

Example — a 26s Reel with real renewals at 8s and 21s has gaps of 8, 13 and 5s. Three seconds are overdue. Check 9 earns 4.42/5. Try moving the reveal to 17s, making the gaps 8, 9 and 9s. Check that the story still works.

## Shareability · 20

12. **Sender** — identify a particular viewer who would want to forward this.
13. **Recipient** — name the person in that viewer's life who would immediately get it. “Everyone” is weak evidence.
14. **Motive** — complete “I'd send this to ___ because ___.” Look for a useful warning, a shared joke, an indirect request, recognition or a strong feeling. Quote the trigger.
15. **Forwardable moment** — the recipient can understand the point without the creator's backstory or an explanatory DM. A “share this” prompt alone earns no credit here.

For an iPhone unboxing, “Bhai dilade” gives a viewer a playful way to ask a friend for the phone. Preserve the relationship and humor when adapting the idea. Never force this line onto unrelated content.

## Authenticity and trust · 10

16. **Credibility** — a personal detail, natural reaction, real demonstration or credible evidence makes the message feel earned. Describe visible cues without claiming to know if the creator is sincere.
17. **Presentation** — the style supports connection and comprehension. Keep useful pauses, casual framing and natural imperfections. Fix noise that obscures the key line. Avoid prescribing expensive polish or adding fake flaws.

## CTA and business fit · 15

18. **Clarity** — identify the next action in speech or on screen. Full credit for one unmistakable action, partial for an implied or competing ask, zero for none. Distinguish a caption-only CTA from one in the video.
19. **Friction** — simple actions include comment, like, follow or send. Complex paths include DM workflows, profile → bio link → registration. Reward the shortest clear path justified by the benefit. Explain missing steps. A complex CTA can earn full credit.
20. **Goal fit** — match the benefit and timing to reach → awareness → brand trust → sales. A joke may earn a send, a tutorial may earn a follow, and a proven offer may earn a registration. Explain why the viewer should act now. If no next action can be identified, award zero on 18–20 and explain the tradeoff for intentionally CTA-free work.

## Calculation

Sum all checks and round once to the nearest whole point, halves upward. For unknown checks give a lower bound from known points and an upper bound adding 5 for each unknown. Report coverage. Never award missing evidence a default midpoint. A confirmed absence is known. Use the optional calculator with 20 space-separated values in order, writing auto for check 9 and ? for unknowns. Supply all renewal times in seconds after --beats, leaving that list empty for a verified uninterrupted clip.

    python3 scripts/score.py 26 5 5 2.5 5 5 5 2.5 5 auto 5 2.5 5 5 5 5 5 5 5 2.5 5 --beats 8 21

Treat a failed opening, missing payoff or impossible CTA as a priority even if the total looks high. Rank edits by the viewer decision they could change. Do not subtract extra penalties.
