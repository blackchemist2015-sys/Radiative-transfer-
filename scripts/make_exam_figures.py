"""
Drawings for the proposed exam questions (one per solution step).

    python3 scripts/make_exam_figures.py

Writes figures/EX1_...png to figures/EX8_...png, in the style of make_figures.py.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from make_figures import C, arrow, plt, save, Circle, Ellipse, Polygon, Rectangle  # noqa: E402
import lte_solvers as rt  # noqa: E402


def eye(ax, x, y, s=0.18, facing="left"):
    """A small schematic eye (observer)."""
    ax.add_patch(Ellipse((x, y), 2.2 * s, 1.2 * s, fc="white", ec="k", lw=1.2, zorder=5))
    ax.add_patch(Circle((x + (-0.45 if facing == "left" else 0.45) * s, y), 0.35 * s, color="k", zorder=6))


def photon(ax, p, q, color, lw=1.6):
    """Wavy photon from p to q, ending in an arrowhead."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    L = np.hypot(*d)
    t = np.linspace(0, 1, 120)
    n = np.array([-d[1], d[0]]) / L
    pts = p[None, :] + t[:, None] * d[None, :] * 0.9 + 0.06 * np.sin(2 * np.pi * 6 * t)[:, None] * n[None, :]
    ax.plot(pts[:, 0], pts[:, 1], color=color, lw=lw)
    arrow(ax, tuple(pts[-1]), tuple(q), color=color, lw=lw, ms=11)


# ---------------------------------------------------------------- Q1, step 1
def ex1_intensity_flux():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.0), gridspec_kw={"width_ratios": [1, 1.5]})
    ax = axs[0]
    ax.set_xlim(0, 4); ax.set_ylim(0, 3); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(Ellipse((2, 0.8), 1.6, 0.45, fc="#9ec5e8", ec=C[0], lw=1.5))
    ax.text(2.95, 0.6, "area $dA$", fontsize=10)
    arrow(ax, (2, 0.8), (2, 2.6), color="k", lw=1.3)
    ax.text(2.05, 2.55, r"normal $\hat n$", fontsize=10)
    arrow(ax, (2, 0.8), (3.1, 2.45), color=C[1], lw=2)
    ax.plot([2, 2.85, 3.35, 2], [0.8, 2.55, 2.3, 0.8], color=C[1], lw=0.8, alpha=0.6)
    ax.text(3.2, 2.62, r"beam in $d\Omega$", color=C[1], fontsize=10)
    ax.annotate("", (2.35, 1.35), (2, 1.45), arrowprops=dict(arrowstyle="-", connectionstyle="arc3,rad=-0.4"))
    ax.text(2.2, 1.55, r"$\theta$", fontsize=11)
    ax.set_title(r"intensity: one beam;  flux: $F=\int\,I\,\cos\theta\;d\Omega$", fontsize=10.5)
    ax = axs[1]
    ax.set_xlim(0, 10); ax.set_ylim(-1.8, 1.5); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(Circle((0.9, 0), 0.8, color="#f4a259"))
    ax.text(0.9, 0, "Sun", ha="center", va="center", fontsize=10)
    for x, lab in ((4.3, r"distance $r$: flux $F$, solid angle $\Omega$"), (8.6, r"distance $2r$: $F/4$, $\Omega/4$")):
        ax.plot([0.9, x], [0.8, 0], color=C[0], lw=1)
        ax.plot([0.9, x], [-0.8, 0], color=C[0], lw=1)
        eye(ax, x + 0.25, 0, s=0.2, facing="left")
        ax.text(x - 0.2, -1.05 if x < 5 else 0.55, lab, ha="center", fontsize=9.5)
    ax.text(5.6, -1.65, r"$I = F/\Omega$ is the same: the Sun looks smaller, not dimmer per patch",
            ha="center", fontsize=10, color=C[1])
    ax.set_title("intensity does not change with distance", fontsize=10.5)
    save(fig, "EX1_intensity_flux.png")


# ---------------------------------------------------------------- Q1, step 2
def ex2_optical_depth():
    fig, axs = plt.subplots(1, 2, figsize=(10, 2.9), gridspec_kw={"width_ratios": [1.15, 1]})
    ax = axs[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis("off")
    for y0, w, col, lab, out in ((2.3, 0.6, "#cfe3f5", r"thin: $\tau\ll1$", 2.2), (0.2, 3.0, "#3f7cc0", r"thick: $\tau\gg1$", 0.6)):
        ax.add_patch(Rectangle((3.2, y0), w, 1.4, fc=col, ec=C[0]))
        ax.text(3.2 + w / 2, y0 + 1.55, lab, ha="center", fontsize=10)
        ax.add_patch(Polygon([(0.6, y0 + 0.45), (3.2, y0 + 0.45), (3.2, y0 + 0.95), (0.6, y0 + 0.95)], color=C[3]))
        ax.text(0.7, y0 + 0.58, r"background $I_0$", fontsize=9)
        x1 = 3.2 + w
        h = 0.5 * out / 2.2
        ax.add_patch(Polygon([(x1, y0 + 0.7 - h / 2), (9.4, y0 + 0.7 - h / 2), (9.4, y0 + 0.7 + h / 2), (x1, y0 + 0.7 + h / 2)],
                             color=C[3] if out > 1 else "#9ec5e8"))
    ax.text(6.8, 3.15, r"$I\approx I_0$: we see through", fontsize=9.5)
    ax.text(6.4, 1.05, r"$I\to S$: we see only the gas", fontsize=9.5)
    ax = axs[1]
    tau = np.linspace(0, 5, 200)
    for I0, col, lab in ((2.0, C[1], r"beam brighter than $S$ fades"), (0.0, C[0], r"fainter beam brightens")):
        ax.plot(tau, I0 * np.exp(-tau) + (1 - np.exp(-tau)), color=col, lw=2.2, label=lab)
    ax.axhline(1, color="k", ls="--", lw=1); ax.text(4.0, 1.07, r"$S$", fontsize=11)
    ax.set_xlabel(r"optical depth $\tau$"); ax.set_ylabel(r"$I/S$")
    ax.set_title(r"$dI/d\tau = S - I$: the beam relaxes to $S$", fontsize=10.5)
    ax.legend(loc="center right", fontsize=9)
    save(fig, "EX2_optical_depth.png")


# ---------------------------------------------------------------- Q1, step 3
def ex3_blackbody():
    fig, axs = plt.subplots(1, 2, figsize=(10, 2.9), gridspec_kw={"width_ratios": [0.8, 1.4]})
    ax = axs[0]
    ax.set_xlim(0, 4); ax.set_ylim(-0.7, 3); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(Rectangle((0.3, 0.4), 2.2, 2.2, fc="#e76f51", ec="k", lw=3))
    ax.add_patch(Rectangle((2.42, 1.35), 0.16, 0.3, fc="white", ec="white"))
    for k in range(6):
        a = np.random.default_rng(k).uniform(0, 2 * np.pi)
        x0, y0 = 1.4 + 0.5 * np.cos(a), 1.5 + 0.5 * np.sin(a)
        arrow(ax, (x0, y0), (x0 + 0.35 * np.cos(a + 1), y0 + 0.35 * np.sin(a + 1)), color="#ffd166", lw=1.2, ms=8)
    photon(ax, (2.6, 1.5), (3.8, 1.5), C[1])
    ax.text(1.4, -0.6, "oven with a small hole:\nspectrum depends only on $T$", ha="center", fontsize=9.5)
    ax = axs[1]
    lam = np.linspace(100e-9, 2000e-9, 600)
    for T, col in ((4500, C[1]), (5772, C[3]), (7000, C[0])):
        B = rt.planck_lambda(lam, T) / 1e13
        ax.plot(lam * 1e9, B, color=col, lw=2.2, label=f"{T} K" + (" (Sun)" if T == 5772 else ""))
        lm = 2.898e-3 / T
        ax.plot(lm * 1e9, rt.planck_lambda(lm, T) / 1e13, "o", color=col)
    Ts = np.linspace(4300, 7300, 50)
    ax.plot(2.898e-3 / Ts * 1e9, rt.planck_lambda(2.898e-3 / Ts, Ts) / 1e13, "k--", lw=1)
    ax.annotate("Sun peaks at 500 nm", (500, rt.planck_lambda(500e-9, 5772) / 1e13), (900, 6.0),
                arrowprops=dict(arrowstyle="->"), fontsize=9.5)
    ax.text(1250, 3.3, r"Wien: $\lambda_{\max}T = 2.90\times10^{-3}$ m K" "\n" r"Stefan–Boltzmann: $F=\sigma T^4$",
            fontsize=9.5)
    ax.set_xlabel("wavelength [nm]"); ax.set_ylabel(r"$B_\lambda$ [$10^{13}$ W m$^{-3}$ sr$^{-1}$]")
    ax.set_title("hotter: brighter at every wavelength, peak moves to the blue", fontsize=10.5)
    ax.legend(fontsize=9)
    save(fig, "EX3_blackbody.png")


# ---------------------------------------------------------------- Q1, step 4
def ex4_te_lte_nlte():
    fig, axs = plt.subplots(1, 3, figsize=(10, 2.9))
    rng = np.random.default_rng(3)
    titles = ("TE: one temperature", "LTE: matter at local $T$", "non-LTE: radiation rules")
    notes = (r"$I_\nu = B_\nu$ everywhere", r"$S_\nu = B_\nu(T)$, but $I_\nu\neq B_\nu$", r"$S_\nu\neq B_\nu$")
    for k, ax in enumerate(axs):
        ax.set_xlim(0, 4); ax.set_ylim(-0.9, 3.6); ax.axis("off"); ax.set_aspect("equal")
        ax.set_title(titles[k], fontsize=10.5)
        ax.text(2, -0.6, notes[k], ha="center", fontsize=10)
    ax = axs[0]
    ax.add_patch(Rectangle((0.4, 0.2), 3.2, 2.8, fc="#f4845f", ec="k", lw=3))
    for _ in range(9):
        x, y = rng.uniform(0.8, 3.0), rng.uniform(0.5, 2.6); a = rng.uniform(0, 2 * np.pi)
        arrow(ax, (x, y), (x + 0.4 * np.cos(a), y + 0.4 * np.sin(a)), color=C[0], lw=1.1, ms=8)
    ax.text(2, 3.15, "closed and isothermal", ha="center", fontsize=8.5)
    ax = axs[1]
    grad = np.linspace(0, 1, 100)[:, None]
    ax.imshow(grad, extent=(0.4, 3.6, 0.2, 3.0), cmap="YlOrRd", origin="upper", aspect="auto", alpha=0.9)
    ax.plot([0.4, 0.4, 3.6, 3.6], [3.0, 0.2, 0.2, 3.0], color="k", lw=3)
    for x in (0.9, 1.7, 2.5, 3.2):
        photon(ax, (x, 2.6), (x + 0.15, 3.45), C[0], lw=1.2)
    for _ in range(25):
        ax.plot(rng.uniform(0.6, 3.4), rng.uniform(0.4, 2.8), "o", ms=2.5, color="#333")
    ax = axs[2]
    ax.add_patch(Rectangle((1.4, 0.2), 2.4, 2.8, fc="#fdf0c4", ec="k", lw=1.2, ls="--"))
    for _ in range(7):
        ax.plot(rng.uniform(1.6, 3.6), rng.uniform(0.4, 2.8), "o", ms=3, color="#333")
    ax.add_patch(Circle((0.45, 1.6), 0.4, color="#f4a259"))
    for y in (0.9, 1.6, 2.3):
        photon(ax, (0.9, y), (2.0, y), C[1], lw=1.2)
    ax.text(2.6, 3.15, "thin gas lit by a star", ha="center", fontsize=8.5)
    save(fig, "EX4_te_lte_nlte.png")


# ---------------------------------------------------------------- Q2, step 1
def ex5_bookkeeping():
    fig, ax = plt.subplots(figsize=(10, 3.0))
    ax.set_xlim(0, 12); ax.set_ylim(-0.4, 3.6); ax.axis("off")
    ax.add_patch(Rectangle((2.5, 0.9), 7, 1.4, fc="#e8f1fb", ec=C[0], lw=1.5))
    ax.text(2.6, 2.02, "path element $ds$", fontsize=9, color=C[0])
    arrow(ax, (0.3, 1.6), (2.45, 1.6), color="k", lw=3, ms=18); ax.text(0.4, 1.8, r"$I_\nu$ in", fontsize=11)
    arrow(ax, (9.55, 1.6), (11.7, 1.6), color="k", lw=3, ms=18); ax.text(9.8, 1.8, r"$I_\nu + dI_\nu$ out", fontsize=11)
    # losses
    photon(ax, (3.0, 1.35), (3.9, 1.35), C[1]); ax.plot(4.0, 1.35, "o", ms=9, color=C[1])
    ax.text(3.45, 0.55, "absorption\n(photon → heat)", ha="center", fontsize=9, color=C[1])
    photon(ax, (4.8, 1.6), (5.6, 3.3), C[1])
    ax.text(5.75, 3.1, "scattering out", fontsize=9, color=C[1])
    # gains
    ax.plot(7.0, 1.4, marker=(8, 2, 0), ms=14, color=C[2], mew=1.5)
    photon(ax, (7.2, 1.4), (8.2, 1.4), C[2])
    ax.text(7.5, 0.55, "thermal emission", ha="center", fontsize=9, color=C[2])
    photon(ax, (9.1, 3.4), (8.6, 1.8), C[2])
    ax.text(9.3, 2.85, "scattering in\n(from all directions)", fontsize=9, color=C[2])
    ax.text(6, -0.3, r"losses (red)    gains (green)    $\Rightarrow\ \ dI_\nu/d\tau_\nu = S_\nu - I_\nu$",
            ha="center", fontsize=10.5)
    save(fig, "EX5_rte_bookkeeping.png")


# ---------------------------------------------------------------- Q2, step 2
def ex6_kirchhoff():
    fig = plt.figure(figsize=(10, 3.6))
    gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.05], hspace=0.15, wspace=0.25)
    x = np.linspace(-1, 1, 600)
    lines = np.zeros_like(x)
    for x0, s in ((-0.55, 0.025), (-0.1, 0.02), (0.35, 0.03), (0.7, 0.02)):
        lines += 40 * np.exp(-((x - x0) / s) ** 2)
    cont = 1.0 - 0.25 * x   # a smooth continuum
    hot, cool = 1.0, 0.35
    cases = [("hot, opaque body", cont, "continuum"),
             ("thin hot gas, dark sky", hot * (1 - np.exp(-(0.002 + lines * 0.002 * 50))) * cont, "emission lines"),
             ("cool gas before a hot body", cont * np.exp(-(0.01 + lines)) + cool * cont * (1 - np.exp(-(0.01 + lines))),
              "absorption lines")]
    for k, (title, spec, lab) in enumerate(cases):
        ax = fig.add_subplot(gs[0, k]); ax.set_xlim(0, 4); ax.set_ylim(0, 2); ax.axis("off"); ax.set_aspect("equal")
        if k in (0, 2):
            ax.add_patch(Circle((0.8, 1.0), 0.6, color="#e76f51"))
        if k in (1, 2):
            ax.add_patch(Ellipse((2.0, 1.0), 0.9, 1.6, fc="#9ec5e8", ec=C[0], ls="--", alpha=0.8))
        photon(ax, (1.45 if k == 0 else 2.5, 1.0), (3.4, 1.0), C[3])
        eye(ax, 3.65, 1.0, s=0.18)
        ax.set_title(title, fontsize=10)
        ax = fig.add_subplot(gs[1, k])
        ax.plot(x, spec, color="k", lw=1.4)
        ax.set_ylim(0, 1.4); ax.set_xticks([]); ax.set_yticks([])
        ax.set_xlabel(lab, fontsize=10, color=C[1] if k else "k")
    fig.text(0.5, -0.02, r"slab: $I = I_0 e^{-\tau} + S(1-e^{-\tau})$ — lines appear where $\tau_\nu$ is large",
             ha="center", fontsize=10.5)
    save(fig, "EX6_kirchhoff.png")


# ---------------------------------------------------------------- Q2, step 3
def ex7_two_layer():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.0), gridspec_kw={"width_ratios": [1, 1.2]})
    ax = axs[0]
    ax.set_xlim(0, 5); ax.set_ylim(0, 3.2); ax.axis("off")
    ax.add_patch(Rectangle((0.2, 0.2), 3.2, 1.5, fc="#e76f51", ec="k"))
    ax.text(2.3, 0.55, "thick base, 6500 K", ha="center", fontsize=10, color="white")
    ax.add_patch(Rectangle((0.2, 1.7), 3.2, 0.5, fc="#f4d35e", ec="k"))
    ax.text(1.05, 1.92, "thin layer, 4500 K", ha="center", fontsize=9.5)
    photon(ax, (0.9, 0.9), (3.9, 2.75), C[3]); ax.text(0.3, 2.85, "continuum: from the hot base", fontsize=9, color=C[3])
    photon(ax, (2.4, 1.95), (4.0, 2.55), C[0]); ax.text(3.55, 1.5, "line: from the\ncool layer", fontsize=9, color=C[0])
    eye(ax, 4.35, 2.65, s=0.2)
    ax = axs[1]
    xx = np.linspace(-4, 4, 400)
    tau = 0.02 + 2.0 * np.exp(-xx ** 2)
    for bc, col, lab in ((7.551e12 / 3.474e13, C[1], "cooler top: absorption"), (1.6, C[2], "hotter top: emission")):
        I = np.exp(-tau) + bc * (1 - np.exp(-tau))
        Ic = np.exp(-0.02) + bc * (1 - np.exp(-0.02))
        ax.plot(xx, I / Ic, color=col, lw=2.2, label=lab)
    Bc = 7.551e12 / 3.474e13
    ax.axhline(Bc / (np.exp(-0.02) + Bc * (1 - np.exp(-0.02))), color=C[1], ls=":", lw=1)
    ax.annotate("67 % deep", (0, 0.326), (1.4, 0.45), arrowprops=dict(arrowstyle="->"), fontsize=10)
    ax.text(-3.9, 0.12, "deepest possible (78 %)", fontsize=8.5, color=C[1])
    ax.set_xlabel(r"distance from line centre [Doppler widths]"); ax.set_ylabel(r"$I/I_{\rm cont}$")
    ax.set_ylim(0, 1.6); ax.legend(fontsize=9, loc="upper left")
    ax.set_title(r"H$\alpha$ in the two-layer star", fontsize=10.5)
    save(fig, "EX7_two_layer_star.png")


# ---------------------------------------------------------------- Q2, step 4
def ex8_limb_darkening():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.1), gridspec_kw={"width_ratios": [0.8, 1.4]})
    ax = axs[0]
    n = 400
    yy, xx = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    r2 = xx ** 2 + yy ** 2
    mu = np.sqrt(np.clip(1 - r2, 0, 1))
    img = np.where(r2 <= 1, 0.36 + 0.64 * mu, np.nan)
    ax.imshow(img, cmap="afmhot", vmin=0, vmax=1.15, extent=(-1, 1, -1, 1))
    ax.set_xticks([]); ax.set_yticks([]); ax.set_frame_on(False)
    ax.text(0, 0, "centre\n$\\mu = 1$", ha="center", va="center", fontsize=9)
    ax.annotate("limb, $\\mu\\to0$", (0.97, -0.2), (0.55, -1.25), arrowprops=dict(arrowstyle="->"), fontsize=9,
                annotation_clip=False)
    ax.set_title(r"$I(\mu)/I(1) = 0.36 + 0.64\mu$", fontsize=10.5)
    ax = axs[1]
    ax.set_xlim(0, 10); ax.set_ylim(-0.2, 3.6); ax.axis("off")
    grad = np.linspace(0, 1, 100)[:, None]
    ax.imshow(grad, extent=(0, 10, 0, 2.4), cmap="YlOrRd", origin="upper", aspect="auto")
    ax.text(9.9, 2.15, "cool (top)", ha="right", fontsize=9); ax.text(9.9, 0.1, "hot (deep)", ha="right", fontsize=9)
    ax.axhline(2.4, color="k", lw=1)
    # centre: straight down, reaches tau = 1 deep
    arrow(ax, (2.0, 0.8), (2.0, 3.3), color=C[0], lw=2)
    ax.plot(2.0, 0.8, "o", color=C[0], ms=8)
    ax.text(2.25, 0.75, r"$\tau=1$: $T\approx6300$ K", fontsize=9, color=C[0],
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.text(1.0, 3.35, "disk centre", fontsize=9, color=C[0])
    # limb: oblique ray, reaches tau = 1 along the ray only high up
    arrow(ax, (5.0, 1.95), (9.6, 3.2), color=C[1], lw=2)
    ax.plot(5.0, 1.95, "o", color=C[1], ms=8)
    ax.text(4.0, 1.4, r"vertical $\tau\approx\mu$: $T\approx5150$ K", fontsize=9, color=C[1],
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.text(7.6, 3.35, "near the limb", fontsize=9, color=C[1])
    ax.set_title(r"Eddington–Barbier: $I(0,\mu)\approx S(\tau=\mu)$", fontsize=10.5)
    save(fig, "EX8_limb_darkening.png")


if __name__ == "__main__":
    ex1_intensity_flux(); ex2_optical_depth(); ex3_blackbody(); ex4_te_lte_nlte()
    ex5_bookkeeping(); ex6_kirchhoff(); ex7_two_layer(); ex8_limb_darkening()
