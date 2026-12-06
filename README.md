# The World in One Day — Saturday 5 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261205)

**Bounty:** https://make.fun/bounty/news-image-20261205

A broadsheet front page summing up Saturday 5 December 2026 world news in one
1024×1024 image: three hero stories (the Russian night attack on Ukraine, the
end of the Reko Diq mine siege in Pakistan, the Fort Hood execution), a numbered
world map, a five-moment UTC timeline, a "By the Numbers" strip, and 32 dated,
sourced stories across Europe, the Middle East, Africa, Asia, the Americas,
technology and sport. Every story is an event that happened or was first
reported on 5 December 2026.

## Date check

Every story in the image is an event of Saturday 5 December 2026, verified
against reporting dated that day. Claims not yet verified are labelled as
claims in the image (the Hormuz tanker claim). No story, number or quote was
invented; figures come from the reporting cited below.

## Stories and sources

| # | Story | Source |
|---|-------|--------|
| 1 | Kyiv hit overnight — 12 killed as Russia fires 123 drones and 25 missiles at Ukraine | Reuters / BBC |
| 2 | A key Dnipro dam at Kharkiv is damaged in the same night attack | Reuters |
| 3 | EU, NATO and Ukraine urge Russia to name a date for peace talks | Reuters |
| 4 | Russia summons UK and French envoys over an alleged Macron–Burnham call transcript | Reuters |
| 5 | Belgium PM De Wever calls coalition negotiations for Monday to avoid collapse | Reuters |
| 6 | Germany's AfD seeks its first state premier, in Saxony-Anhalt | Reuters |
| 7 | France will halve tourist visas for Russians between 2025 and 2027 | Reuters |
| 8 | France deports Swedish climate academic Andreas Malm after overnight detention | Reuters |
| 9 | MI6 chief warns of "potentially catastrophic" AI risks; urges West–China cooperation | Reuters |
| 10 | Fan blockade at Carrington delays Man Utd v Coventry by 95 minutes | Reuters |
| 11 | Inter recover from 3–0 down to draw 4–4 at promoted Frosinone | Reuters |
| 12 | Iran's Revolutionary Guard says five tankers were hit near Hormuz — claim unverified | Reuters / Al Jazeera |
| 13 | US F-16 crashes near the Strait of Hormuz; pilot rescued with a drone boat's help | Reuters / AP |
| 14 | Riyadh announces a military response after a Houthi missile hits a Saudi port pier | Reuters |
| 15 | Heavy rain floods Gaza tent camps; WHO warns meningitis cases are four times higher | Reuters / WHO |
| 16 | Hezbollah leader announces protests over a Lebanon explosives case referral | Reuters |
| 17 | Gambians vote for president; polls close, count under way, results due Sunday | Reuters |
| 18 | Gunmen kill at least 50 in villages in Nigeria's Plateau State | Reuters |
| 19 | Ebola cases pass 12,500 with 6,166 deaths | Africa CDC |
| 20 | South Sudan voter registration closes with 2,862,400 registered (preliminary) | NEC / UNMISS |
| 21 | At least 23 migrants, four of them children, die as a boat sinks off Tunisia | Reuters |
| 22 | Reko Diq siege ends — 8 hostages dead, all 7 gunmen killed; 1,000 staff evacuated | Reuters / AP |
| 23 | Truck fire in a Fujian expressway tunnel kills 26 | Chinese state media |
| 24 | China's Tianwen-2 collects samples from asteroid 2016 HO3 | Reuters / Xinhua |
| 25 | India raises interest rates by 50 basis points | Reuters |
| 26 | Chinese Princeton researcher released from ICE detention after a judge's ruling | SCMP |
| 27 | Chinese immigrant chef dies after a New York subway attack; a 12-year-old is among those charged | AP |
| 28 | Former US national security adviser John Bolton sentenced to six months in prison | Reuters / AP |
| 29 | Trump names UN ambassador Mike Waltz as White House press secretary from 1 January | Reuters |
| 30 | Trump posthumously pardons jazz singer Billie Holiday over a drug conviction | Reuters / AP |
| 31 | Nvidia misses its SEC quarterly filing deadline amid an inquiry involving its CEO | Reuters |
| 32 | Marchand breaks the 400m medley world record; Douglass lowers the 50m freestyle mark twice | Reuters |

## How it was made

`draw.py` draws `entry.png` with Pillow (render-time only, on the builder's
machine). `main.py` (Python 3.13, standard library only) copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR`, resolving the image relative to the script file.
