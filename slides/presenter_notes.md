# Presenter notes

Single source for what to say and do on every slide. `tools/write_presenter_notes.py` copies this into the
speaker notes of `slides/harness_short_story.pptx` and regenerates `slides/speaker_notes.json`, which holds the
spoken words only and is used for timing.

Format: one `## Slide N` block per slide. A line that starts with `[` is a stage direction: it shows in bold in the
notes and is never spoken. Every other line is spoken, word for word.

## Slide 1
[ON SCREEN] Title slide. Camera on if you use one.
[DO] Wait one second after you hit record, then start.
Hi everyone.
My short story is about one idea that took over agent engineering in 2026: the harness.
[POINT] The dark code box on the right.
I read four surveys posted to arXiv between June and October, and I will walk you through their taxonomies, the key techniques, the leaderboard and ablation evidence, and the metrics they recommend.
Then I will give my own two cents.
Every chart here is in my GitHub repository, with the data and code to regenerate it.
[CLICK] Next slide.

## Slide 2
[ON SCREEN] Two big numbers: 58.0% and 76.4%.
Let me start with one number.
[POINT] Orange 58.0% card.
On Terminal-Bench 2.0, Claude Opus 4.6 solves 58 percent of tasks inside Claude Code,
[POINT] Blue 76.4% card.
and 76.4 percent inside a harness called Meta-Harness.
Same model, same weights, same tasks: an 18-point gap.
[PAUSE] One beat.
On paper, the only thing that changed is the code around the model, meaning what it sees, what it can do, what it remembers, when it stops, and how its work is checked.
[POINT] The sentence under the cards.
That code is the harness.
[CLICK] Next slide.

## Slide 3
[ON SCREEN] Timeline of the four surveys.
Here are the four surveys.
[POINT] Blue PRIMARY card (first on the left).
The primary one, by Guo and colleagues from City University of Hong Kong, the University of Sydney and TokenRhythm, gives the vocabulary for the whole talk.
[POINT] Green card.
The second, from Schmidhuber's group, covers agents that improve their own harness.
[POINT] Orange card.
The third is a terminal-agents survey from Tongji that runs its own matched comparisons.
[POINT] Purple card.
The fourth, from Nanjing, NTU and Peking University, treats agents as software across their lifecycle, which is the AgentOps view.
All four were posted within the last six months.
[CLICK] Next slide.

## Slide 4
[ON SCREEN] Two bar charts of papers per year.
Why are these surveys appearing now?
Look at the corpora two of them reviewed.
[POINT] Hatched 112 bar, left chart.
In the terminal-agents survey, 112 of 186 works are from 2026, through August.
[POINT] Hatched 199 bar, right chart.
In the software-engineering survey, 199 of the 355 papers are from 2026.
Most of what we know about engineering agents is less than a year old, which is exactly when a good survey is most useful, and also when you should be careful about how settled any claim is.
[CLICK] Next slide.

## Slide 5
[ON SCREEN] Four phases, left to right.
The harness survey describes four overlapping phases.
[POINT] Phase 1.
Prompt engineering optimizes the instruction: how to ask.
[POINT] Phase 2, then its BREAKS WHEN line.
Context engineering optimizes what the model sees and when, with retrieval and memory, but it is still feed-forward, so nothing notices when a run drifts.
[POINT] Phase 3.
Harness engineering makes the whole runtime the design object and closes the loop with sandboxes, verifiers and retries.
[POINT] Phase 4.
And the fourth phase trains some of that behaviour back into the model and updates model and harness together.
These phases coexist today; most production agents combine all four.
[CLICK] Next slide.

## Slide 6
[ON SCREEN] Black model circle with six coloured boxes around it.
[POINT] Circle the black Foundation model in the centre.
This is the central formalism: an agent is a model coupled with a harness, and the harness has six jobs.
[POINT] Go clockwise from the top, one box per sentence.
Observation decides what the model sees.
Context decides what enters the window.
The control loop decides who acts next and when to stop.
Action decides what the agent may do.
State decides what persists.
Verification and governance check the work and enforce guard-rails.
In the survey's words, agent performance is a property of the model-harness pairing.
[CLICK] Next slide.

## Slide 7
[ON SCREEN] Six cards, each ending in a trade-off chip.
[POINT] As you name each trade-off, point at that card's chip at the bottom.
Each job has a trade-off.
Observation trades richness against tractability, and many failures are legibility failures, where the information was missing, buried or stale.
Context trades fidelity against manageability.
Control trades adaptability against stability, and action trades flexibility against controllability.
[POINT] Red Verification & governance card.
I like the last split: verification produces evidence, governance decides what to do with it.
And because the parts are coupled, fixing one can push risk into another.
[CLICK] Next slide.

## Slide 8
[ON SCREEN] Table: task property → how it fails → what the harness adds.
How do you choose a harness?
The survey maps task properties to failure modes and responses.
[POINT] Trace the Long horizon row left to right.
Long horizons cause state drift, so you add checkpoints and summaries.
[POINT] Strong oracle row, then Weak or delayed oracle row.
If tests exist, you build verify-and-repair loops; if success can only be judged later, you need provenance and review.
[POINT] Irreversible actions row.
Irreversible actions need sandboxes, gates and rollback.
The survey says the jump from multi-step to long-horizon tasks is where harness design starts to dominate.
Domains differ too: coding is verification-dominant, web agents are grounding-dominant, and research is synthesis-dominant.
[CLICK] Next slide.

## Slide 9
[ON SCREEN] Left: same model, different harnesses. Right: same harness, newer models.
Now the evidence.
[POINT] Left panel. For each model, trace from the leftmost dot to the rightmost dot.
On the left, the same model under different harnesses on Terminal-Bench 2.0.
GPT-5.3 Codex spans 13.7 points, Opus 4.6 spans 18.4, Gemini 3.1 Pro spans 20.8.
Across 20 models with at least three harnesses, the median spread is 13.6 points.
[POINT] Right panel. Trace the blue and grey lines upward.
But on the right, the survey is honest that it cuts both ways: inside a fixed harness, each newer model adds roughly 11 to 19 points, and two or three generations add about 30.
[POINT] Takeaway bar at the bottom.
The two levers are about the same size.
Fourteen of those twenty models vary by at least ten points depending on the harness.
[CLICK] Next slide.

## Slide 10
[ON SCREEN] Five technique cards.
[POINT] One card per sentence, left to right. Don't read the cards; just say the lines below.
What do the top entries do differently?
Five patterns.
Searched or generated harnesses, like Meta-Harness and SageAgent.
Verification before declaring done, which agents left to themselves often skip.
Minimal, legible tools: the 100-line mini-SWE-agent nearly matches the full OpenHands runtime.
Fixed pipelines like Agentless when tests exist.
And deliberately spending tokens on context, which is the next slide.
[CLICK] Next slide.

## Slide 11
[ON SCREEN] Scatter: input tokens vs accuracy. Bubble size = timeout rate.
This is the most under-discussed result in the harness survey.
[POINT] Orange Terminus 2 dot, bottom left. Then trace the orange line up to Meta-Harness, top right.
For Opus 4.6, Meta-Harness uses a median of 755 thousand input tokens per trial, against 79 thousand for Terminus 2, about nine and a half times as much.
[POINT] The timeout labels: 18.2% down to 7.9%.
In exchange, accuracy goes up 13.5 points and timeouts drop from 18 to 8 percent.
[POINT] The blue line.
The same pattern holds for GPT-5.3 Codex with Mux.
Better harnesses are not free.
They buy reliability with context, and a leaderboard that shows only accuracy hides that trade completely.
[CLICK] Next slide.

## Slide 12
[ON SCREEN] WebArena: grey dot = bare model, blue dot = best harness.
On the web the effect is even bigger, because a bare model is so weak at browsing.
[POINT] GPT-4o row (top): grey dot, then blue dot.
GPT-4o goes from 13 percent to almost 55 with WebOperator.
[POINT] Llama-3.1-8B row: grey dot, then blue dot.
An 8-billion-parameter Llama goes from under 6 percent to 48 with AgentSymbiotic.
[POINT] The grey source line under the chart.
One caveat I want to be clear about: these systems differ in more than the harness.
Some use tree search with many more environment interactions, some add training.
So these are upper bounds on what the harness alone contributes.
[CLICK] Next slide.

## Slide 13
[ON SCREEN] Left: four layers on a black Model bar. Right: seven competences.
Now the terminal-agents survey, which zooms into where most coding agents live.
Its definition is about substrate, not interface: if running commands and changing persistent state is what drives progress, it is a terminal agent.
[POINT] Black Model bar at the bottom, then move up through the four layers.
It describes four layers on top of the model,
[POINT] Sweep down the seven competences on the right.
and a seven-dimensional competence profile from command formulation to governance.
These are responsibilities of the whole system, not abilities of the model.
[CLICK] Next slide.

## Slide 14
[ON SCREEN] Two dot-plot panels. Blue = Flash, orange = Pro.
This is the cleanest comparison in the four papers; the authors call it a bounded diagnostic.
The authors ran DeepSeek-V4 Flash and the larger Pro under three harnesses on identical tasks, with paired statistical tests.
[POINT] SWE-agent row, left panel: the blue and orange dots almost on top of each other.
Changing the model tier moved results by at most 2.5 points, and nothing was significant.
[POINT] Move down from SWE-agent to mini-SWE-agent. Then the bold line under the left panel.
Changing the harness moved them by up to 21 points on Claw-SWE-Bench Lite.
[POINT] Right panel and its bold line.
But on SWE-bench Lite the biggest harness gap was only 7 points, and two harnesses swap places.
How much the harness matters depends on the benchmark.
[CHECK TIME] You should be at about 9:00 when you leave this slide.
[CLICK] Next slide.

## Slide 15
[ON SCREEN] Heatmap: four benchmarks × outcome and process signals.
The same survey ran one fixed agent across four benchmark families and logged process signals.
Each benchmark exposes a different weakness: SetupBench stresses environment setup,
[POINT] LongCLI-Bench outcome, 23.8%.
LongCLI-Bench has the lowest success at about 24 percent,
[POINT] BashArena's dark-orange 23.3% state-tracking error.
and BashArena shows the most state-tracking errors.
[POINT] The "Verifies near the end" column.
And on three of the four, the agent verified its work near the end in only 24 to 37 percent of tasks.
[CLICK] Next slide.

## Slide 16
[ON SCREEN] Grid: which benchmark can observe which competence.
This is the survey's coverage map: which of the seven competences each benchmark can even observe.
Command formulation and feedback interpretation are well covered.
[POINT] Run down the Governance column and stop on the single dark E.
Governance, meaning permissions, sandboxing and side effects, is explicitly scored only by the BashArena and ClawSafety family.
Most benchmarks reward getting the right answer and do not penalize doing something dangerous along the way.
The survey also cites an audit that found about 16 percent of tasks across five terminal benchmarks could be reward-hacked.
[CLICK] Next slide.

## Slide 17
[ON SCREEN] Five columns: what gets updated.
If the harness matters this much, the next step is letting the agent improve its own harness.
[POINT] Sweep the five coloured headers left to right.
The Schmidhuber-group survey models an agent as weights plus a scaffold of prompts, memory, tools and control logic, and organizes methods by what gets updated and which signal drives it.
Prompts can be optimized with scores, critiques, evolving populations or textual gradients, and whole scaffolds can be patched as code.
[POINT] The arrow along the bottom: slow on the left, fast on the right.
Their advice: keep noisy updates in the fast, reversible scaffold.
[CLICK] Next slide.

## Slide 18
[ON SCREEN] Darwin Gödel Machine: grey = before, green = after.
Here is the headline example, the Darwin Gödel Machine.
It keeps the foundation model frozen and lets coding agents rewrite their own source code, validating every variant on coding benchmarks and keeping an open-ended archive of diverse agents.
[POINT] SWE-bench: grey 20.0% bar, then green 50.0% bar. Then Polyglot.
Per the original paper, SWE-bench went from 20 to 50 percent, and Polyglot from 14 to about 31.
What it discovered were harness features: better code-editing tools, long-context window management, and peer-review steps.
In other words, it automated harness engineering.
[CLICK] Next slide.

## Slide 19
[ON SCREEN] Stacked bars: how 25 memory systems implement each operation.
The survey also tabulates 25 agent memory systems.
[POINT] Delete row, "16 of 25 lack it". Then the Maintain row.
Almost all of them write and read well, but 16 of the 25 have no clear delete step, and 10 lack ongoing maintenance, which is where forgetting lives.
Memory that never forgets eventually lies to you.
Their evaluation rules are worth adopting: report the whole improvement trajectory under a fixed budget, track regressions on solved tasks, and never use the same judge to drive updates and report results.
[CLICK] Next slide.

## Slide 20
[ON SCREEN] Five lifecycle stages with paper counts; red dashed arrow looping back.
The fourth survey asks what happens after the demo works.
It maps 355 papers with publication evidence onto five lifecycle stages.
[POINT] 215 (Testing), then 26 (Requirements).
Testing dominates with 215 papers, against 26 on requirements: we are much better at measuring agents than at specifying what they should and should not do.
[POINT] Trace the red dashed arrow from Maintenance back to Requirements.
And the loop is broken: zero implemented or evaluated links from operations back to requirements or design.
A few papers describe such a loop, but none builds and tests it.
[CLICK] Next slide.

## Slide 21
[ON SCREEN] Bars per lifecycle stage; thin orange slivers = real-world evidence.
Evidence quality is the other finding.
[POINT] The thin orange slivers at the left of each bar.
Only 37 of 570 contributions, about six and a half percent, come from real projects or production.
Their motivating example is Anthropic's research agent, where the team could not diagnose bad answers until they added production tracing.
The practices they collect are useful, like policy-aware success metrics and evaluation gates before a model migration.
One industrial pilot raised 23 regression alerts in four months, and only 8 were genuine.
[CLICK] Next slide.

## Slide 22
[ON SCREEN] Table of metrics.
[POINT] Run down the Metric column as you go.
Pulling the surveys together, this is the metric set I want on any agent result.
Success with a confidence interval.
[POINT] pass@k / pass^k row.
Pass at k next to pass hat k, because users care whether it succeeds every time.
[POINT] Cost per successful task row.
Cost per successful task, and where the budget goes.
Process signals: does it verify, does it recover, how often does it run risky commands.
Regressions on solved tasks.
And policy-compliant completion: success only counts if it also followed the rules.
The harness survey even proposes a value-aware objective that combines success with cost, latency, risk and reliability, though it never computes it for any system.
[CLICK] Next slide.

## Slide 23
[ON SCREEN] Left: Opus 4.6 under nine harnesses. Right: vendor harness (orange) vs Terminus 2 (grey).
Now my two cents.
I checked the live leaderboards on November 19.
[POINT] Left: orange Claude Code bar at the bottom, then the top bar.
On the left, Opus 4.6 under nine harnesses, from 58 to 76 percent.
[POINT] Right: go row by row; the orange and grey dots swap sides.
On the right, harness rankings flip.
On the 2.0 board, Claude Code trails Terminus 2; in the maintainers' re-run on corrected tasks, Claude Code wins.
[POINT] Bottom two rows.
GPT-5.5 does better in Codex than in Terminus 2 on tbench.ai, but much worse in Codex on Vals AI's independent run.
One ranking is one measurement, not a fact.
[CLICK] Next slide.

## Slide 24
[ON SCREEN] Four critique cards.
Four more critiques.
[POINT] Top-left card.
First, "harness, not model" is half true: one model-generation step adds 11 to 19 points, about the same as the median harness spread.
The model sets the ceiling; the harness decides how much you reach.
[POINT] Top-right card.
Second, vendor CLIs ranking low is not a scandal: they are built for humans in the loop, while leaderboard harnesses are tuned to the benchmark.
[POINT] Bottom-left card.
Third, cost is the missing axis: Codex spends about four times what Terminus 2 does for five more points.
[POINT] Bottom-right card.
Fourth, governance and memory deletion are blind spots.
[POINT] Italic line at the bottom.
And a fair warning: all four are first versions with rough edges, such as mixed model versions in one table and single-family diagnostics, so check the primary source behind any number you cite.
[CLICK] Next slide.

## Slide 25
[ON SCREEN] The harness report card: five columns.
If I could add one convention to the field, it would be this report card.
[POINT] One column per sentence, left to right.
Every agent result should say which model and harness, with versions and reasoning effort.
The budget: step limits, retries, tokens and dollars.
The outcome with a confidence interval, cost per success, and regressions.
A few process signals: verification, recovery, governance events.
And provenance: who ran it, which benchmark version, and whether the traces are published.
The identity, budget and provenance fields would explain many of the ranking flips I just showed you.
[CLICK] Next slide.

## Slide 26
[ON SCREEN] Eight-item checklist in two boxes.
[POINT] Left box, items 1 to 4.
If I were building an agent next week: start minimal and add pieces only when a trace shows you need them.
Match the harness to the oracle.
Manage context deliberately and gate irreversible actions.
[POINT] Right box, items 5 to 8.
Measure reliability, not just capability, and put cost per success next to accuracy.
Feed production traces back into your specs.
And if the agent improves itself, gate every change and never grade with the judge that guided it.
[CLICK] Next slide.

## Slide 27
[ON SCREEN] Dark closing slide.
To wrap up: all four surveys agree that an agent is a system, and its behaviour comes from the model, the harness, the runtime and the evaluation together.
My takeaway is that strong models are becoming a commodity, and the harness is where agents now differ.
It deserves the rigour we gave to models: controlled comparisons, honest cost accounting, and full configurations.
[POINT] The GitHub link on the right.
The data, code, article and slides are all on my GitHub.
Thank you.
[DO] Wait two seconds, then stop recording. If you're under 15:00, do the repo tour in video/RECORDING_GUIDE.md before "Thank you".
