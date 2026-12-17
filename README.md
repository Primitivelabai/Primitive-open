<p align="center">
  <img src="assets/primitive-open-banner.jpg" alt="Primitive Open: open source from Primitive Labs. Skills, apps and extensions." width="100%">
</p>

<p align="center">
  Open source tools from Primitive AI Labs, Australia.
</p>

<p align="center">
  <a href="LICENSE"><img alt="Licence: Apache 2.0" src="https://img.shields.io/badge/licence-Apache%202.0-2a2a28?style=flat-square&labelColor=0d0d0c"></a>
</p>

<p align="center">
  <a href="#agent-proof">Agent Proof</a> ·
  <a href="#shark-tank-grill-me">Shark Tank Grill Me</a> ·
  <a href="#more-open-source">More open source</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

---

Primitive Open holds our agent skills and points to the rest of our open source. Looking for our experiments and proofs? They live in [Primitive Labs Open](https://github.com/Primitivelabai/primitive-labs-open).

## Agent Proof

[![Agent Proof. Correct responses on 23 of 63 runs without skills and 60 of 63 with skills.](agentproof/assets/hero.png)](agentproof)

An agent says the job is done. Did it run the test? Did it check the screen? [Agent Proof](agentproof) gives agents seven skills for catching mistakes like these before they report back.

In our prompt benchmark, the model avoided the trap in **60 of 63 runs** with the skills, up from **23 of 63** without them. Two blind judges scored the answers. We supplied the skills in the prompt. Testing whether an agent selects and uses them on its own is the next experiment.

[Try the interactive Agent Proof example](https://primitiveai.com.au/agent-proof)

[Inspect the cases, responses and scores](agentproof/bench) · [Read the seven skills](agentproof)

```sh
npx skills add Primitivelabai/Primitive-open
```

## Shark Tank Grill Me

<img align="right" src="assets/shark-tank-grill-me.svg" width="200" alt="Pixel shark carrying a red pencil">

[Shark Tank Grill Me](tools/shark-tank-grill-me/SKILL.md) is a standalone skill for writing professional messages. It checks references, reads the draft from the recipient's perspective and keeps your edits intact across revisions.

Try asking it to review an introduction. What gives the recipient a reason to reply? Which claims need evidence? Is the next step clear?

This skill has not been benchmarked.

```sh
npx skills add Primitivelabai/Primitive-open --skill shark-tank-grill-me
```

<br clear="right">

## More open source

| Project | What it does |
| :--- | :--- |
| [Decoder](https://github.com/Primitivelabai/decoder) | Explains how things work in 3D, in a single HTML file |
| [Lettuce](https://github.com/Primitivelabai/lettuce) | Approvals, time limits and receipts for what your AI agent does through MCP |
| [Paper plugin](https://github.com/Primitivelabai/paper-plugin) | Docs, slides, canvases and sites you build side by side with your agent |
| [Delegation verifier](https://github.com/Primitivelabai/delegation-verifier) | A reproducible test of delegated AI permissions |
| [Keylime](https://github.com/Primitivelabai/keylime) | Make a real passkey in your browser, watch every step, then try to break it |
| [Parsley](https://github.com/Primitivelabai/parsley) | Traces Windows crashes, performance and network activity on your own PC |
| [Punnet for Marketplace](https://github.com/Primitivelabai/punnet-marketplace) | A browser extension that tidies Facebook Marketplace |

Each project has its own licence.

## Help us improve

Found a bug or have an idea? [Open an issue](https://github.com/Primitivelabai/Primitive-open/issues/new/choose) or read the [contribution guide](CONTRIBUTING.md). For anything sensitive, follow the [security policy](SECURITY.md).

## Licence

Repository material is available under the [Apache License 2.0](LICENSE), subject to any explicit notices in individual components.

---

<p align="center"><a href="https://github.com/Primitivelabai">primitive ai labs</a> · <a href="https://primitiveai.com.au/showcase">Project showcase</a></p>
