# Synthetic demonstration: a San Diego-style configuration

**All counts and probabilities are invented.** This exercise borrows the [manuscript's San Diego County settings](../paper/MANUSCRIPT.md) to demonstrate the arithmetic. It provides no local population estimate.

The reference person is 42 on October 12, 2026. Count other adults aged 25–58 on that date and consider opportunities to meet over the following 12 months. The calculator uses the supplied probabilities directly. It does not infer them from age.

| Age | Eligible (D) | Mutual probability | Chance to meet given mutual openness | Expected receptive (R) | Expected opportunity (O) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 25–34 | 1,000 | 10% | 40% | 100 | 40 |
| 35–44 | 1,200 | 16% | 50% | 192 | 96 |
| 45–54 | 900 | 14% | 45% | 126 | 56.7 |
| 55–58 | 400 | 12% | 35% | 48 | 16.8 |
| **Total** | **3,500** | | | **466** | **209.5** |

The 55–58 group contributes 16.8 even though everyone in it is older than the reference person. The age filter excludes the 700 adults aged 59–65 in [the sample data](../src/stovall.py). Without the filter, the eligible pool would be 4,200.

The **Stovall Coefficient is 209.5**. Dividing by the 3,500 eligible adults and multiplying by 10,000 gives **598.57 per 10,000 eligible adults**. Using 466 as the denominator would answer a different question about opportunity among mutually receptive adults.

## Changing one assumption

In the [Thursday game night scenario](../README.md#what-if-the-shop-adds-a-thursday-game-night), only the 35–44 group's conditional chance of meeting changes. The same 192 mutually receptive adults now contribute 192 × 0.75 = 144 instead of 192 × 0.50 = 96. The eligible and receptive totals stay fixed, while SC increases by 48 to **257.5**.

Each probability covers at least one feasible opportunity over the full year. A regular who attends 52 game nights still counts once.
