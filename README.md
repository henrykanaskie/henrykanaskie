<!--
  ╔══════════════════════════════════════════════════════════════════════════╗
  ║  GENERATED FILE. DO NOT EDIT.                                            ║
  ║                                                                          ║
  ║  Every word below comes from data/profile.toml, laid into                ║
  ║  templates/README.md.tmpl by scripts/build.py. Edits made here are       ║
  ║  overwritten by the next daily build.                                    ║
  ║                                                                          ║
  ║      change the words   ->  data/profile.toml                            ║
  ║      change the layout  ->  templates/README.md.tmpl                     ║
  ║      change the cards   ->  scripts/cards.py                             ║
  ╚══════════════════════════════════════════════════════════════════════════╝

  LAYOUT NOTE

  Drawn: the title block, one card per project, and the language composition
  bar. The about text and the toolbox are plain markdown, and the projects are
  also written out as a text table inside a <details>, so the words on the
  cards are indexed even though the cards themselves are images.

  It used to be six drawn sheets, and that had three costs. An image is opaque
  to search engines and to GitHub search, so almost every word on the profile
  was invisible except as alt text. Nothing inside a drawing can be clicked, so
  the project being read about and the link to it were in different places.
  And six sheets of monospace paragraphs is a lot to read to find one project.

  The fix kept both. Each project card is its own <a> around a <picture>, so
  the card is the link, and it has a 300px phone layout instead of being
  scaled down. The text table carries the same content for search.

  The link chips under the title block are emitted with no whitespace between
  them, because a newline between two inline images renders as a gap.
-->

<div align="center">

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-narrow-dark.svg?v=3f773f7a13">
  <source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-narrow-light.svg?v=6e94352b64">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-dark.svg?v=4ea421641f">
  <img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-light.svg?v=231dd114b3" alt="Title block. Henry Kanaskie. MACHINE LEARNING · SIGNAL PROCESSING · TOOLS I USE MYSELF. What I have built, what each one does, and why I built it. MS STUDENT, OREGON STATE, CORVALLIS, OREGON. Recent commits: aggregateAnalytics, Lines snapshot 2026-12-14 18:21 UTC; Ground-Control, Spread matchAll before map when counting diagram arrows; animAgent, feat(scene): compact rooms, and a room that says whose it is.">
</picture>

<picture><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/rail-blank.svg?v=9059e608fe"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/rail-links-dark.svg?v=97d92cb020"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/rail-links-light.svg?v=6a349416aa" alt=""></picture><a href="https://henrykanaskie.com"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-narrow-dark.svg?v=20c4c5c1c8"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-narrow-light.svg?v=b2cea950d1"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-dark.svg?v=5956186fbb"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-light.svg?v=2f0fec82c8" alt="henrykanaskie.com"></picture></a><a href="https://github.com/henrykanaskie?tab=repositories"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-narrow-dark.svg?v=97c99b5425"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-narrow-light.svg?v=937b74f8ca"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-dark.svg?v=13d5c8f635"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-light.svg?v=98b2e93e34" alt="repositories"></picture></a><a href="SETUP.md"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-narrow-dark.svg?v=459a84d22c"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-narrow-light.svg?v=b716ad92ac"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-dark.svg?v=e823c0f080"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-light.svg?v=78b2aece65" alt="how this is built"></picture></a><a href="data/profile.toml"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-narrow-dark.svg?v=26f5efe254"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-narrow-light.svg?v=410f0eba46"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-dark.svg?v=4ddaae53c8"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-light.svg?v=bb53ba5025" alt="the source of truth"></picture></a>

</div>

I'm a computer science student at Oregon State, working on a master's after finishing my undergrad there. Two of the projects below came out of research in the plasma lab: a solver that picks capacitor values for RF matching networks, and signal processing for thruster data. The rest I wrote for myself, because I wanted to use them. The table below says what each one does and why I wrote it.

- Master's in CS at **Oregon State**. Two years of undergrad research in the plasma lab before that
- Six months at **DZYNE Technologies**, writing embedded C and C++ and the Python test framework around it
- Outside of school: photography, skiing, lifting

**Focus:** machine learning · signal processing · embedded C · optimization · time series · FPGA / VHDL · SwiftUI · agents · data pipelines

<sub>Field note: Ground Control started as a shell script that listed which repositories had uncommitted changes.</sub>

### What I've built

<div align="center">

<a href="https://github.com/henrykanaskie/Cap_Match_Net"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-narrow-dark.svg?v=eb793acb82"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-narrow-light.svg?v=8cb9c4a8e1"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-dark.svg?v=c326214de4"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-light.svg?v=e703280d87" alt="Cap_Match_Net, qualified at 100%. Picks the capacitor values for an RF impedance matching network, searching only over parts the lab stocks, so the network it hands back can be built as-is instead of rounded to the nearest real value and checked again."></picture></a><a href="https://github.com/henrykanaskie/small-shell"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-narrow-dark.svg?v=ca3d0ee84f"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-narrow-light.svg?v=5ef02cf2a8"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-dark.svg?v=20f9f491f3"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-light.svg?v=ba0ae9d7f8" alt="small-shell, qualified at 100%. A Unix shell in C with job control, I/O redirection and signal handling. It is the smallest complete example I have of how a shell hands the terminal to a process group and takes it back, which is the part most write-ups skip."></picture></a>

<a href="https://github.com/Kellen-Sullivan/bee-plant-data-exploration"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-narrow-dark.svg?v=e3385340cb"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-narrow-light.svg?v=8637a77f0c"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-dark.svg?v=782e3ec89e"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-light.svg?v=c9e634ba53" alt="floralytics, qualified at 100%. Ranks the plants worth planting in a given county from the visits recorded in the Oregon Bee Atlas, turning a statewide dataset into an answer for one place. A restoration planner gets a list for where they are planting, not a general guide."></picture></a><a href="https://github.com/henrykanaskie/accliMate"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-narrow-dark.svg?v=3efd5ca208"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-narrow-light.svg?v=1dbb631b41"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-dark.svg?v=75c91d4d1e"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-light.svg?v=672b546f9a" alt="accliMate, qualified at 100%. Answers questions about a codebase you have never seen, linking the lines each answer came from so you can check it rather than trust it. A dependency view covers the other day-one question: what else uses the file you are changing."></picture></a>

<a href="https://github.com/henrykanaskie/animAgent"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-narrow-dark.svg?v=95dbb2698a"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-narrow-light.svg?v=e622321df8"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-dark.svg?v=3d29bcfd07"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-light.svg?v=7dd7b2ff52" alt="animAgent, qualified at 100%. Shows the Claude Code agents you have running as characters in a pixel-art room, so one glance says whether they are working or waiting on you. It reads hook metadata only and cannot touch an agent, so it is safe to leave open beside them."></picture></a><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-narrow-dark.svg?v=b77ba78d38"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-narrow-light.svg?v=6dfc47307c"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-dark.svg?v=62e9664786"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-light.svg?v=038fda04fd" alt="groupStat, qualified at 100%. Counts the tapbacks in a macOS Messages database and ranks a group chat eight ways, settling the argument with what people reacted to rather than what anyone remembers. It works on a copy and makes no outbound requests of any kind."></picture>

<a href="https://github.com/henrykanaskie/Ground-Control"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-narrow-dark.svg?v=c62a6cd80d"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-narrow-light.svg?v=fa554327a2"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-dark.svg?v=c18f0a6bc0"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-light.svg?v=6f587e3749" alt="Ground-Control, flight at 90%. Lists every repository on my disk with its git state, whether an agent is running in it, and its onboarding document. It replaces cd-ing through twenty folders running git status, and says what a project was when I come back to it cold."></picture></a><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-narrow-dark.svg?v=03ec965c21"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-narrow-light.svg?v=c1d80eef4f"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-dark.svg?v=ec457e8dc5"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-light.svg?v=26ecd6577c" alt="orchestrate, flight at 90%. Runs a team of Claude Code agents at a project as a dependency graph, starting each one when its upstream reports land. What it saves is the scheduling: the whole pass runs in the right order without me holding the pipeline in my head."></picture>

<picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-narrow-dark.svg?v=5bfa638fbc"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-narrow-light.svg?v=418c27efdb"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-dark.svg?v=1a1d10ecf0"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-light.svg?v=cd13131b52" alt="GrowthApp, flight at 62%. A habit tracker that draws each streak as a filament of one graph, so a month of history is visible at once in a way a row of checkmarks is not. A WidgetKit suite puts the same view on the home screen."></picture><a href="https://github.com/henrykanaskie/aggregateAnalytics"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-narrow-dark.svg?v=ef759da063"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-narrow-light.svg?v=ff59e7f537"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-dark.svg?v=0ae56806e5"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-light.svg?v=845214c3f4" alt="aggregateAnalytics, flight at 60%. A margin-aware Elo model that gives a predicted margin for each NFL game, in the form you can hold against a posted line. Every week's predictions are logged before kickoff, though the log is not committed to the repository yet."></picture></a>

<sub>✓ built, working, done &nbsp;·&nbsp; ▲ in active development</sub>

</div>

<details>
<summary>The same projects as a table</summary>

| Project | What it does | Built with |
|:--|:--|:--|
| **[Cap_Match_Net](https://github.com/henrykanaskie/Cap_Match_Net)**<br><sub>✓ done</sub> | Picks the capacitor values for an RF impedance matching network, searching only over parts the lab stocks, so the network it hands back can be built as-is instead of rounded to the nearest real value and checked again.<br><sub>OR-Tools CP-SAT · E12 series parts only</sub> | Python<br>OR-Tools |
| **[small-shell](https://github.com/henrykanaskie/small-shell)**<br><sub>✓ done</sub> | A Unix shell in C with job control, I/O redirection and signal handling. It is the smallest complete example I have of how a shell hands the terminal to a process group and takes it back, which is the part most write-ups skip.<br><sub>POSIX job control · SIGTSTP and SIGINT handled · operating systems course</sub> | C<br>POSIX / libc |
| **[floralytics](https://github.com/Kellen-Sullivan/bee-plant-data-exploration)**<br><sub>✓ done</sub> | Ranks the plants worth planting in a given county from the visits recorded in the Oregon Bee Atlas, turning a statewide dataset into an answer for one place. A restoration planner gets a list for where they are planting, not a general guide.<br><sub>truncated SVD over the Bee Atlas · React + FastAPI · six authors</sub> | Python<br>FastAPI<br>NumPy<br>React<br>MapLibre GL |
| **[accliMate](https://github.com/henrykanaskie/accliMate)**<br><sub>✓ done</sub> | Answers questions about a codebase you have never seen, linking the lines each answer came from so you can check it rather than trust it. A dependency view covers the other day-one question: what else uses the file you are changing.<br><sub>AST-aware chunking · every answer cites its lines · BeaverHacks 2026</sub> | Python<br>FastAPI<br>tree-sitter<br>ChromaDB<br>PyTorch |
| **[animAgent](https://github.com/henrykanaskie/animAgent)**<br><sub>✓ done</sub> | Shows the Claude Code agents you have running as characters in a pixel-art room, so one glance says whether they are working or waiting on you. It reads hook metadata only and cannot touch an agent, so it is safe to leave open beside them.<br><sub>reads hook metadata only · 871 tests / 87 suites green</sub> | Swift<br>AppKit<br>SpriteKit |
| **groupStat**<br><sub>✓ done · private</sub> | Counts the tapbacks in a macOS Messages database and ranks a group chat eight ways, settling the argument with what people reacted to rather than what anyone remembers. It works on a copy and makes no outbound requests of any kind.<br><sub>reads a copy, not the live one · bodies off by default · standard library only</sub> | Python<br>WKWebView<br>Python standard library |
| **[Ground-Control](https://github.com/henrykanaskie/Ground-Control)**<br><sub>▲ 90%</sub> | Lists every repository on my disk with its git state, whether an agent is running in it, and its onboarding document. It replaces cd-ing through twenty folders running git status, and says what a project was when I come back to it cold.<br><sub>Node standard library, no install step · Swift app shell</sub> | JavaScript<br>WKWebView<br>Node standard library |
| **orchestrate**<br><sub>▲ 90% · private</sub> | Runs a team of Claude Code agents at a project as a dependency graph, starting each one when its upstream reports land. What it saves is the scheduling: the whole pass runs in the right order without me holding the pipeline in my head.<br><sub>35 agents across 8 teams · calls the local claude CLI</sub> | JavaScript<br>WKWebView<br>Node standard library |
| **GrowthApp**<br><sub>▲ 62% · private</sub> | A habit tracker that draws each streak as a filament of one graph, so a month of history is visible at once in a way a row of checkmarks is not. A WidgetKit suite puts the same view on the home screen.<br><sub>full WidgetKit suite · shared App Group store · no sync yet</sub> | Swift<br>SwiftUI<br>SwiftData<br>WidgetKit |
| **[aggregateAnalytics](https://github.com/henrykanaskie/aggregateAnalytics)**<br><sub>▲ 60%</sub> | A margin-aware Elo model that gives a predicted margin for each NFL game, in the form you can hold against a posted line. Every week's predictions are logged before kickoff, though the log is not committed to the repository yet.<br><sub>log not committed yet · 111 tests · walk-forward, not backfit</sub> | Python<br>FastAPI<br>NumPy<br>polars<br>scikit-learn |

</details>

### Toolbox

- **Python** for models, data pipelines, and most of the analysis work
- **C / C++** for embedded work and the operating-systems projects
- **Swift** for native macOS and iOS apps, and the app shells around local servers
- **Node, no deps** for local dashboards, on the standard library so there is no install step
- **MATLAB** for signal processing for plasma thruster data, in the lab
- **VHDL** for FPGA modules for reading micro-sensor signals

<div align="center">

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-narrow-dark.svg?v=63fd650924">
  <source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-narrow-light.svg?v=66d3be21b1">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-dark.svg?v=66e7a18f6a">
  <img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-light.svg?v=82449a1efc" alt="Language composition: Python 68%, JavaScript 10%, TypeScript 9%, C 7%, Swift 6%, Shell 0%.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/output/github-snake-dark.svg">
  <img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/output/github-snake.svg" alt="A snake eating the contribution graph">
</picture>

<sub>
Built 2026-12-14 18:30 UTC from <code>data/profile.toml</code> by <code>scripts/build.py</code>, rebuilt every morning.
</sub>

<br><br>

<img src="https://komarev.com/ghpvc/?username=henrykanaskie&style=flat-square&color=1f6feb&labelColor=16202b&label=profile+views" alt="Profile views">

</div>
