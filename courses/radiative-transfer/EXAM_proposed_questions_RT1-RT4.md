# Proposed Exam Questions — Radiative Transfer, Lectures RT1–RT4

> **Proposal:** two structured questions, 25 marks each, about half of a 100-mark paper (50 marks). Question 1 covers Lectures RT1–RT2 (radiation, black bodies, light–matter interaction, TE/LTE/NLTE); Question 2 covers Lectures RT3–RT4 (the transfer equation, line formation, stellar atmospheres). Each part is worth 5 marks; a model answer and a marking guide follow every part.
> **Suggested time:** about 90 minutes for both questions.
> **Constants given to students:** $\sigma = 5.670\times10^{-8}$ W m$^{-2}$ K$^{-4}$, $L_\odot = 3.828\times10^{26}$ W, $R_\odot = 6.957\times10^8$ m, 1 AU $= 1.496\times10^{11}$ m, Wien constant $2.898\times10^{-3}$ m K.

---

## Question 1 — Radiation, black bodies and the state of matter (25 marks)

**1(a)** (5 marks) Define the specific intensity $I_\nu$ and the flux $F_\nu$. Explain why the specific intensity of the Sun does not change with distance in empty space, while its flux falls as $1/r^2$. Using the constants given, find the Sun's surface flux, its effective temperature and the solar constant at the Earth.

::: {custom-style="Answer"}
**Model answer.** The **specific intensity** is the energy carried by light of one frequency, travelling in one direction, per unit area, time, frequency and solid angle: the brightness of a single beam, as measured by one camera pixel. The **flux** is the net energy crossing a surface per unit area and time, adding the intensity from all directions weighted by $\cos\theta$.

When we move away from the Sun, the energy reaching each square metre falls as $1/r^2$, but the Sun's disk also covers a solid angle that falls as $1/r^2$. The brightness per steradian, the intensity, therefore stays the same: the Sun looks smaller, not dimmer per patch.

- Surface flux: $F_\odot = L_\odot/4\pi R_\odot^2 = 6.29\times10^7$ W m$^{-2}$.
- Effective temperature: $T_{\rm eff} = (F_\odot/\sigma)^{1/4} = 5772$ K.
- Solar constant: $F_\oplus = F_\odot\,(R_\odot/{\rm AU})^2 = 1361$ W m$^{-2}$.

**Marking:** definitions 1; explanation of constant intensity 1.5; surface flux 1; $T_{\rm eff}$ 1; solar constant 0.5.
:::

**1(b)** (5 marks) Define the optical depth $\tau_\nu$ and the source function $S_\nu$. Describe what an observer sees through a cloud that is optically thin ($\tau\ll1$) and through one that is optically thick ($\tau\gg1$), and explain why a thick cloud shows its own source function.

::: {custom-style="Answer"}
**Model answer.** The **optical depth** counts photon mean free paths along a path, $d\tau_\nu = \alpha_\nu\,ds$: it is distance measured "in fog units". The **source function** is the ratio of emission to absorption, $S_\nu = j_\nu/\alpha_\nu$: the brightness the gas tends to impose on any beam crossing it.

- **Thin** ($\tau\ll1$): almost all the background light passes through, and the cloud adds only a faint glow $\approx\tau S$, proportional to the amount of gas.
- **Thick** ($\tau\gg1$): the background is blocked (dimmed by $e^{-\tau}$), and we see only the cloud's outer layers.

Along a beam, $dI_\nu/d\tau_\nu = S_\nu - I_\nu$: a beam brighter than $S$ fades, a fainter one brightens. After a few optical depths the beam has "forgotten" where it came from and $I\to S$, which is why a thick cloud shows its own source function.

**Marking:** both definitions 2; thin case 1; thick case 1; reason ($I$ relaxes to $S$) 1.
:::

**1(c)** (5 marks) What is a black body? Explain in words why the Planck spectrum rises and then falls. State Wien's displacement law and the Stefan–Boltzmann law, and use them to find where the Sun's spectrum peaks and how much more power per square metre a star twice as hot emits.

::: {custom-style="Answer"}
**Model answer.** A **black body** absorbs all the radiation that falls on it, so it is also the best possible emitter. Its spectrum, the Planck function $B_\nu(T)$, depends **only on temperature**. The classic example is a closed oven with a small hole.

**Shape:** the number of photon "slots" (modes) grows with frequency, as $\nu^2$, but each photon costs $h\nu$, and the thermal energy $kT$ cannot pay for expensive photons, whose number falls off exponentially. The rise times the fall gives a peak.

- **Wien's law:** $\lambda_{\max}T = 2.898\times10^{-3}$ m K. For the Sun, $\lambda_{\max} = 2.898\times10^{-3}/5772 = 5.0\times10^{-7}$ m $= 500$ nm, in the green–blue.
- **Stefan–Boltzmann law:** $F = \sigma T^4$. Twice as hot means $2^4 = 16$ times more power per square metre.

**Marking:** definition 1; explanation of the shape 1.5; Wien's law and the solar peak 1.5; Stefan–Boltzmann and the factor 16 1.
:::

**1(d)** (5 marks) Describe the three radiative processes of a two-level atom. Explain why stimulated emission is treated as negative absorption, how a maser arises, and why stimulated emission matters for the 21-cm line but hardly at all for H$\alpha$ in the Sun.

::: {custom-style="Answer"}
**Model answer.**

1. **Absorption:** a photon lifts the atom from the lower to the upper level.
2. **Spontaneous emission:** an excited atom decays by itself, emitting a photon in a random direction.
3. **Stimulated emission:** a passing photon makes an excited atom emit an identical twin photon.

Stimulated emission, like absorption, is proportional to the light already present, but it *adds* photons, so it is subtracted from the absorption (**negative absorption**). If more atoms per state are in the upper level than in the lower one (a **population inversion**), the net absorption becomes negative and the beam is amplified: a **maser** (e.g. OH and H$_2$O masers in star-forming regions).

The correction factor is $1 - e^{-h\nu/kT}$. For the 21-cm line at 100 K, $h\nu\ll kT$ and stimulated emission cancels 99.93 % of the absorption. For H$\alpha$ in the Sun, $h\nu\approx3.8\,kT$ and the correction is only 2 %.

**Marking:** three processes 1.5; negative absorption 1; maser and population inversion 1.5; 21 cm versus H$\alpha$ 1.
:::

**1(e)** (5 marks) Define thermodynamic equilibrium (TE), local thermodynamic equilibrium (LTE) and non-LTE (NLTE), giving one astrophysical example of each. Explain why the statement "in LTE, $I_\nu = B_\nu$" is wrong.

::: {custom-style="Answer"}
**Model answer.**

- **TE:** matter and radiation share **one** temperature; every process balances its inverse and $I_\nu = B_\nu(T)$, isotropic, with no net flux. *Example:* the deep interior of the Sun.
- **LTE:** frequent collisions keep the **matter** at the **local** temperature (Maxwell, Boltzmann, Saha), so $S_\nu = B_\nu(T)$ (Kirchhoff's law); the **light** is free to stream and escape. *Example:* the continuum-forming layers of the solar photosphere.
- **NLTE:** collisions are too rare, and the radiation field itself sets the level populations, so $S_\nu\ne B_\nu$. *Example:* the cores of strong lines (Na D, Ca II H & K), chromospheres, nebulae.

The statement is wrong because LTE concerns the matter, not the light. At the surface no light comes in from space, so $I_\nu = 0$ for incoming directions while $B_\nu\ne0$. If $I = B$ held everywhere there would be no net flux, and stars would not shine.

**Marking:** each definition with an example 1 (3 in total); correction of the statement 2.
:::

---

## Question 2 — The transfer equation and stellar atmospheres (25 marks)

**2(a)** (5 marks) Explain how the radiative transfer equation is built by "photon bookkeeping". List the processes that add photons to a beam and those that remove them, write the equation along a ray in terms of $\tau_\nu$ and $S_\nu$, and explain why scattering makes it hard to solve.

::: {custom-style="Answer"}
**Model answer.** Follow one beam: its **change = gains − losses**. In empty space nothing changes.

- **Losses:** true absorption (the photon is destroyed and heats the gas), and scattering *out of* the beam.
- **Gains:** thermal emission by the gas (in LTE, absorption times the Planck function), and scattering *into* the beam from other directions.
- Stimulated emission is booked as negative absorption.

Along a ray:
$$\frac{dI_\nu}{d\tau_\nu} = S_\nu - I_\nu .$$
The intensity relaxes toward the source function over about one optical depth.

Scattering into the beam depends on the light arriving from **all** other directions, so a single ray cannot be solved alone: the equation becomes integro-differential and non-local.

**Marking:** losses 1; gains 1; the equation 1.5; why scattering makes it hard 1.5.
:::

**2(b)** (5 marks) For a uniform slab with constant source function $S$ illuminated by a background intensity $I_0$, the emergent intensity is $I = I_0e^{-\tau} + S(1 - e^{-\tau})$. Explain the meaning of each term, give the thin and thick limits, and use the result to explain Kirchhoff's three laws of spectroscopy.

::: {custom-style="Answer"}
**Model answer.** The first term is the background light dimmed by the whole slab; the second is the slab's own emission, each layer dimmed by the gas in front of it.

- **Thin** ($\tau\ll1$): $I\approx I_0 + \tau(S - I_0)$, a small change proportional to the amount of gas.
- **Thick** ($\tau\gg1$): $I\to S$, and the background is forgotten.

*Kirchhoff's laws:*

1. A hot, opaque body gives a **continuous spectrum**.
2. A thin hot gas on a dark sky ($I_0 = 0$) gives $I\approx\tau_\nu S$, bright only where $\tau_\nu$ is large: **emission lines**.
3. Gas in front of a brighter background ($I_0 > S$) pulls the opaque line frequencies down toward $S$: **absorption lines**.

The real criterion is background versus source function, not "hot versus cold".

**Marking:** meaning of the terms 1; thin and thick limits 1.5; the three laws 2.5.
:::

**2(c)** (5 marks) In the MIT two-layer model of a star, an optically thick base at $T_H = 6500$ K lies under a thin layer at $T_C = 4500$ K. At the wavelength of H$\alpha$, $B_\lambda(6500\ {\rm K}) = 3.474\times10^{13}$ and $B_\lambda(4500\ {\rm K}) = 7.551\times10^{12}$ W m$^{-3}$ sr$^{-1}$. The layer has $\tau = 0.02$ in the continuum and $\tau = 2.02$ at the centre of H$\alpha$. Find the line depth and the deepest the line could ever be. What would change if the upper layer were hotter than the base?

::: {custom-style="Answer"}
**Model answer.** The base supplies $I_0 = B_H$, and the layer has $S = B_C$, so $I = B_He^{-\tau} + B_C(1 - e^{-\tau})$.

- Continuum: $I_c = B_He^{-0.02} + B_C(1 - e^{-0.02}) = 0.9845\,B_H$.
- Line centre: $I_l = B_He^{-2.02} + B_C(1 - e^{-2.02}) = 0.321\,B_H$.
- **Line depth** $= 1 - I_l/I_c = 0.67$.
- As $\tau\to\infty$, $I_l\to B_C$, so the **maximum depth** is $1 - B_C/I_c = 0.78$: a saturated line measures the temperature contrast between the layers.

If the upper layer were **hotter** than the base (a thermal inversion, as in the solar chromosphere), $B_C > B_H$ and the same lines would appear in **emission**.

**Marking:** setting up the formula 1; continuum and line intensities 2; line depth 0.5; maximum depth 0.5; thermal inversion 1.
:::

**2(d)** (5 marks) State the Eddington–Barbier relations and explain limb darkening. The solar limb darkening at 500 nm is $I(\mu)/I(1) = 0.36 + 0.64\mu$, with $I(1) = 4.0\times10^{13}$ W m$^{-3}$ sr$^{-1}$. In LTE, $T = 28\,776\ {\rm K}/\ln\!\big(1 + 3.811\times10^{15}/S\big)$ at this wavelength. Find the temperature at optical depths 0 and 1, and interpret the result.

::: {custom-style="Answer"}
**Model answer.** **Eddington–Barbier:** $I(0,\mu)\approx S(\tau = \mu)$ and $F(0)\approx\pi S(\tau = 2/3)$: we see down to about one optical depth *along the line of sight*.

**Limb darkening:** at disk centre we see down to vertical depth $\tau\approx1$; near the limb the line of sight is oblique and reaches only $\tau\approx\mu$, in higher, cooler layers, so the limb looks darker.

By Eddington–Barbier, $S(\tau) = I(1)(0.36 + 0.64\tau)$:

- $\tau = 0$: $S = 1.44\times10^{13}$, so $T = 28\,776/\ln(1 + 264.7) = 5155$ K.
- $\tau = 1$: $S = 4.0\times10^{13}$, so $T = 28\,776/\ln(1 + 95.3) = 6300$ K.

The temperature rises inward by about 1100 K over one optical depth. This proves from observation that the Sun is not isothermal, and it explains why the solar spectrum shows absorption lines.

**Marking:** Eddington–Barbier relations 1; explanation of limb darkening 1.5; the two temperatures 1.5; interpretation 1.
:::

**2(e)** (5 marks) An isothermal atmosphere has $S = \varepsilon B + (1-\varepsilon)J$, where $\varepsilon$ is the probability that an interaction destroys the photon. Explain why $S$ falls below $B$ near the surface, give the surface value and the thermalization depth for $\varepsilon = 10^{-4}$, and explain why the simple $\Lambda$-iteration method converges so slowly.

::: {custom-style="Answer"}
**Model answer.** Near the surface photons escape into space and none come back, so the mean intensity $J$ is below $B$. Scattering ties $S$ to $J$, so $S < B$ too, even though the temperature is the same everywhere. A photon survives about $1/\varepsilon$ scatterings and wanders about $1/\sqrt\varepsilon$ optical depths, so the surface is "felt" down to the **thermalization depth** $\tau_{\rm th}\sim1/\sqrt\varepsilon$.

For $\varepsilon = 10^{-4}$: $S(0) = \sqrt\varepsilon\,B = 0.01\,B$, and $\tau_{\rm th}\sim100$. An LTE model ($S = B$) would make such a line core 100 times too bright.

**$\Lambda$-iteration** repeatedly computes $J$ from the current $S$ and updates $S$. Each step passes information only about one optical depth and reduces the error only by a factor $(1-\varepsilon)$, so of order $1/\varepsilon$ steps are needed. The changes per step are tiny, so it can look converged while still being wrong. Modern codes use direct solutions or accelerated $\Lambda$-iteration (ALI).

**Marking:** why $S < B$ 1.5; thermalization depth 1; numbers for $\varepsilon = 10^{-4}$ 1; why $\Lambda$-iteration is slow 1.5.
:::
