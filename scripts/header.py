"""Render the profile header: a spike raster from a small leaky integrate-and-fire network.

Every tick in the header is a real spike from the simulation below (no decoration added),
so the image is reproducible bit for bit: `python3 scripts/header.py`.
Standard library only.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

SEED = 8192          # nod to the 8,192-neuron reservoir in spiking-reservoir-lm
N = 72               # neurons (rows)
T = 560              # simulation steps (columns)
TAU = 12.0           # membrane time constant, in steps
V_TH = 1.0           # firing threshold
REFRACTORY = 3       # steps
P_CONN = 0.08        # recurrent connection probability
W_SCALE = 0.34       # recurrent weight scale

WIDTH, HEIGHT = 1280, 320
PAD_X, PAD_Y = 0, 34
TEXT_ZONE = 0.64     # fraction of the width where spikes fade out under the title


def simulate() -> list[list[int]]:
    """Return spikes[t] = list of neuron indices that fired at step t."""
    rng = random.Random(SEED)
    weights = [
        [
            (rng.gauss(0.0, 1.0) * W_SCALE) if (i != j and rng.random() < P_CONN) else 0.0
            for j in range(N)
        ]
        for i in range(N)
    ]
    # Each neuron has a preferred phase, so a slow travelling wave sweeps the population.
    phase = [2.0 * math.pi * i / N for i in range(N)]
    v = [rng.random() * 0.5 for _ in range(N)]
    refractory = [0] * N
    last = [0] * N
    raster: list[list[int]] = []
    for t in range(T):
        drive = 0.55 + 0.5 * math.sin(2.0 * math.pi * t / 190.0)
        fired: list[int] = []
        for i in range(N):
            if refractory[i]:
                refractory[i] -= 1
                continue
            wave = 0.55 * max(0.0, math.cos(2.0 * math.pi * t / 140.0 - phase[i]))
            recurrent = sum(weights[i][j] for j in range(N) if last[j])
            current = 0.53 + 0.42 * drive + 1.1 * wave + recurrent + rng.gauss(0.0, 0.24)
            v[i] += (-v[i] + current) / TAU * 4.0
            if v[i] >= V_TH:
                fired.append(i)
                v[i] = 0.0
                refractory[i] = REFRACTORY
        last = [0] * N
        for i in fired:
            last[i] = 1
        raster.append(fired)
    return raster


def render(raster: list[list[int]], *, dark: bool) -> str:
    ink = "#E6EDF3" if dark else "#1F2328"
    muted = "#7D8590" if dark else "#59636E"
    accent = "#58A6FF" if dark else "#0969DA"
    col_w = (WIDTH - 2 * PAD_X) / T
    row_h = (HEIGHT - 2 * PAD_Y) / N

    # Group ticks into opacity buckets so the file stays small (one path per bucket).
    buckets: dict[int, list[str]] = {}
    total = 0
    for t, fired in enumerate(raster):
        x = PAD_X + t * col_w
        frac = t / T
        if frac < TEXT_ZONE:
            alpha = 0.05 + 0.55 * (frac / TEXT_ZONE) ** 2.2
        else:
            alpha = 0.60 + 0.40 * (frac - TEXT_ZONE) / (1.0 - TEXT_ZONE)
        bucket = min(9, int(alpha * 10))
        for i in fired:
            y = PAD_Y + i * row_h
            buckets.setdefault(bucket, []).append(f"M{x:.1f} {y:.1f}h1.3v{row_h * 0.62:.1f}h-1.3z")
            total += 1

    paths = "\n".join(
        f'  <path fill="{ink}" fill-opacity="{(b + 0.5) / 10:.2f}" d="{"".join(d)}"/>'
        for b, d in sorted(buckets.items())
    )
    mono = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"
    sans = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Andrea Alfano — spike raster of a leaky integrate-and-fire network">
<title>Andrea Alfano</title>
<g shape-rendering="crispEdges">
{paths}
</g>
<g font-family="{sans}">
  <text x="56" y="150" fill="{ink}" font-size="54" font-weight="600" letter-spacing="-1.2">Andrea Alfano</text>
  <text x="58" y="190" fill="{muted}" font-size="19" letter-spacing="0.2">Chief Artificial Intelligence Officer · <tspan fill="{accent}">KinAI</tspan></text>
</g>
<g font-family="{mono}" font-size="12" fill="{muted}" letter-spacing="0.6">
  <text x="58" y="256">{N} LIF neurons · {T} steps · {total:,} spikes · seed {SEED}</text>
</g>
</svg>
"""


def main() -> None:
    raster = simulate()
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for dark in (True, False):
        name = "header-dark.svg" if dark else "header-light.svg"
        (out / name).write_text(render(raster, dark=dark), encoding="utf-8")
    rates = sum(len(f) for f in raster) / (N * T)
    print(f"spikes={sum(len(f) for f in raster)} mean_rate={rates:.3f} per neuron-step")


if __name__ == "__main__":
    main()
