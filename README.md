# How consistently does an AI interviewer score the same answer?

The original answer scored **34 to 38 out of 100** across five evaluations. Reversing a policy commitment lowered the mean by two points. Two runs of the unchanged answer also differed by two points on average.

![Five evaluations per answer. Every answer received a score of 38 at least once.](scores.svg)

## The experiment

In a group exercise we used one mock interview question about leading research in a physics and chemistry department. We submitted four versions of an answer five times each. This Python analysis revisits the 20 recorded evaluations.

| Answer | Change from the original | Mean | Range | Mean change |
|---|---|---:|---:|---:|
| A | Original answer | 36.6 | 34–38 | — |
| B | Reversed a commitment to transparent resource allocation | 34.6 | 33–38 | −2.0 |
| C | Named physicists and chemists when describing collaboration | 39.0 | 38–41 | +2.4 |
| D | Added a first-year pilot plan with specific roles | 39.6 | 37–43 | +3.0 |

All four versions scored **38** at least once. A single score of 38 would therefore tell us very little about which answer the interviewer saw.

## Where the difference came from

The rubric assigned up to 25 points each for strategy, research income, the Research Excellence Framework (REF), and evidence and feasibility. The pilot plan gained 3.0 points on average over the original. **2.2 of those points** came from evidence and feasibility, which rose from 7.6 to 9.8. Strategy and income each rose by 0.4. The mean REF score stayed at 6.6.

## Checks and limits

- **Repeatability.** For each answer, the script calculates the absolute difference for all ten pairs of runs and averages those differences. The pairs share observations. This measure describes score variation and is not a significance test.
- **Matching records.** C-05 and D-01 have identical scores and feedback in the source report. We cannot tell whether the output repeated or a record was copied. Keeping both preserves the report. Omitting C-05 raises C's mean to 39.25. Separately, omitting D-01 raises D's mean to 40.00.
- **Scope.** Naming the disciplines may have added information. This limits what we can conclude about wording alone. One question and five runs per answer cannot establish general scoring reliability or demographic bias.

## Reproduce the analysis

Use Python 3.9 or later. All dependencies are in the standard library.

```sh
python3 audit.py
python3 -m unittest -v
```

[Trial scores](trials.csv) contain the recorded rubric scores and totals. The script validates the trial IDs, score bounds and totals, regenerates [summary statistics](summary.csv) and the [chart](scores.svg), and prints both sensitivity checks. It does not rerun the interviewer.

The original group report, interview transcripts and screenshots are omitted. The numerical results come from a university group exercise.
