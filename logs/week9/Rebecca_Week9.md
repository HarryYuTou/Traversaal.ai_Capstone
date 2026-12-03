# Rebecca — Week 9 Log

## Summary

- Re-scored the Level 1 cohort with the updated scorecard (per-run minimum, `--min-seconds 420`). The result is unchanged: 4 of 6 live attempts accepted (67%), mean quality 4.65 / 5.
- Gave the first human ratings to Level 2 (Seedance) videos: the seven-minute popcorn video (4.20 / 5) and the seven-minute volcano video (4.60 / 5).
- Compared Level 1 and Level 2 on the same scorecard. Level 2 scored higher on visuals but lower on sync, at about 20–40 times the cost per video.
- Prepared slides 17–20 of the final presentation and the illustrations for the cover, section and closing slides.

## Level 1 cohort, re-scored (December 2)

```bash
python -m capstone_script scorecard --runs runs/l1r-0* --ratings ratings.csv --min-seconds 420 --out runs/scorecard-l1r-strict
```

- Success rate (live attempts): 4 of 6 (67%); 80% if the API-credit failure is excluded
- Accepted videos: 4
- Mean human quality score: 4.65 / 5
- Mean length: 7:16 (minimum 7:00)
- Runs lengthened by a content extension: 1
- API cost recorded in the runs: $7.97

| Run | Topic | Length | Extension | Quality | Cost | Verdict |
| --- | --- | ---: | --- | ---: | ---: | --- |
| `l1r-01` | Printing press | 7:29 | not needed | 4.60 | $0.96 | accepted |
| `l1r-02` | Volcanoes | 7:06 | not needed | 4.60 | $1.01 | accepted |
| `l1r-03` | Inflation and savings | 7:14 | not needed | 4.80 | $1.98 | accepted |
| `l1r-04` | Sleep | — | — | — | $0.00 | failed (API credit) |
| `l1r-04b` | Sleep | 7:17 | 6:47 → 7:17 (1 round) | 4.60 | $0.97 | accepted |
| `l1r-05` | Second checkout counter | — | failed | — | $3.06 | failed (extension) |

New findings from the updated report:

- Only `l1r-04b` needed a content extension to reach seven minutes. The other three accepted videos passed on their first narration.
- The failed extension in `l1r-05` stopped the run after planning, review and narration had already cost $3.06, more than any accepted video. Accepted videos cost $1.23 each on average; including failed attempts, the cohort cost about $1.99 per accepted video.
- Two issues from my week-4 log have since been addressed by teammates: maps now draw a real base map (Frank, PR #23), and extension scenes are placed before the recap chapter (Xiangyi, PR #25).

## Level 2 human ratings

Both videos were rated with the Level 1 scorecard by one rater (Rebecca), watching the full video with sound. Neither video has a run folder on my machine, so the ratings are recorded in my local `ratings.csv` rather than in a scorecard report.

| Video | Source | Length | Accuracy | Clarity | Visuals | Audio | Sync | Quality |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Why Does Popcorn Pop | Harry, web studio, Nov 30, 720p | 6:29 (target 7:00) | 5 | 4 | 4 | 5 | 3 | 4.20 |
| How volcanoes form and erupt | Xiangyi, script, Nov 30, 480p, existing narration reused | 7:03 | 5 | 5 | 4 | 5 | 4 | 4.60 |

### Popcorn video

- Images often arrive one line after the narrator: water droplets are narrated at 1:24–1:36 but appear at 1:42; the pot-with-a-lid analogy at 2:36 appears at 2:42; the spaghetti analogy at 3:06 appears at 3:12, when the narration has moved on. Generic shots of a popping pan fill the gaps.
- Odd cutaways at 2:24 (a bottle-shaped kernel) and 6:00 (a kernel opened like a shell).
- Strong shots: kernel cross-sections, steam expanding, and the shell bursting.
- The video ran 6:29 against a seven-minute target, so it would not pass the Level 1 length rule.

### Volcano video

- I checked one frame at the start, middle and end of every narration line (87 lines) and scanned all 12,686 frames for cuts, blank frames and freezes. About three quarters of the lines show what the narrator says.
- Sticky magma is shown as runny lava three times (5:14, 5:48, 6:50), which can confuse the key contrast between gentle and explosive eruptions.
- Visuals arrive late at 1:37 (plates pulling apart), 1:45 (one plate sliding under another), 3:00 (magma pooling in a chamber) and 4:42 (viscosity).
- 3:42: the narration describes a bottle of soda; the image is a clear, empty bottle.
- 5:53–6:02: the lower third of the frame is blank for about 8.5 seconds; 6:04–6:09: stray translucent planes over the mountain.
- This run reused existing narration, so it is not a full live attempt under our rules. I used it only to compare visual quality, on the same topic and audience as `l1r-02`.

### Likely cause of the lag

The shot director receives each scene's narration as a whole, without per-line start and end times (Xiangyi's validation report notes the same limitation). Seedance shots are therefore planned for the scene as a whole and often land a line late. Passing line-level timing to the director is a concrete next step.

## Level 1 vs Level 2

| Measure | Level 1 (four accepted videos) | Level 2 popcorn | Level 2 volcano |
| --- | ---: | ---: | ---: |
| Quality | 4.65 | 4.20 | 4.60 |
| Visuals | 3.5 | 4 | 4 |
| Sync | 5.0 | 3 | 4 |
| Length | 7:06–7:29 | 6:29 | 7:03 |
| Cost per video | about $1.23 | about $51 | about $26 |

Level 2 costs are CNY 331.73 + $1.02 (popcorn, 720p) and CNY 168.81 + $0.35 (volcano, 480p, narration reused), converted at 6.669 CNY per USD on December 2. They are usage-based estimates, not invoices.

Conclusion: Level 2 footage looks more polished, but it shows the narrated idea later, can depict the wrong mechanism, and does not yet guarantee length. At 20–40 times the cost, it fits selected scenes better than whole videos.

## Final presentation

- Slides 17–20: Level 1 results, length calibration, Seedance outputs, and the Level 1 vs Level 2 comparison, with the full speaking script on each slide.
- Illustrations for the cover, Level 1, Level 2, Demo and closing slides.
- Renumbered the page numbers and section labels after slides were added.

## Open items

- A second rater for both the Level 1 cohort and the Level 2 videos.
- A fresh, full seven-minute Level 2 run on a new topic, rated with the same scorecard.
- Add Level 2 runs to the scorecard so their ratings appear in a report rather than only in a local CSV.
- Pass per-line narration timing to the shot director and re-rate sync.
