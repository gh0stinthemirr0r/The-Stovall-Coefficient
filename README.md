# The Stovall Coefficient

*By Aaron Stovall, because “Wolowitz” was taken.*

> Of the adults I could realistically meet nearby this year, how many might consider dating me **and vice versa**?

The **Stovall Coefficient (SC)** is a proposed way to estimate the size of that pool. It started with a sitcom joke and a surprisingly good reason to take the comic book store seriously.

**Research status** · The calculator demonstrates the math with invented data. The model awaits empirical validation and peer review.

[Run the example](#run-the-experiment) · [Try your own numbers](#try-your-own-numbers) · [Read the paper](paper/MANUSCRIPT.md)

## Howard did the math. Stuart got the date.

In 1961, astronomer Frank Drake devised the [Drake equation](https://www.seti.org/research/seti-101/drake-equation/) to estimate how many civilizations in the Milky Way might be sending signals we could detect.

In 2009, Howard Wolowitz narrowed the search to Los Angeles.

In [“The Hofstadter Isotope”](https://www.youtube.com/watch?v=udKdtdFE9Bg) (*The Big Bang Theory*, season 2, episode 20), Howard adapts Drake's equation and throws in a factor of his own, the **Wolowitz Coefficient**. He defines it as “neediness times dress size squared” and arrives at a [“conservative” 5,812 potential partners within 40 miles](https://bigbangtrans.wordpress.com/series-2-episode-20-the-hofstadter-isotope/).

It's Anything Can Happen Thursday. The guys skip the bar and head to the comic book store. [Penny goes along, meets Stuart, and agrees to a date.](https://the-big-bang-theory.com/episodeguide/episode/220/The-Hofstadter-Isotope/)

That's where Stovall comes in. **A radius tells you who lives nearby. It can't tell you who walks through the door.**

## How the math works

Pick a place, a time window, and any age range you want to study (18+). Leave yourself out of the count. Everyone else counts once, even if you see them every Wednesday at the comic shop.

| Pool | Question | Synthetic example |
| --- | --- | ---: |
| **D** · Eligible | How many other adults fit the filters? | 3,500 |
| **R** · Mutually receptive | How many are available, have compatible dating goals, and would consider a date with you if you'd consider one too? | 466 |
| **O** · Opportunity | Among those, how many could you realistically meet at least once during the year? | **209.5** |

The last row, **O**, is the Stovall Coefficient. To calculate it, split the eligible adults into groups that don't overlap. For each group $c$, multiply its size $N_c$ by the probability of mutual openness $P_c(M)$, then by the chance of crossing paths *given that mutual openness* $P_c(H \mid M)$. Add up the results.

$$
\mathrm{SC} = O = \sum_c N_c \cdot P_c(M) \cdot P_c(H \mid M)
$$

Suppose **16%** of **1,200** adults aged 35–44 would be mutually receptive. That gives **192**. If half of *those 192* could realistically cross paths with you, that group contributes **96** to SC.

Both people's preferences matter. The model accommodates all genders and orientations. It never infers attraction from an identity label or rules someone out just because they're older than you. **SC counts potential opportunities.** It can't predict who will say yes or establish anyone's consent to contact.

## Run the experiment

You'll need Git and Python 3.10 or newer. The calculator uses only the standard library. Once you've cloned the repository, it runs offline.

```sh
git clone https://github.com/gh0stinthemirr0r/The-Stovall-Coefficient.git
cd The-Stovall-Coefficient
python src/stovall.py --example
python -m unittest discover -s tests -v
```

If your system uses `python3` or `py`, substitute that for `python`. The first Python command runs the [worked example](examples/SYNTHETIC_SAN_DIEGO.md). The second runs the tests.

```text
SYNTHETIC EXAMPLE ONLY - NOT SAN DIEGO DATA
Reference age: 42
Candidate ages at start: 25-58
Time window: 12 months
Eligible adults (D): 3,500
Expected mutually receptive (R): 466.00
Stovall Coefficient (SC = O): 209.50
Opportunities per 10,000 eligible: 598.57
```

**Every count and probability is invented.** The example borrows the manuscript's San Diego County settings. Estimating the actual local dating pool would require [evidence about reciprocal preferences and opportunities to meet](docs/DATA_SOURCES.md).

**Why 209½ people?** Imagine two equally likely versions of the year, one with 209 opportunities and one with 210. The average is 209.5. Everyone gets to keep both halves.

### What if the shop adds a Thursday game night?

Suppose the chance of crossing paths with those 192 mutually receptive adults aged 35–44 rises from 50% to 75%. Hold everything else fixed. That group's contribution goes from 96 to 144, raising SC from **209.5 to 257.5**. Nobody moved to town. Nobody got any hotter. Someone changed the calendar.

<details>
<summary>Try the two scenarios in Python</summary>

```python
from dataclasses import replace
from src.stovall import SYNTHETIC_CELLS, calculate

for chance in (0.50, 0.75):
    cells = [
        replace(cell, p_encounter_given_mutual=chance)
        if cell.cell_id == "synthetic_35_44" else cell
        for cell in SYNTHETIC_CELLS
    ]
    result = calculate(cells, age_filter=(25, 58))
    print(f"{chance:.0%} chance of crossing paths -> SC = {result.encounter_feasible:.1f}")
```

The two probabilities are assumptions for a thought experiment. Measuring the effect of game night would take a study.

</details>

## Try your own numbers

The command line runs the built-in example. To change the inputs, start Python in the repository root and use [`Cell` and `calculate`](src/stovall.py). Here's a fictional town with 200 eligible adults and a six-month window.

```python
from src.stovall import Cell, calculate

town = [
    Cell("group_a", 25, 34, count=120, p_mutual=0.20, p_encounter_given_mutual=0.50),
    Cell("group_b", 35, 44, count=80, p_mutual=0.25, p_encounter_given_mutual=0.40),
]
result = calculate(town, age_filter=(25, 44))
print(result.demographic, result.receptive, result.encounter_feasible)
# 200.0 44.0 20.0
```

The two groups contribute 12 and 8 opportunities. The result counts 20 expected opportunities with distinct people, even if the same two regulars turn up at every event.

| Input | What to supply |
| --- | --- |
| `cell_id` | A unique label for a group. Leave names and contact details out. |
| `age_min`, `age_max` | Inclusive ages in whole years, starting at 18 or older. |
| `count` | The group's nonnegative population count or survey-weighted total. |
| `p_mutual` | The probability of availability, compatible intent, and two-way consideration together. |
| `p_encounter_given_mutual` | Among mutually receptive adults, the probability of at least one realistic opportunity to meet in the chosen window. |

Use probabilities between 0 and 1. Keep the same place and time window across all groups. The calculator takes those assumptions as inputs. Multiplying unrelated survey percentages can give misleading results.

- **Counting people.** The calculator rejects duplicate IDs. Only you can verify that no person appears in two groups.
- **Filtering ages.** Omit `age_filter` to include all supplied adults. For a range such as 30–44, split the 25–34 group using finer age counts first. The calculator won't guess how many are 30–34.
- **Comparing pools.** `result.per_10000_eligible` returns $10{,}000 \times O/D$ for a nonempty pool. An empty pool returns `None` for the rate. Compare scenarios with the same window and eligibility rules.

## For the person who brought a whiteboard

| If you're wondering… | Start here |
| --- | --- |
| What exactly does SC measure? | [Mathematical model](docs/MATHEMATICAL_MODEL.md) · [Glossary](docs/GLOSSARY.md) · [FAQ](docs/FAQ.md) |
| Where would the numbers come from? | [Data sources](docs/DATA_SOURCES.md) · [Data dictionary](docs/DATA_DICTIONARY.md) · [Estimation and uncertainty](docs/ESTIMATION.md) |
| How would we know if it worked? | [Research questions](research/QUESTIONS_AND_HYPOTHESES.md) · [Validation](docs/VALIDATION.md) · [Reproducibility](docs/REPRODUCIBILITY.md) |
| What could go wrong? | [Limitations](research/LIMITATIONS_AND_ROADMAP.md) · [Inclusion and fairness](docs/INCLUSION_AND_FAIRNESS.md) · [Ethics and privacy](docs/ETHICS_AND_PRIVACY.md) |

## Contributing and citing

Found a flaw in the math? [Open an issue](https://github.com/gh0stinthemirr0r/The-Stovall-Coefficient/issues) with the assumptions and a small synthetic example. Read the [contribution guide](CONTRIBUTING.md) before submitting changes. Keep dating profiles and identifiable research data out of issues, examples, and commits.

To cite this work, use [CITATION.cff](CITATION.cff). See the [changelog](CHANGELOG.md) for version history.

© 2026 Aaron Stovall. All rights reserved. See the [license](LICENSE) for terms of use.
