# Proposed Exam Questions — Radiative Transfer, Lectures RT1–RT4

## Question 1 (25 marks)

Explain how radiation is described and how it interacts with matter: intensity and flux, optical depth and source function, the black body (apply Wien's and Stefan–Boltzmann's laws to the Sun), and the difference between TE, LTE and non-LTE.

::: {custom-style="Answer"}
**Solution**

1. **Intensity and flux [6].** The specific intensity $I_\nu$ is the brightness of one beam: energy per unit area, time, frequency and solid angle. The flux is the net energy crossing a surface from all directions, $F_\nu = \oint I_\nu\cos\theta\,d\Omega$. With distance the flux falls as $1/r^2$, but so does the solid angle of the source, so the intensity is constant in empty space: $dI_\nu/ds = 0$.

   ![](../../figures/EX1_intensity_flux.png){width=95%}

2. **Optical depth and source function [6].** The optical depth counts mean free paths, $d\tau_\nu = \alpha_\nu\,ds$: a thin medium ($\tau\ll1$) lets the background through, a thick one ($\tau\gg1$) hides it. The source function $S_\nu = j_\nu/\alpha_\nu$ is the brightness the gas imposes on a beam, because $dI_\nu/d\tau_\nu = S_\nu - I_\nu$; a thick medium shows its own source function, $I_\nu\to S_\nu$.

   ![](../../figures/EX2_optical_depth.png){width=95%}

3. **The black body and the Sun [7].** A black body absorbs everything, and its spectrum, the Planck function $B_\nu(T)$, depends only on temperature. For the Sun, $\lambda_{\max} = 2.90\times10^{-3}/5772 = 500$ nm and $F = \sigma T^4 = 6.3\times10^7$ W m$^{-2}$; a star twice as hot emits $2^4 = 16$ times more power per square metre.

   ![](../../figures/EX3_blackbody.png){width=95%}

4. **TE, LTE and non-LTE [6].** **TE:** matter and light share one temperature, $I_\nu = B_\nu$ (the solar core). **LTE:** collisions keep only the matter at the local temperature, so $S_\nu = B_\nu(T)$, but the escaping light has $I_\nu\ne B_\nu$ (the solar photosphere). **Non-LTE:** the radiation sets the level populations, $S_\nu\ne B_\nu$ (strong line cores, nebulae).

   ![](../../figures/EX4_te_lte_nlte.png){width=95%}

:::

---

## Question 2 (25 marks)

**Photon diffusion time inside the Sun.** Energy is generated at the centre of the Sun by reactions in which hydrogen nuclei fuse to form helium. Calculate the time it takes for a photon created at the centre of the Sun to make its way to the photosphere and escape into space. Assume that the average mean free path of a photon everywhere in the Sun is the same as the mean free path in the photosphere, $\ell_{\rm ph} = 100$ km. Take $R_\odot = 6.96\times10^8$ m and $c = 3.00\times10^8$ m s$^{-1}$.

1. What is the mean free path for a photon in the photosphere?
2. How many steps would it take for a photon to move from the centre of the Sun to its outer layers?
3. How much time would the journey require?

::: {custom-style="Answer"}
**Solution**

A photon travels through the Sun in a **random walk**: it is absorbed and re-emitted (or scattered) in a random direction again and again. After $N$ steps of length $\ell$ its net displacement is only $\ell\sqrt N$, while the total path it has travelled is $N\ell$.

1. **Mean free path [5].** The mean free path is the average distance a photon travels between interactions with the solar plasma: $\ell_{\rm ph} = 100\ {\rm km} = 1.0\times10^5$ m.

   ![](../../figures/EX5_mean_free_path.png){width=95%}

2. **Number of steps [10].** To escape, the net displacement must equal the solar radius: $R_\odot = \ell_{\rm ph}\sqrt N$, so $N = (R_\odot/\ell_{\rm ph})^2 = (6.96\times10^8/1.0\times10^5)^2 = (6.96\times10^3)^2 = 4.84\times10^7$ steps.

   ![](../../figures/EX6_random_walk.png){width=95%}

3. **Travel time [10].** The photon travels the total path $N\ell_{\rm ph}$ at speed $c$: $t = N\ell_{\rm ph}/c = (4.84\times10^7)(1.0\times10^5/3.00\times10^8) = (4.84\times10^7)(3.33\times10^{-4}) = 1.61\times10^4$ s $\approx$ **4.5 hours**, compared with only $R_\odot/c = 2.3$ s for a straight flight. *Comment:* deep inside the Sun the gas is far denser and the mean free path is about 1 cm, not 100 km; since $t = R_\odot^2/(\ell c)$, the real escape time is thousands of years.

   ![](../../figures/EX7_escape_time.png){width=95%}
:::
