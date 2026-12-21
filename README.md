<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="docs/readme/hero-mobile.png">
    <source media="(max-width: 600px)" srcset="docs/readme/hero-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/readme/hero.png">
    <img src="docs/readme/hero.gif" width="900" alt="1nk1 — software engineer. A turquoise terminal prompt dissolves into particles.">
  </picture>
</p>

<h1 align="center">Developer tools &amp; GPU inference</h1>

<p align="center">
  <strong>I build developer tools and work on GPU inference for AMD hardware.</strong><br>
  My open-source contributions range from handling split streaming events to connecting Java to ROCm.
</p>

<p align="center">
  <a href="#selected-contributions">Contributions</a> ·
  <a href="#technology-stack">Stack</a> ·
  <a href="#engineering-workflow">Workflow</a> ·
  <a href="#contact">Contact</a>
</p>

## Engineering expertise

<p align="center">
  <a href="https://github.com/ml-cab/juno/pull/31"><img src="docs/readme/tiles/ai.svg" width="266" alt="AI &amp; Machine Learning — GPU inference in jUno"></a>
  <a href="https://github.com/ml-cab/juno/pull/31"><img src="docs/readme/tiles/architecture.svg" width="266" alt="Software Architecture — interchangeable GPU backends"></a>
  <a href="https://github.com/ex-machina-co/opencode-anthropic-auth/pull/218"><img src="docs/readme/tiles/tools.svg" width="266" alt="Developer Tools — streaming tool calls"></a><br>
  <a href="https://github.com/SeleniumQALight/G37Project/pull/269"><img src="docs/readme/tiles/qa.svg" width="266" alt="QA &amp; Test Automation — REST tests and Allure reports"></a>
  <a href="https://github.com/ex-machina-co/opencode-anthropic-auth/pull/250"><img src="docs/readme/tiles/security.svg" width="266" alt="Security &amp; Authentication — OAuth hardening"></a>
  <a href="https://github.com/ml-cab/juno/pull/28"><img src="docs/readme/tiles/infra.svg" width="266" alt="Infrastructure &amp; DevOps — AMD GPU runtime support"></a>
</p>

## Technology stack

<p align="center">
  <img src="docs/readme/stack/typescript.svg" width="128" alt="TypeScript">
  <img src="docs/readme/stack/java.svg" width="128" alt="Java">
  <img src="docs/readme/stack/rocm.svg" width="128" alt="ROCm">
  <img src="docs/readme/stack/hip.svg" width="128" alt="HIP">
  <img src="docs/readme/stack/rest.svg" width="128" alt="REST">
  <img src="docs/readme/stack/allure.svg" width="128" alt="Allure">
</p>

I use **TypeScript** for developer tools and **Java** for GPU integration and API tests. The jUno backend calls **ROCm/HIP** through Java’s Foreign Function &amp; Memory API. My **REST** test work includes **Allure** reporting.

## Engineering workflow

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="docs/readme/flow-mobile.png">
    <source media="(max-width: 600px)" srcset="docs/readme/flow-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/readme/flow.png">
    <img src="docs/readme/flow.gif" width="900" alt="Reproduce, design, implement, test and review a streaming fix.">
  </picture>
</p>

**Example: [a tool name split across two streaming chunks](https://github.com/ex-machina-co/opencode-anthropic-auth/pull/218).** Reproduce the split, decide when the name is complete, implement the change, test different split points, then review the result against the original failure.

## Selected contributions

These are my merged pull requests in projects maintained by others.

<p align="center">
  <a href="https://github.com/ml-cab/juno/pull/31"><img src="docs/readme/projects/juno.svg" width="396" alt="jUno #31 — add AMD GPU inference through Java and ROCm"></a>
  <a href="https://github.com/ex-machina-co/opencode-anthropic-auth/pull/250"><img src="docs/readme/projects/oauth.svg" width="396" alt="OpenCode Anthropic Auth #250 — harden OAuth and response handling"></a>
  <a href="https://github.com/ex-machina-co/opencode-anthropic-auth/pull/218"><img src="docs/readme/projects/stream.svg" width="396" alt="OpenCode Anthropic Auth #218 — handle tool names split across chunks"></a>
  <a href="https://github.com/SeleniumQALight/G37Project/pull/269"><img src="docs/readme/projects/tests.svg" width="396" alt="G37Project #269 — add REST tests and Allure reporting"></a>
</p>

**[18 merged public pull requests](https://github.com/search?q=author%3A1nk1+is%3Apr+is%3Amerged+is%3Apublic+-user%3A1nk1&type=pullrequests) across 3 upstream repositories** as of 21 December 2026. This counts contributions outside my account and excludes my forks.

## Contact

For a technical question or an open-source collaboration, [start a public conversation on GitHub](https://github.com/1nk1/1nk1/issues/new). Please keep confidential information out of public issues.
