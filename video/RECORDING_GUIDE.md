# Recording guide: The Harness Is Half the Agent

What to show, what to do and what to say for each of the 27 slides. The talk runs about **17:48** at 135 words per minute, plus an optional 0:39 repo tour. For a nicer view with a teleprompter mode, open [`recording_guide.html`](recording_guide.html) in a browser after cloning the repo.

## Before you hit record

1. Open `slides/harness_short_story.pptx` in PowerPoint or Keynote and start the slideshow in **Presenter View**, so your notes show on the laptop and the slides fill the other screen.
2. If you only have one screen, put this guide on a phone or tablet instead (copy the file over, or open the GitHub copy of `video/RECORDING_GUIDE.md`).
3. **Zoom:** start a meeting with only yourself and share the screen showing the slideshow. Under Settings → Recording, turn on *Record video during screen sharing* and turn off *Place video next to the shared screen*, so the slides stay full size. Then use Record → Record on this computer.
4. Turn on your camera if you want a small face bubble. The brief does not require it, but it makes the video feel like a presentation.
5. Do a 10-second mic test and play it back. Close notifications (Do Not Disturb) and quit apps that might pop up.
6. Pace: about 135 words a minute. If you are near **8:20 when slide 14 starts**, you are on track for roughly 17–18 minutes.
7. Must be at least 15:00 for YouTube. If you finish early, add the optional repo tour at the end (about 40 seconds).

## After recording

1. Shrink the file for GitHub: `bash tools/compress_video.sh ~/path/to/recording.mp4`. It writes `video/short_story_presentation.mp4` and warns you if the video is under 15 minutes or the file is over 95 MB.
2. Upload the full-quality recording to YouTube (Public or Unlisted), with the four arXiv links and the GitHub URL in the description.
3. Put the link into the repo: `python3 tools/update_links.py --youtube https://youtu.be/<id>`, then commit and push.

## At a glance

| Slide | Starts | Length | On screen |
|---|---|---|---|
| 1 | 0:00 | 0:37 | Title slide, full screen. Camera bubble on if you use one. |
| 2 | 0:37 | 0:37 | The two big numbers: 58.0% (orange) and 76.4% (blue). |
| 3 | 1:14 | 0:42 | Timeline of the four surveys (Jun, Jul, Aug, Oct). |
| 4 | 1:56 | 0:38 | Two bar charts: papers per year in two surveys' corpora. |
| 5 | 2:34 | 0:43 | Four phases, left to right, each with Optimises / Core question / Breaks when. |
| 6 | 3:17 | 0:38 | Agent = Model + Harness: black model circle with six coloured boxes around it. |
| 7 | 3:55 | 0:34 | Six coloured cards, each ending in a 'trade-off' chip. |
| 8 | 4:29 | 0:41 | Table: task property, how it fails, what the harness adds, which parts it stresses. |
| 9 | 5:10 | 0:48 | Left: same model under different harnesses. Right: same harness with newer models. |
| 10 | 5:59 | 0:30 | Five coloured technique cards. |
| 11 | 6:28 | 0:41 | Scatter: input tokens (x, log scale) vs accuracy (y); bubble size is the timeout rate. |
| 12 | 7:09 | 0:39 | WebArena: grey dot = bare model, blue dot = best harness, one row per model. |
| 13 | 7:48 | 0:33 | Left: four layers stacked on a black Model bar. Right: the seven competences. |
| 14 | 8:21 | 0:44 | Two panels of dot plots: blue = DeepSeek-V4-Flash, orange = Pro, three harnesses each. |
| 15 | 9:05 | 0:32 | Heatmap: four benchmarks (rows) by outcome and process signals (columns). |
| 16 | 9:37 | 0:39 | Grid: which benchmarks can observe which of the seven competences. |
| 17 | 10:16 | 0:38 | Five columns: what gets updated (weights, prompts, memory, tools, whole scaffold). |
| 18 | 10:54 | 0:39 | Bar chart: Darwin Gödel Machine before (grey) and after (green). |
| 19 | 11:32 | 0:38 | Stacked bars: how 25 memory systems implement each operation. |
| 20 | 12:10 | 0:38 | Five lifecycle stages with paper counts and a red dashed arrow looping back. |
| 21 | 12:48 | 0:37 | Horizontal bars: contributions per stage; orange slivers = real-world evidence. |
| 22 | 13:26 | 0:49 | Table: the metrics that matter, with the survey each one comes from. |
| 23 | 14:15 | 0:39 | Left: Opus 4.6 under nine harnesses. Right: vendor harness (orange) vs Terminus 2 (grey) in four settings. |
| 24 | 14:54 | 0:59 | Four critique cards in a 2 x 2 grid. |
| 25 | 15:52 | 0:43 | The harness report card: five columns of checkboxes. |
| 26 | 16:35 | 0:36 | Eight-item practitioner checklist in two boxes. |
| 27 | 17:11 | 0:37 | Dark closing slide with the main message, references and the GitHub link. |
| tour | 17:48 | 0:39 | Browser, full screen, at github.com/nitishsjsucs/agent-harness-engineering-survey |

---

## Slide 1 · 0:00–0:37 · Opening

<img src="thumbs/slide-01.jpg" alt="Slide 1" width="480">

**On screen:** Title slide, full screen. Camera bubble on if you use one.

**Do:**

- Wait one second after recording starts, then begin.
- When you say "the harness", point at the dark code box on the right (harness.1 to harness.6).

**Say:**

> Hi everyone. My short story is about one idea that took over agent engineering in 2026: the harness. I read four surveys posted to arXiv between June and October, and I will walk you through their taxonomies, the key techniques, the leaderboard and ablation evidence, and the metrics they recommend. Then I will give my own two cents. Every chart here is in my GitHub repository, with the data and code to regenerate it.

## Slide 2 · 0:37–1:14 · Opening

<img src="thumbs/slide-02.jpg" alt="Slide 2" width="480">

**On screen:** The two big numbers: 58.0% (orange) and 76.4% (blue).

**Do:**

- Point at the orange 58.0% card on "inside Claude Code".
- Point at the blue 76.4% card on "inside Meta-Harness".
- Pause one beat after "an 18-point gap".
- Point at the sentence under the cards on "That code is the harness".

**Say:**

> Let me start with one number. On Terminal-Bench 2.0, Claude Opus 4.6 solves 58 percent of tasks inside Claude Code, and 76.4 percent inside a harness called Meta-Harness. Same model, same weights, same tasks: an 18-point gap. On paper, the only thing that changed is the code around the model, meaning what it sees, what it can do, what it remembers, when it stops, and how its work is checked. That code is the harness.

## Slide 3 · 1:14–1:56 · Opening

<img src="thumbs/slide-03.jpg" alt="Slide 3" width="480">

**On screen:** Timeline of the four surveys (Jun, Jul, Aug, Oct).

**Do:**

- Start on the blue PRIMARY card.
- Move left to right, one card per survey, as you name it.

**Say:**

> Here are the four surveys. The primary one, by Guo and colleagues from City University of Hong Kong, the University of Sydney and TokenRhythm, gives the vocabulary for the whole talk. The second, from Schmidhuber's group, covers agents that improve their own harness. The third is a terminal-agents survey from Tongji that runs its own matched comparisons. The fourth, from Nanjing, NTU and Peking University, treats agents as software across their lifecycle, which is the AgentOps view. All four were posted within the last six months.

## Slide 4 · 1:56–2:34 · Opening

<img src="thumbs/slide-04.jpg" alt="Slide 4" width="480">

**On screen:** Two bar charts: papers per year in two surveys' corpora.

**Do:**

- Point at the hatched 112 bar (left chart), then the hatched 199 bar (right chart).
- Mention that hatched means a partial year.

**Say:**

> Why are these surveys appearing now? Look at the corpora two of them reviewed. In the terminal-agents survey, 112 of 186 works are from 2026, through August. In the software-engineering survey, 199 of the 355 papers are from 2026. Most of what we know about engineering agents is less than a year old, which is exactly when a good survey is most useful, and also when you should be careful about how settled any claim is.

## Slide 5 · 2:34–3:17 · Taxonomy

<img src="thumbs/slide-05.jpg" alt="Slide 5" width="480">

**On screen:** Four phases, left to right, each with Optimises / Core question / Breaks when.

**Do:**

- Walk phases 1 to 4 left to right.
- For each phase, point at its BREAKS WHEN line, because that is why the next phase exists.

**Say:**

> The harness survey describes four overlapping phases. Prompt engineering optimizes the instruction: how to ask. Context engineering optimizes what the model sees and when, with retrieval and memory, but it is still feed-forward, so nothing notices when a run drifts. Harness engineering makes the whole runtime the design object and closes the loop with sandboxes, verifiers and retries. And the fourth phase trains some of that behaviour back into the model and updates model and harness together. These phases coexist today; most production agents combine all four.

## Slide 6 · 3:17–3:55 · Taxonomy

<img src="thumbs/slide-06.jpg" alt="Slide 6" width="480">

**On screen:** Agent = Model + Harness: black model circle with six coloured boxes around it.

**Do:**

- Circle the black Foundation model in the centre.
- Go clockwise from the top: Observation, Context, Control loop, Action, State, Verification & governance, one box per sentence.

**Say:**

> This is the central formalism: an agent is a model coupled with a harness, and the harness has six jobs. Observation decides what the model sees. Context decides what enters the window. The control loop decides who acts next and when to stop. Action decides what the agent may do. State decides what persists. Verification and governance check the work and enforce guard-rails. In the survey's words, agent performance is a property of the model-harness pairing.

## Slide 7 · 3:55–4:29 · Taxonomy

<img src="thumbs/slide-07.jpg" alt="Slide 7" width="480">

**On screen:** Six coloured cards, each ending in a 'trade-off' chip.

**Do:**

- For each card, point at the trade-off chip at the bottom as you say it.
- End on the red Verification & governance card for "evidence vs. what to do with it".

**Say:**

> Each job has a trade-off. Observation trades richness against tractability, and many failures are legibility failures, where the information was missing, buried or stale. Context trades fidelity against manageability. Control trades adaptability against stability, and action trades flexibility against controllability. I like the last split: verification produces evidence, governance decides what to do with it. And because the parts are coupled, fixing one can push risk into another.

## Slide 8 · 4:29–5:10 · Taxonomy

<img src="thumbs/slide-08.jpg" alt="Slide 8" width="480">

**On screen:** Table: task property, how it fails, what the harness adds, which parts it stresses.

**Do:**

- Trace the Long horizon row left to right.
- Then the Strong oracle row and the Weak or delayed oracle row.
- Finish on Irreversible actions.

**Say:**

> How do you choose a harness? The survey maps task properties to failure modes and responses. Long horizons cause state drift, so you add checkpoints and summaries. If tests exist, you build verify-and-repair loops; if success can only be judged later, you need provenance and review. Irreversible actions need sandboxes, gates and rollback. The survey says the jump from multi-step to long-horizon tasks is where harness design starts to dominate. Domains differ too: coding is verification-dominant, web agents are grounding-dominant, and research is synthesis-dominant.

## Slide 9 · 5:10–5:59 · Evidence

<img src="thumbs/slide-09.jpg" alt="Slide 9" width="480">

**On screen:** Left: same model under different harnesses. Right: same harness with newer models.

**Do:**

- Left panel: for each model, trace from the leftmost dot to the rightmost dot, then point at its +pts label.
- Right panel: trace the blue Codex CLI line and the grey Terminus 2 line upward.
- Point at the takeaway bar on "comparable levers".

**Say:**

> Now the evidence. On the left, the same model under different harnesses on Terminal-Bench 2.0. GPT-5.3 Codex spans 13.7 points, Opus 4.6 spans 18.4, Gemini 3.1 Pro spans 20.8. Across 20 models with at least three harnesses, the median spread is 13.6 points. But on the right, the survey is honest that it cuts both ways: inside a fixed harness, each newer model adds roughly 11 to 19 points, and two or three generations add about 30. The two levers are about the same size. Fourteen of those twenty models vary by at least ten points depending on the harness.

## Slide 10 · 5:59–6:28 · Evidence

<img src="thumbs/slide-10.jpg" alt="Slide 10" width="480">

**On screen:** Five coloured technique cards.

**Do:**

- Point at each card left to right as you name it.
- Do not read the cards aloud; the narration summarises them.

**Say:**

> What do the top entries do differently? Five patterns. Searched or generated harnesses, like Meta-Harness and SageAgent. Verification before declaring done, which agents left to themselves often skip. Minimal, legible tools: the 100-line mini-SWE-agent nearly matches the full OpenHands runtime. Fixed pipelines like Agentless when tests exist. And deliberately spending tokens on context, which is the next slide.

## Slide 11 · 6:28–7:09 · Evidence

<img src="thumbs/slide-11.jpg" alt="Slide 11" width="480">

**On screen:** Scatter: input tokens (x, log scale) vs accuracy (y); bubble size is the timeout rate.

**Do:**

- Point at the orange Terminus 2 dot at bottom left.
- Trace the orange line up to Meta-Harness at top right.
- Point at the timeout labels: 18.2% falling to 7.9%.

**Say:**

> This is the most under-discussed result in the harness survey. For Opus 4.6, Meta-Harness uses a median of 755 thousand input tokens per trial, against 79 thousand for Terminus 2, about nine and a half times as much. In exchange, accuracy goes up 13.5 points and timeouts drop from 18 to 8 percent. The same pattern holds for GPT-5.3 Codex with Mux. Better harnesses are not free. They buy reliability with context, and a leaderboard that shows only accuracy hides that trade completely.

## Slide 12 · 7:09–7:48 · Evidence

<img src="thumbs/slide-12.jpg" alt="Slide 12" width="480">

**On screen:** WebArena: grey dot = bare model, blue dot = best harness, one row per model.

**Do:**

- Top row (GPT-4o): grey dot, then blue dot.
- Llama-3.1-8B row: grey dot, then blue dot.
- Point at the grey source line under the chart when you give the caveat.

**Say:**

> On the web the effect is even bigger, because a bare model is so weak at browsing. GPT-4o goes from 13 percent to almost 55 with WebOperator. An 8-billion-parameter Llama goes from under 6 percent to 48 with AgentSymbiotic. One caveat I want to be clear about: these systems differ in more than the harness. Some use tree search with many more environment interactions, some add training. So these are upper bounds on what the harness alone contributes.

## Slide 13 · 7:48–8:21 · Terminal agents

<img src="thumbs/slide-13.jpg" alt="Slide 13" width="480">

**On screen:** Left: four layers stacked on a black Model bar. Right: the seven competences.

**Do:**

- Start at the black Model bar at the bottom.
- Move up through the four layers.
- Sweep down the seven competences on the right.

**Say:**

> Now the terminal-agents survey, which zooms into where most coding agents live. Its definition is about substrate, not interface: if running commands and changing persistent state is what drives progress, it is a terminal agent. It describes four layers on top of the model, and a seven-dimensional competence profile from command formulation to governance. These are responsibilities of the whole system, not abilities of the model.

## Slide 14 · 8:21–9:05 · Terminal agents

<img src="thumbs/slide-14.jpg" alt="Slide 14" width="480">

**On screen:** Two panels of dot plots: blue = DeepSeek-V4-Flash, orange = Pro, three harnesses each.

**Do:**

- In the SWE-agent row, point at the blue and orange dots sitting almost on top of each other: the model tier barely matters.
- Then point down from SWE-agent to mini-SWE-agent: the harness matters.
- Point at the bold line under the left panel (21.25 vs 2.50), then the right panel's smaller gap.

**Say:**

> This is the cleanest comparison in the four papers; the authors call it a bounded diagnostic. The authors ran DeepSeek-V4 Flash and the larger Pro under three harnesses on identical tasks, with paired statistical tests. Changing the model tier moved results by at most 2.5 points, and nothing was significant. Changing the harness moved them by up to 21 points on Claw-SWE-Bench Lite. But on SWE-bench Lite the biggest harness gap was only 7 points, and two harnesses swap places. How much the harness matters depends on the benchmark.

## Slide 15 · 9:05–9:37 · Terminal agents

<img src="thumbs/slide-15.jpg" alt="Slide 15" width="480">

**On screen:** Heatmap: four benchmarks (rows) by outcome and process signals (columns).

**Do:**

- Point at the Verifies near the end column.
- Point at LongCLI-Bench's 23.8% outcome.
- Point at BashArena's dark-orange 23.3% state-tracking error.

**Say:**

> The same survey ran one fixed agent across four benchmark families and logged process signals. Each benchmark exposes a different weakness: SetupBench stresses environment setup, LongCLI-Bench has the lowest success at about 24 percent, and BashArena shows the most state-tracking errors. And on three of the four, the agent verified its work near the end in only 24 to 37 percent of tasks.

## Slide 16 · 9:37–10:16 · Terminal agents

<img src="thumbs/slide-16.jpg" alt="Slide 16" width="480">

**On screen:** Grid: which benchmarks can observe which of the seven competences.

**Do:**

- Run the pointer down the Governance column.
- Stop on the single dark E (BashArena / ClawSafety).

**Say:**

> This is the survey's coverage map: which of the seven competences each benchmark can even observe. Command formulation and feedback interpretation are well covered. Governance, meaning permissions, sandboxing and side effects, is explicitly scored only by the BashArena and ClawSafety family. Most benchmarks reward getting the right answer and do not penalize doing something dangerous along the way. The survey also cites an audit that found about 16 percent of tasks across five terminal benchmarks could be reward-hacked.

## Slide 17 · 10:16–10:54 · Self-improvement

<img src="thumbs/slide-17.jpg" alt="Slide 17" width="480">

**On screen:** Five columns: what gets updated (weights, prompts, memory, tools, whole scaffold).

**Do:**

- Sweep the five coloured headers left to right.
- Point at the arrow along the bottom: slow and hard to undo on the left, fast and easy to roll back on the right.

**Say:**

> If the harness matters this much, the next step is letting the agent improve its own harness. The Schmidhuber-group survey models an agent as weights plus a scaffold of prompts, memory, tools and control logic, and organizes methods by what gets updated and which signal drives it. Prompts can be optimized with scores, critiques, evolving populations or textual gradients, and whole scaffolds can be patched as code. Their advice: keep noisy updates in the fast, reversible scaffold.

## Slide 18 · 10:54–11:32 · Self-improvement

<img src="thumbs/slide-18.jpg" alt="Slide 18" width="480">

**On screen:** Bar chart: Darwin Gödel Machine before (grey) and after (green).

**Do:**

- SWE-bench: point at the grey 20.0% bar, then the green 50.0% bar.
- Then Polyglot: 14.2% to 30.7%.

**Say:**

> Here is the headline example, the Darwin Gödel Machine. It keeps the foundation model frozen and lets coding agents rewrite their own source code, validating every variant on coding benchmarks and keeping an open-ended archive of diverse agents. Per the original paper, SWE-bench went from 20 to 50 percent, and Polyglot from 14 to about 31. What it discovered were harness features: better code-editing tools, long-context window management, and peer-review steps. In other words, it automated harness engineering.

## Slide 19 · 11:32–12:10 · Self-improvement

<img src="thumbs/slide-19.jpg" alt="Slide 19" width="480">

**On screen:** Stacked bars: how 25 memory systems implement each operation.

**Do:**

- Point at the Delete row and its bold "16 of 25 lack it".
- Then the Maintain row: "10 of 25 lack it".

**Say:**

> The survey also tabulates 25 agent memory systems. Almost all of them write and read well, but 16 of the 25 have no clear delete step, and 10 lack ongoing maintenance, which is where forgetting lives. Memory that never forgets eventually lies to you. Their evaluation rules are worth adopting: report the whole improvement trajectory under a fixed budget, track regressions on solved tasks, and never use the same judge to drive updates and report results.

## Slide 20 · 12:10–12:48 · AgentOps

<img src="thumbs/slide-20.jpg" alt="Slide 20" width="480">

**On screen:** Five lifecycle stages with paper counts and a red dashed arrow looping back.

**Do:**

- Point at 215 (Testing), then 26 (Requirements).
- Trace the red dashed arrow from Maintenance back to Requirements on "the loop is broken".

**Say:**

> The fourth survey asks what happens after the demo works. It maps 355 papers with publication evidence onto five lifecycle stages. Testing dominates with 215 papers, against 26 on requirements: we are much better at measuring agents than at specifying what they should and should not do. And the loop is broken: zero implemented or evaluated links from operations back to requirements or design. A few papers describe such a loop, but none builds and tests it.

## Slide 21 · 12:48–13:26 · AgentOps

<img src="thumbs/slide-21.jpg" alt="Slide 21" width="480">

**On screen:** Horizontal bars: contributions per stage; orange slivers = real-world evidence.

**Do:**

- Point at the thin orange slivers on the left of each bar.
- Stop on the Testing row label: 264 contributions, 10 real-world.

**Say:**

> Evidence quality is the other finding. Only 37 of 570 contributions, about six and a half percent, come from real projects or production. Their motivating example is Anthropic's research agent, where the team could not diagnose bad answers until they added production tracing. The practices they collect are useful, like policy-aware success metrics and evaluation gates before a model migration. One industrial pilot raised 23 regression alerts in four months, and only 8 were genuine.

## Slide 22 · 13:26–14:15 · AgentOps

<img src="thumbs/slide-22.jpg" alt="Slide 22" width="480">

**On screen:** Table: the metrics that matter, with the survey each one comes from.

**Do:**

- Run down the Metric column as you speak.
- Pause on pass@k / pass^k and on Cost per successful task.

**Say:**

> Pulling the surveys together, this is the metric set I want on any agent result. Success with a confidence interval. Pass at k next to pass hat k, because users care whether it succeeds every time. Cost per successful task, and where the budget goes. Process signals: does it verify, does it recover, how often does it run risky commands. Regressions on solved tasks. And policy-compliant completion: success only counts if it also followed the rules. The harness survey even proposes a value-aware objective that combines success with cost, latency, risk and reliability, though it never computes it for any system.

## Slide 23 · 14:15–14:54 · My two cents

<img src="thumbs/slide-23.jpg" alt="Slide 23" width="480">

**On screen:** Left: Opus 4.6 under nine harnesses. Right: vendor harness (orange) vs Terminus 2 (grey) in four settings.

**Do:**

- Left: point at the orange Claude Code bar at the bottom, then the top bar (Meta-Harness).
- Right: go row by row and show the orange and grey dots swapping sides.
- End on the bottom Vals AI row.

**Say:**

> Now my two cents. I checked the live leaderboards on November 19. On the left, Opus 4.6 under nine harnesses, from 58 to 76 percent. On the right, harness rankings flip. On the 2.0 board, Claude Code trails Terminus 2; in the maintainers' re-run on corrected tasks, Claude Code wins. GPT-5.5 does better in Codex than in Terminus 2 on tbench.ai, but much worse in Codex on Vals AI's independent run. One ranking is one measurement, not a fact.

## Slide 24 · 14:54–15:52 · My two cents

<img src="thumbs/slide-24.jpg" alt="Slide 24" width="480">

**On screen:** Four critique cards in a 2 x 2 grid.

**Do:**

- Point at the cards in reading order: top-left, top-right, bottom-left, bottom-right.
- Point at the italic line at the bottom for the "check the source" warning.

**Say:**

> Four more critiques. First, "harness, not model" is half true: one model-generation step adds 11 to 19 points, about the same as the median harness spread. The model sets the ceiling; the harness decides how much you reach. Second, vendor CLIs ranking low is not a scandal: they are built for humans in the loop, while leaderboard harnesses are tuned to the benchmark. Third, cost is the missing axis: Codex spends about four times what Terminus 2 does for five more points. Fourth, governance and memory deletion are blind spots. And a fair warning: all four are first versions with rough edges, such as mixed model versions in one table and single-family diagnostics, so check the primary source behind any number you cite.

## Slide 25 · 15:52–16:35 · My two cents

<img src="thumbs/slide-25.jpg" alt="Slide 25" width="480">

**On screen:** The harness report card: five columns of checkboxes.

**Do:**

- Sweep the five column headers left to right: Identity, Budget, Outcome, Process, Provenance.

**Say:**

> If I could add one convention to the field, it would be this report card. Every agent result should say which model and harness, with versions and reasoning effort. The budget: step limits, retries, tokens and dollars. The outcome with a confidence interval, cost per success, and regressions. A few process signals: verification, recovery, governance events. And provenance: who ran it, which benchmark version, and whether the traces are published. The identity, budget and provenance fields would explain many of the ranking flips I just showed you.

## Slide 26 · 16:35–17:11 · My two cents

<img src="thumbs/slide-26.jpg" alt="Slide 26" width="480">

**On screen:** Eight-item practitioner checklist in two boxes.

**Do:**

- Point at items 1 to 4 in the left box, then 5 to 8 in the right box.

**Say:**

> If I were building an agent next week: start minimal and add pieces only when a trace shows you need them. Match the harness to the oracle. Manage context deliberately and gate irreversible actions. Measure reliability, not just capability, and put cost per success next to accuracy. Feed production traces back into your specs. And if the agent improves itself, gate every change and never grade with the judge that guided it.

## Slide 27 · 17:11–17:48 · Close

<img src="thumbs/slide-27.jpg" alt="Slide 27" width="480">

**On screen:** Dark closing slide with the main message, references and the GitHub link.

**Do:**

- Point at the GitHub link on "all on my GitHub".
- If you are doing the optional repo tour, leave out "Thank you" here and switch to the browser. Otherwise say "Thank you" and stop recording after two seconds.

**Say:**

> To wrap up: all four surveys agree that an agent is a system, and its behaviour comes from the model, the harness, the runtime and the evaluation together. My takeaway is that strong models are becoming a commodity, and the harness is where agents now differ. It deserves the rigour we gave to models: controlled comparisons, honest cost accounting, and full configurations. The data, code, article and slides are all on my GitHub. Thank you.

## Optional repo tour · 17:48–18:27

**On screen:** Browser, full screen, at github.com/nitishsjsucs/agent-harness-engineering-survey

**Do:**

- Start at the top of the README with its badges.
- Scroll to the Deliverables table.
- Scroll through the Key findings figures.
- Click into the data/ folder and open data/README.md.
- Return to the README and stop on Rubric checklist.

**Say:**

> Before I finish, here is the GitHub repository. The README links the Medium article, the slide deck and this video. Every chart in the talk is generated from the data files in this folder by the scripts here, so any number can be checked against its source table. And the rubric checklist maps each requirement of the assignment to a file. Thank you for watching.
