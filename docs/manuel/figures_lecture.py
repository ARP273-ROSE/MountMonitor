#!/usr/bin/env python3
"""Figures of the chapter "Recognising a fault" (signatures), in three languages.

    python3 docs/manuel/figures_lecture.py        (from the repository root)

Synthetic signals with a known cause, drawn in MountMonitor's colours (dark
background, magenta RA, red DEC, blue rolling sigma, white seismometer), so
that the reader recognises them on the screen. Nothing comes from a real
site. Outputs: docs/manuel/captures/{en,fr,nl}-sig-*.pdf. The spectra use
src/core/spectrum.py, the very code of the FFT window.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC.parents[1]))
from src.core.spectrum import spectrum  # noqa: E402

OUT = SRC / "captures"
BG, GRID, TXT = "#0f0f14", "#2a2a33", "#b8b8c0"
RA, DEC, STD, SEI, TOL = "#c864c8", "#c85050", "#5082dc", "#e6e6e6", "#3c9a4a"
HZ = 2.0                       # MountMonitor's sampling rate
SIGMA_WIN = 60.0               # rolling window, s

LABELS = {
    "fr": dict(t="Temps (min)", dev="Écart (″)", sig="σ glissant (″)", per="Période (s)",
               amp="Amplitude (″ crête)", ra="AD", dec="DÉC", sei="Sismomètre",
               dith="dither", rev="dither en sens inverse", gust="rafales",
               creep="le câble se tend", rel="il se libère", flip="retournement"),
    "en": dict(t="Time (min)", dev="Deviation (″)", sig="Rolling σ (″)", per="Period (s)",
               amp="Amplitude (″ peak)", ra="RA", dec="DEC", sei="Seismometer",
               dith="dither", rev="dither the other way", gust="gusts",
               creep="the cable tightens", rel="it lets go", flip="flip"),
    "nl": dict(t="Tijd (min)", dev="Afwijking (″)", sig="Glijdende σ (″)", per="Periode (s)",
               amp="Amplitude (″ piek)", ra="RK", dec="DEC", sei="Seismometer",
               dith="dither", rev="dither in andere richting", gust="windstoten",
               creep="de kabel spant", rel="hij schiet los", flip="meridiaanwissel"),
}


def rolling_sigma(v, win=SIGMA_WIN, hz=HZ):
    n = int(win * hz)
    out = np.full(len(v), np.nan)
    c1 = np.cumsum(np.r_[0, v]); c2 = np.cumsum(np.r_[0, v * v])
    for i in range(n, len(v) + 1):
        m = (c1[i] - c1[i - n]) / n
        out[i - 1] = np.sqrt(max((c2[i] - c2[i - n]) / n - m * m, 0))
    return out


def style(ax):
    ax.set_facecolor(BG)
    ax.grid(True, color=GRID, lw=0.5)
    ax.tick_params(colors=TXT, labelsize=7)
    for s in ax.spines.values():
        s.set_color(GRID)
    ax.xaxis.label.set_color(TXT); ax.yaxis.label.set_color(TXT)
    ax.xaxis.label.set_size(8); ax.yaxis.label.set_size(8)


def figure(rows=1, h=2.1):
    fig, axes = plt.subplots(rows, 1, figsize=(6.3, h * rows), squeeze=False)
    fig.patch.set_facecolor(BG)
    for ax in axes[:, 0]:
        style(ax)
    return fig, axes[:, 0]


def trace(ax, t, v, colour, L, label, tol=None, sigma=True):
    ax.plot(t / 60, v, color=colour, lw=0.8, label=label, zorder=3)
    if tol:
        for y in (-tol, tol):
            ax.axhline(y, color=TOL, lw=0.8)
    ax.set_xlabel(L["t"]); ax.set_ylabel(L["dev"])
    if sigma:
        ax2 = ax.twinx()
        ax2.plot(t / 60, rolling_sigma(v), color=STD, lw=1.0)
        ax2.set_ylim(0, None)
        ax2.tick_params(colors=STD, labelsize=7)
        ax2.set_ylabel(L["sig"], color=STD, size=8)
        for s in ax2.spines.values():
            s.set_color(GRID)
    ax.set_xlim(t[0] / 60, t[-1] / 60)


def note(ax, x_min, y, text):
    ax.annotate(text, (x_min, y), color=TXT, size=7, ha="center",
                bbox=dict(fc=BG, ec=GRID, lw=0.5, pad=1.5))


def save(fig, lg, name):
    fig.tight_layout(pad=0.4)
    fig.savefig(OUT / f"{lg}-sig-{name}.pdf", facecolor=BG)
    plt.close(fig)


def jitter(n, s, seed):
    return s * np.random.default_rng(seed).normal(size=n)


def staircase(t, steps):
    v = np.zeros_like(t)
    for at, h in steps:
        v[t >= at] += h
    return v


def main():
    t = np.arange(0, 1800, 1 / HZ)          # 30 min
    n = len(t)
    for lg, L in LABELS.items():
        # 1. Healthy night: steps (dithers) and a small jitter
        fig, (ax,) = figure()
        v = staircase(t, [(300, 2.5), (600, -3.0), (900, 1.8), (1200, -2.2), (1500, 2.9)]) \
            + jitter(n, 0.2, 1)
        trace(ax, t, v, RA, L, L["ra"])
        for at in (300, 600, 900, 1200, 1500):
            note(ax, at / 60, 3.6, L["dith"])
        ax.set_ylim(-4, 4.4)
        save(fig, lg, "normal")

        # 2. Periodic error: 480 s, 1.5" peak, a 240 s harmonic; and its spectrum
        fig, (ax, axf) = figure(2)
        v = 1.5 * np.sin(2 * np.pi * t / 480) + 0.4 * np.sin(2 * np.pi * t / 240 + 1) \
            + jitter(n, 0.15, 2)
        trace(ax, t, v, RA, L, L["ra"], sigma=False)
        f, a = spectrum(t, v)
        keep = (f > 0) & (1 / np.maximum(f, 1e-9) < 900)
        p = 1 / f[keep][::-1]; amp = a[keep][::-1]
        axf.plot(p, amp, color=RA, lw=1.0)
        axf.set_xlim(0, 900)
        axf.set_xlabel(L["per"]); axf.set_ylabel(L["amp"])
        for P, A in ((480, 1.5), (240, 0.4)):
            note(axf, P, A + 0.15, f"{P} s")
        axf.set_ylim(0, 1.9)
        save(fig, lg, "vis")

        # 3. Backlash, RA: the axis jumps ahead in one second, is pulled back
        #    in three, overshoots, settles in about ten (the 2020 case).
        fig, (ax, axd) = figure(2)
        v = jitter(n, 0.2, 3)
        t0 = 840.0
        d = t - t0
        bump = np.where((d >= 0) & (d < 1.0), 13.6 * d, 0.0)
        after = d >= 1.0
        dd = d[after] - 1.0
        bump[after] = 13.6 * np.exp(-dd / 1.3) - 1.4 * np.sin(np.pi * np.minimum(dd, 10) / 10) \
            * np.exp(-np.maximum(dd - 4, 0) / 4)
        v = v + bump
        # zoomed on the event: it lasts seconds, invisible on 30 min
        trace(ax, t, v, RA, L, L["ra"], tol=2.0, sigma=False)
        ax.set_xlim((t0 - 10) / 60, (t0 + 30) / 60)
        ax.set_ylim(-3, 15.5)
        # DEC: after a dither the other way, the axis lags then creeps in
        w = staircase(t, [(300, 3.0), (900, -3.0), (1500, 3.0)]) + jitter(n, 0.2, 4)
        for at in (900,):
            m = (t >= at) & (t < at + 120)
            w[m] += 1.6 * np.exp(-(t[m] - at) / 35)
        trace(axd, t, w, DEC, L, L["dec"], tol=2.0)
        note(axd, 900 / 60 + 4.5, 2.4, L["rev"])
        axd.set_ylim(-5, 5)
        save(fig, lg, "jeu")

        # 4. Wind: bursts on both axes at the same time as the seismometer
        fig, (ax, axs) = figure(2)
        rng = np.random.default_rng(5)
        env = np.zeros(n)
        for c in (420, 470, 1010, 1060, 1090, 1490):
            env += 1.4 * np.exp(-0.5 * ((t - c) / 8) ** 2)
        v = jitter(n, 0.2, 6) + env * rng.normal(size=n)
        trace(ax, t, v, RA, L, L["ra"], tol=2.0)
        note(ax, 1050 / 60, 3.7, L["gust"])
        ax.set_ylim(-4.5, 4.5)
        s = 40 * rng.normal(size=n) * (0.15 + env)
        axs.plot(t / 60, s, color=SEI, lw=0.6)
        axs.set_xlim(0, 30); axs.set_xlabel(L["t"]); axs.set_ylabel(L["sei"])
        save(fig, lg, "vent")

        # 5. Cable snag: slow creep, then a sudden release
        fig, (ax,) = figure()
        v = jitter(n, 0.2, 7)
        m = (t >= 500) & (t < 1300)
        v[m] += 3.5 * ((t[m] - 500) / 800) ** 1.5
        r = t >= 1300
        v[r] += 3.5 * np.exp(-(t[r] - 1300) / 3) * np.cos((t[r] - 1300) / 1.2)
        trace(ax, t, v, RA, L, L["ra"], tol=2.0)
        note(ax, 15, 3.6, L["creep"]); note(ax, 1300 / 60 + 2.5, -2.9, L["rel"])
        ax.set_ylim(-4, 4.6)
        save(fig, lg, "cable")


if __name__ == "__main__":
    main()
    print("figures written to", OUT)
