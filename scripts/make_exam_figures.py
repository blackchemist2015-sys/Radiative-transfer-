"""
Drawings for the proposed exam questions (one per solution step).

    python3 scripts/make_exam_figures.py

Writes figures/EX1_...png to figures/EX7_...png, in the style of make_figures.py.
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
def ex5_mean_free_path():
    fig, ax = plt.subplots(figsize=(10, 2.4))
    ax.set_xlim(0, 12); ax.set_ylim(0, 3); ax.axis("off")
    rng = np.random.default_rng(7)
    for _ in range(70):
        ax.plot(rng.uniform(0.2, 11.8), rng.uniform(0.2, 2.8), "o", ms=3, color="#9aa5b1")
    pts = [(0.6, 1.2), (3.4, 2.2), (5.6, 0.7), (8.5, 1.9), (11.2, 1.0)]
    for p, q in zip(pts[:-1], pts[1:]):
        photon(ax, p, q, C[1], lw=1.4)
    for p in pts[1:-1]:
        ax.plot(*p, "o", ms=9, color=C[0])
    ax.annotate("", (5.6, 0.45), (3.4, 0.45), arrowprops=dict(arrowstyle="<->", color="k"))
    ax.text(4.5, 0.12, r"mean free path $\ell_{\rm ph}=100$ km $=1.0\times10^5$ m", ha="center", fontsize=10)
    ax.text(8.6, 2.5, "interactions with the solar plasma", fontsize=9.5, color=C[0])
    save(fig, "EX5_mean_free_path.png")


# ---------------------------------------------------------------- Q2, step 2
def ex6_random_walk():
    fig, ax = plt.subplots(figsize=(10, 3.3))
    ax.set_xlim(-1.25, 3.6); ax.set_ylim(-1.1, 1.1); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(Circle((0, 0), 1.0, fc="#fde2b8", ec="#e9a03b", lw=2))
    ax.plot(0, 0, "*", ms=14, color=C[1])
    rng = np.random.default_rng(11)
    xy = np.zeros(2); path = [xy.copy()]
    while np.hypot(*xy) < 1.0:
        a = rng.uniform(0, 2 * np.pi); xy = xy + 0.06 * np.array([np.cos(a), np.sin(a)]); path.append(xy.copy())
    path = np.array(path)
    ax.plot(path[:, 0], path[:, 1], color=C[0], lw=0.8)
    arrow(ax, tuple(path[-1]), tuple(path[-1] * 1.25), color=C[0], lw=1.6, ms=10)
    arrow(ax, (0, 0), (0.0, -0.98), color="k", lw=1.2, ms=10)
    ax.text(0.05, -0.55, r"$R_\odot$", fontsize=12)
    ax.text(-0.15, 0.12, "centre", fontsize=9, ha="right")
    ax.text(1.4, 0.55, r"random walk: after $N$ steps of length $\ell$," "\n" r"the net distance is only $\ell\sqrt{N}$",
            fontsize=10.5)
    ax.text(1.4, -0.15, r"$R_\odot = \ell\sqrt{N}\ \Rightarrow\ N = (R_\odot/\ell)^2$" "\n"
            r"$N = (6.96\times10^8/1.0\times10^5)^2 = 4.84\times10^7$", fontsize=10.5, color=C[1])
    save(fig, "EX6_random_walk.png")


# ---------------------------------------------------------------- Q2, step 3
def ex7_escape_time():
    fig, ax = plt.subplots(figsize=(10, 2.6))
    R, c = 6.96e8, 3.00e8
    rows = [("straight flight, $R_\\odot/c$", R / c, C[2]),
            ("random walk, $\\ell = 100$ km (this question)", R ** 2 / (1e5 * c), C[1]),
            ("random walk, $\\ell \\approx 1$ cm (real interior)", R ** 2 / (1e-2 * c), C[5])]
    labels = ["2.3 s", "$1.6\\times10^4$ s $\\approx$ 4.5 h", "$1.6\\times10^{11}$ s $\\approx$ 5000 yr"]
    for k, (name, t, col) in enumerate(rows):
        ax.barh(k, np.log10(t), color=col, height=0.55)
        ax.text(np.log10(t) + 0.15, k, labels[k], va="center", fontsize=10)
    ax.set_yticks(range(3)); ax.set_yticklabels([r[0] for r in rows], fontsize=10)
    ax.invert_yaxis(); ax.set_xlim(0, 14.5)
    ax.set_xlabel(r"$\log_{10}$(time / s)")
    ax.set_title(r"$t = N\ell/c = R_\odot^2/(\ell c)$: a smaller mean free path means a much longer escape",
                 fontsize=10.5)
    save(fig, "EX7_escape_time.png")


if __name__ == "__main__":
    ex1_intensity_flux(); ex2_optical_depth(); ex3_blackbody(); ex4_te_lte_nlte()
    ex5_mean_free_path(); ex6_random_walk(); ex7_escape_time()
