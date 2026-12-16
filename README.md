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
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-narrow-dark.svg?v=b3daad4790">
  <source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-narrow-light.svg?v=4e8fc3ddb4">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-dark.svg?v=5930562003">
  <img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/titleblock-light.svg?v=39ecb1704e" alt="Title block. Henry Kanaskie. ML FOR AEROSPACE & MEDICINE. Stuff I've built, what it does, and why I made it. MS STUDENT, OREGON STATE, CORVALLIS, OREGON. Recent commits: research-brain, The table figure tests open the chat before drawing: a chart drawn in a closed chat is drawn again when it opens, which could land while the test measured it; aggregateAnalytics, Lines snapshot 2026-12-16 13:54 UTC; personal_webpage, Rebuild the photos from their originals and stop re-encoding them on every build.">
</picture>

<picture><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/rail-blank.svg?v=9059e608fe"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/rail-links-dark.svg?v=97d92cb020"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/rail-links-light.svg?v=6a349416aa" alt=""></picture><a href="https://henrykanaskie.com"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-narrow-dark.svg?v=20c4c5c1c8"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-narrow-light.svg?v=b2cea950d1"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-dark.svg?v=5956186fbb"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-site-light.svg?v=2f0fec82c8" alt="henrykanaskie.com"></picture></a><a href="https://github.com/henrykanaskie?tab=repositories"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-narrow-dark.svg?v=97c99b5425"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-narrow-light.svg?v=937b74f8ca"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-dark.svg?v=13d5c8f635"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-repos-light.svg?v=98b2e93e34" alt="repositories"></picture></a><a href="SETUP.md"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-narrow-dark.svg?v=459a84d22c"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-narrow-light.svg?v=b716ad92ac"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-dark.svg?v=e823c0f080"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-setup-light.svg?v=78b2aece65" alt="how this is built"></picture></a><a href="data/profile.toml"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-narrow-dark.svg?v=26f5efe254"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-narrow-light.svg?v=410f0eba46"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-dark.svg?v=4ddaae53c8"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/chip-source-light.svg?v=bb53ba5025" alt="the source of truth"></picture></a>

</div>

I am a graduate researcher exploring machine learning applications in electric propulsion and medicinal environments at Oregon State University in the Plasma, Energy, and Space Propulsion Laboratory. I'm into ML, data, and optimization, especially when it's aimed at aerospace or medicine. A couple of the projects below came out of research in the plasma lab: a solver that picks capacitor values for RF matching networks, and signal processing for thruster data. Most of the rest I built because I wanted to use them myself.

- Master's in CS at **Oregon State**, after two years of undergrad research in the plasma lab
- Six months at **DZYNE Technologies**, writing embedded C and C++ and the Python test framework around it
- Outside of school: photography, skiing, and lifting

**Focus:** machine learning · data · optimization · agentic workflows · aerospace · medicine

<sub>Field note: floralytics was built by six of us for the Oregon Bee Project.</sub>

### What I've built

<div align="center">

<a href="https://github.com/henrykanaskie/Cap_Match_Net"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-narrow-dark.svg?v=d9c84049ce"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-narrow-light.svg?v=a3f4186ab7"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-dark.svg?v=3d1a9696f7"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-opt-01-light.svg?v=94fcd0cf07" alt="Cap_Match_Net, qualified at 100%. Picks capacitor values for an RF impedance matching network, but only from parts the lab has on the shelf. So whatever it gives you, you can build right away instead of rounding to real values and checking it again."></picture></a><a href="https://github.com/henrykanaskie/small-shell"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-narrow-dark.svg?v=37a6a348a3"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-narrow-light.svg?v=11f68cc96e"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-dark.svg?v=dacd02d11f"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-sys-01-light.svg?v=8a418ab6e3" alt="small-shell, qualified at 100%. A Unix shell I wrote in C, with job control, I/O redirection, and signal handling. The tricky part was handing the terminal over to a process group and getting it back, which most write-ups skip."></picture></a>

<a href="https://github.com/Kellen-Sullivan/bee-plant-data-exploration"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-narrow-dark.svg?v=31279ad2d3"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-narrow-light.svg?v=ebc34e1184"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-dark.svg?v=b59fcaf6f3"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-mdl-02-light.svg?v=ff5b69fa8c" alt="floralytics, qualified at 100%. Tells you which plants are worth planting in your county, based on the bee visits recorded in the Oregon Bee Atlas. Instead of a general guide, a restoration planner gets a list for the exact place they're planting."></picture></a><a href="https://github.com/henrykanaskie/accliMate"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-narrow-dark.svg?v=be9365bf29"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-narrow-light.svg?v=0013b29642"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-dark.svg?v=1db76c3844"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-03-light.svg?v=cc628955a0" alt="accliMate, qualified at 100%. Ask it questions about a codebase you've never seen, and every answer links back to the lines it came from so you can check it. There's also a dependency view, so you can see what else uses the file you're about to change."></picture></a>

<a href="https://github.com/henrykanaskie/animAgent"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-narrow-dark.svg?v=46c266483c"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-narrow-light.svg?v=443ef504a8"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-dark.svg?v=605dc94716"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-01-light.svg?v=a0a298e6d8" alt="animAgent, qualified at 100%. Shows my running Claude Code agents as little characters in a pixel-art room, so I can tell at a glance who's working and who's waiting on me. It only reads hook metadata and can't touch an agent, so it's safe to leave open."></picture></a><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-narrow-dark.svg?v=18fb193add"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-narrow-light.svg?v=4d211f2fd9"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-dark.svg?v=269fde91ff"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-02-light.svg?v=e8ff9d5509" alt="groupStat, qualified at 100%. Counts the tapbacks in a macOS Messages database and ranks a group chat eight different ways, so arguments get settled by what people reacted to, not what they remember. It works on a copy and never sends anything anywhere."></picture>

<a href="https://github.com/henrykanaskie/Ground-Control"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-narrow-dark.svg?v=12c89a079b"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-narrow-light.svg?v=cd243e0234"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-dark.svg?v=77dde7fc57"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-03-light.svg?v=88d7c0264f" alt="Ground-Control, qualified at 100%. Lists every repo on my machine with its git state, whether an agent is running in it, and its onboarding doc. I built it so I'd stop cd-ing through twenty folders running git status, and so I remember what a project was when I come back to it."></picture></a><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-narrow-dark.svg?v=5f9601da60"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-narrow-light.svg?v=b3e84a7e0a"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-dark.svg?v=439e32e67d"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-tul-04-light.svg?v=7af962a2ca" alt="orchestrate, qualified at 100%. Runs a team of Claude Code agents on a project as a dependency graph, kicking each one off once the agents it depends on report back. It handles the scheduling so I don't have to keep the whole pipeline in my head."></picture>

<a href="https://github.com/henrykanaskie/research-brain"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-04-narrow-dark.svg?v=fb09715b4e"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-04-narrow-light.svg?v=4fe401361d"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-04-dark.svg?v=0116c5abbc"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-04-light.svg?v=7fd320c283" alt="research-brain, flight at 90%. A research library that lives on my own computer. Drop in the papers you read and it lays them out as a map, so papers on the same thing sit together, and you can highlight, take notes, and ask questions about everything you've read."></picture></a><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-narrow-dark.svg?v=b3312531ab"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-narrow-light.svg?v=1bc2db1591"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-dark.svg?v=1f8b5fa001"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-app-02-light.svg?v=7332e4fedd" alt="GrowthApp, flight at 62%. A habit tracker that draws each streak as a strand in one big graph, so you can see a whole month at once instead of a row of checkmarks. It also has widgets that put the same view on your home screen."></picture>

<a href="https://github.com/henrykanaskie/aggregateAnalytics"><picture><source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-narrow-dark.svg?v=e28f075c47"><source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-narrow-light.svg?v=3ee315014f"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-dark.svg?v=ae2f4481cf"><img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/part-qnt-01-light.svg?v=0672cf7b69" alt="aggregateAnalytics, flight at 60%. An Elo model that predicts the margin for every NFL game, in a form you can compare against the betting line. I log each week's picks before kickoff, though that log isn't in the repo yet."></picture></a>

<sub>✓ built, working, done &nbsp;·&nbsp; ▲ in active development</sub>

</div>

<details>
<summary>The same projects as a table</summary>

| Project | What it does | Built with |
|:--|:--|:--|
| **[Cap_Match_Net](https://github.com/henrykanaskie/Cap_Match_Net)**<br><sub>✓ done</sub> | Picks capacitor values for an RF impedance matching network, but only from parts the lab has on the shelf. So whatever it gives you, you can build right away instead of rounding to real values and checking it again.<br><sub>OR-Tools CP-SAT · E12 series parts only</sub> | Python<br>OR-Tools |
| **[small-shell](https://github.com/henrykanaskie/small-shell)**<br><sub>✓ done</sub> | A Unix shell I wrote in C, with job control, I/O redirection, and signal handling. The tricky part was handing the terminal over to a process group and getting it back, which most write-ups skip.<br><sub>POSIX job control · SIGTSTP and SIGINT handled · operating systems course</sub> | C<br>POSIX / libc |
| **[floralytics](https://github.com/Kellen-Sullivan/bee-plant-data-exploration)**<br><sub>✓ done</sub> | Tells you which plants are worth planting in your county, based on the bee visits recorded in the Oregon Bee Atlas. Instead of a general guide, a restoration planner gets a list for the exact place they're planting.<br><sub>truncated SVD over the Bee Atlas · React + FastAPI · six authors</sub> | Python<br>FastAPI<br>NumPy<br>React<br>MapLibre GL |
| **[accliMate](https://github.com/henrykanaskie/accliMate)**<br><sub>✓ done</sub> | Ask it questions about a codebase you've never seen, and every answer links back to the lines it came from so you can check it. There's also a dependency view, so you can see what else uses the file you're about to change.<br><sub>AST-aware chunking · every answer cites its lines · BeaverHacks 2026</sub> | Python<br>FastAPI<br>tree-sitter<br>ChromaDB<br>PyTorch |
| **[animAgent](https://github.com/henrykanaskie/animAgent)**<br><sub>✓ done</sub> | Shows my running Claude Code agents as little characters in a pixel-art room, so I can tell at a glance who's working and who's waiting on me. It only reads hook metadata and can't touch an agent, so it's safe to leave open.<br><sub>reads hook metadata only · 871 tests / 87 suites green</sub> | Swift<br>AppKit<br>SpriteKit |
| **groupStat**<br><sub>✓ done · private</sub> | Counts the tapbacks in a macOS Messages database and ranks a group chat eight different ways, so arguments get settled by what people reacted to, not what they remember. It works on a copy and never sends anything anywhere.<br><sub>reads a copy, not the live one · bodies off by default · standard library only</sub> | Python<br>WKWebView<br>Python standard library |
| **[Ground-Control](https://github.com/henrykanaskie/Ground-Control)**<br><sub>✓ done</sub> | Lists every repo on my machine with its git state, whether an agent is running in it, and its onboarding doc. I built it so I'd stop cd-ing through twenty folders running git status, and so I remember what a project was when I come back to it.<br><sub>Node standard library, no install step · Swift app shell</sub> | JavaScript<br>WKWebView<br>Node standard library |
| **orchestrate**<br><sub>✓ done · private</sub> | Runs a team of Claude Code agents on a project as a dependency graph, kicking each one off once the agents it depends on report back. It handles the scheduling so I don't have to keep the whole pipeline in my head.<br><sub>35 agents across 8 teams · calls the local claude CLI</sub> | JavaScript<br>WKWebView<br>Node standard library |
| **[research-brain](https://github.com/henrykanaskie/research-brain)**<br><sub>▲ 90%</sub> | A research library that lives on my own computer. Drop in the papers you read and it lays them out as a map, so papers on the same thing sit together, and you can highlight, take notes, and ask questions about everything you've read.<br><sub>runs locally, nothing uploaded · Chrome clipping extension · no API key needed</sub> | Python<br>FastAPI<br>NumPy<br>pypdf<br>MCP<br>pywebview |
| **GrowthApp**<br><sub>▲ 62% · private</sub> | A habit tracker that draws each streak as a strand in one big graph, so you can see a whole month at once instead of a row of checkmarks. It also has widgets that put the same view on your home screen.<br><sub>full WidgetKit suite · shared App Group store · no sync yet</sub> | Swift<br>SwiftUI<br>SwiftData<br>WidgetKit |
| **[aggregateAnalytics](https://github.com/henrykanaskie/aggregateAnalytics)**<br><sub>▲ 60%</sub> | An Elo model that predicts the margin for every NFL game, in a form you can compare against the betting line. I log each week's picks before kickoff, though that log isn't in the repo yet.<br><sub>log not committed yet · 111 tests · walk-forward, not backfit</sub> | Python<br>FastAPI<br>NumPy<br>polars<br>scikit-learn |

</details>

### Toolbox

- **Python** for models, data pipelines, and most of my analysis
- **C / C++** for embedded work and the OS projects
- **Swift** for native Mac and iOS apps, plus app shells around local servers
- **Node, no deps** for local dashboards, using just the standard library so there's nothing to install
- **MATLAB** for signal processing on plasma thruster data in the lab
- **VHDL** for FPGA modules that read micro-sensor signals

<div align="center">

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-narrow-dark.svg?v=5e053ae0f1">
  <source media="(max-width: 500px)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-narrow-light.svg?v=d6848fb318">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-dark.svg?v=8929c476bd">
  <img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/main/assets/composition-light.svg?v=39aaac2927" alt="Language composition: Python 68%, JavaScript 10%, TypeScript 9%, C 7%, Swift 6%, Shell 0%.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/output/github-snake-dark.svg">
  <img src="https://raw.githubusercontent.com/henrykanaskie/henrykanaskie/output/github-snake.svg" alt="A snake eating the contribution graph">
</picture>

<sub>
Built 2026-12-16 19:12 UTC from <code>data/profile.toml</code> by <code>scripts/build.py</code>, rebuilt every morning.
</sub>

<br><br>

<img src="https://komarev.com/ghpvc/?username=henrykanaskie&style=flat-square&color=1f6feb&labelColor=16202b&label=profile+views" alt="Profile views">

</div>
