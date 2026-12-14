<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Andrea Alfano — Chief Artificial Intelligence Officer at KinAI" src="assets/header-light.svg" width="100%">
</picture>

<sub>The header is a spike raster from a real leaky integrate-and-fire simulation, not a drawing — <a href="scripts/header.py"><code>scripts/header.py</code></a> regenerates it bit for bit.</sub>

<br>

I lead artificial intelligence at **[KinAI](https://kinai.it)**, a performance intelligence platform that monitors and improves the psychophysical condition of athletes. Outside it, I do independent research on neural architectures that do not look like transformers — and I publish what they fail at as carefully as what they do.

<br>

## Research

### [`spiking-reservoir-lm`](https://github.com/alfanowski/spiking-reservoir-lm) — a language model whose core is never trained

```
next byte ◄── windowed causal attention readout ········ trained
                          ▲
             ┌────────────┴───────────────────────┐
             │  frozen LIF reservoir              │
             │  8,192 neurons · random wiring     │ ··· never trained
             │  recurrent matrix in tensor-train  │ ··· never materialised
             │  form, rank 8                      │
             └────────────▲───────────────────────┘
                          │
             byte embedding (vocab 256) ················ trained
                          ▲
                   raw UTF-8 bytes

                               ~1.5M trained parameters in total
```

A randomly wired spiking network does the recurrence and is never touched by gradient descent; only the byte embedding and a small attention readout learn. The [paper](https://github.com/alfanowski/spiking-reservoir-lm/blob/main/PAPER.md) (~21,000 words) argues from first principles why a frozen reservoir cannot store knowledge, measures where it still earns its keep, and discloses an unresolved safety gap instead of burying it.

`Python` `PyTorch` `snnTorch` · 152 tests · Apache-2.0

### [`GameSpike`](https://github.com/alfanowski/GameSpike) — the same reservoir, asked to play, and losing on the record

The reservoir core reused unmodified as a reinforcement-learning agent for *Super Mario Land*, against a GRU baseline matched on trainable parameters. Pre-registered, 2 arms × 10 seeds × 1,000,064 environment steps. **The frozen reservoir lost** — by 6.17 to 7.72 points of mean return, exact permutation *p* between 0.0004 and 0.0016, Cohen's *d* from −1.27 to −1.91 — and it is published exactly that way.

`Python` `PyTorch` `PPO` `PyBoy` · Apache-2.0

<br>

## Building

| Project | What it is | Built with | State |
|---|---|---|---|
| **[SwissBunker](https://github.com/alfanowski/swissbunker)** | Humanity's public-domain knowledge on one external disk: Wikipedia, books, manuals, maps. Hybrid retrieval plus an LLM that runs in the host computer's browser over WebGPU. Nothing is installed on the machine, nothing is left behind. | Rust · WASM · WebGPU · SQLite | end-to-end working |
| **[AlfaCode](https://github.com/alfanowski/AlfaCode)** | Starts the real, unmodified Claude Code CLI and hands it more models through a local relay: Google AI Studio, OpenCode Zen and compatible APIs, inside its own `/model` picker. | TypeScript · Node.js | alpha · MIT |
| **[UniSkills](https://github.com/alfanowski/UniSkills)** | Agent skills that carry their own method, evidence rules and stop conditions, for code review, security, performance, debugging, research and reverse engineering. | Python · Agent Skills spec | 12 skills · 6 packs · 36 eval cases · MIT |
| **[X-Scan](https://github.com/alfanowski/X-Scan)** | Network vulnerability scanner: port discovery cross-referenced with live CVE data from the NVD, filtered for what actually applies to the target. | Python · Nmap · NVD API | v1.1 |

<br>

## How I work

```
1  decide how a result will be judged before seeing it
2  compare against a baseline matched on parameters, data and compute
3  report what happened, including when it disproves me
4  treat efficiency as a design input, not a cleanup pass
```

<br>

## Toolbox

**Models** &nbsp; PyTorch · snnTorch · spiking networks · reservoir computing · tensor networks · reinforcement learning<br>
**Systems** &nbsp; Python · TypeScript · Rust · PostgreSQL · Docker · Linux<br>
**Web** &nbsp; Next.js · React · Tailwind CSS<br>
**Agents** &nbsp; Claude Code · Agent Skills · multi-provider LLM tooling

<br>

<p>
  <a href="https://www.linkedin.com/in/alfanoandrea"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="https://kinai.it"><b>KinAI</b></a> &nbsp;·&nbsp;
  <sub>Brescia, Italy</sub>
</p>
