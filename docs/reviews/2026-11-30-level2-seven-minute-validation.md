# Seven-minute Seedance Fast validation — 2026-11-30

## Result and scope

A real **422.869-second (7:02.869)**, **854 × 480, 30 fps**
MP4 completed with **54 Seedance clips covering every frame**. All 19 visual
scenes use `generated-video`; there are no separate title/chapter cards or
animation fallback. The exact model was `doubao-seedance-2-0-fast-260128`.
Read-only Ark task queries independently confirmed that model and successful
completion for all 54 tasks. This extends the earlier short-run evidence with
one completed long-form generation, composition and recovery experiment.

The topic is volcano formation and eruption for a middle-school audience. The
test **reuses existing real narration and subtitles** from
`runs/validation-volcano-7min-02`: 87 measured spoken lines across 19 scenes.
Claude generated new shot directions, then Ark generated all footage. It does
not repeat fresh topic planning, TTS, browser submission or browser playback.
Existing narration makes this a focused test of long-form Level 2 behavior.

Tested checkout: `1d20de5034706fbb528a54ff25908c6d6d7d95ec`, containing the
separate duration-fix work from [PR #25](https://github.com/HarryYuTou/Traversaal.ai_Capstone/pull/25).
The `capstone_video/`, renderer, rendering bridge and dependency lock at that
checkout are identical to main commit
`812780043c6b15d98d1a0c0d5a79c798c6b6550a`. No production implementation was
changed to obtain this result, and this report does not depend on merging #25.

## Measured technical results

| Check | Observed result |
| --- | --- |
| Final MP4 duration | 422.869 s |
| Measured narration timeline | 422.866667 s; 12,686 frames |
| Container/timeline difference | 2.333 ms |
| Output | 854 × 480, 30 fps; aac audio at 48000 Hz |
| Coverage | 54/54 clips; 19/19 scenes; 100%; 0 gaps, 0 overlaps |
| Normalized media | Every clip independently decoded to its exact planned frame count at 30 fps |
| File integrity | 54/54 normalized clip SHA-256 hashes match the saved manifest |
| Speech/captions | All 87 line IDs, texts, starts and durations unchanged |
| Source provenance | Original scene plan, audio manifest, base timeline, narration WAV, SRT and VTT hashes unchanged |
| Complete MP4 decode | Video and audio decode fully with FFmpeg `-xerror`; successful exit |
| Offline completed-clip reuse | Real `generate_clips` path passed with a provider object that raises on any access; no new attempts |
| Live interruption recovery | 30 completed clips and the active task reused; no additional submission for interrupted shot |

The provider request setting is `480p`; normalized source clips retain their
returned spatial dimensions (recorded per clip in the CSV). The final export is
854 × 480. Frame alignment does not require every source file to be exactly
480 pixels high.

Full decoding detects media corruption; it does not establish that the narrator
is understandable, every rendered caption is readable, or the geology is correct.
The MP4 checksum is recorded in [the result JSON](data/level2-seven-minute/level2-seven-minute-results.json).

## Real interruption and recovery

After shots 001–030 were ready, the local orchestrator was intentionally stopped
while shot 031 was running in Ark. The cloud task was left running. On explicit
resume, all 30 completed files were reused, and shot 031 was polled using the
same saved task ID. Its submission-attempt count stayed at one and it eventually
became ready. The final validator rechecked the task-ID hash and attempt count.
Task IDs themselves are excluded from this evidence.

This tests recovery from an orchestrator interruption after the task ID is saved.
It does not test an ambiguous POST response, provider expiry, a lost manifest or
web ownership enforcement. See [the observation](data/level2-seven-minute/level2-recovery-observation.json).

## Usage, cost and observed latency

| Metric | Observation |
| --- | --- |
| Successful footage requests | 54; 452 requested seconds |
| Saved submission attempts | 55, including one initial model-not-enabled rejection |
| Manifest `submittedSeconds` | 460 s, including the rejected 8-second intent; not billed-duration evidence |
| Returned completion tokens | 4,562,460 |
| Video cost estimate | CNY 168.8110 at CNY 37/million completion tokens |
| Claude shot director estimate | USD 0.3517, separate from video generation |
| Provider elapsed time per successful task | Mean 112.4 s; median 106.5 s; range 92–159 s |
| First accepted task → last completed task | 123.4 minutes; excludes initial setup and final local rendering |

The first POST was rejected with `ModelNotOpen` before a task ID was issued.
After the exact model was enabled and the account allowed paid use, the same
job resumed. There were no failed accepted video tasks and no paid replacement
for the intentional interruption. The original first-pass reference estimate
was CNY 168.14. The usage estimate above uses returned tokens, not requested
seconds; the actual provider invoice controls.
[Official pricing](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh)
is a reference, not a fixed quote or spending cap. Source narration was reused;
its earlier planning/TTS costs are not included in this run's incremental cost.

Provider timestamps run from `2026-11-30T07:59:07+00:00` to
`2026-11-30T10:02:30+00:00`. These measurements include provider queue and
generation time and are not an isolated model-throughput benchmark. The current
orchestrator processes shots serially; safe bounded concurrency is a possible
future performance contribution, with duplicate-submission protection retained.

## What “alignment” means in this experiment

Three different questions require different evidence:

1. **Does footage cover the speech timeline?** Yes at the file/timeline level:
   all 12,686 frames have a generated clip, with no gaps/overlaps. All 87 original
   sentence intervals and source narration/subtitle hashes are preserved.
2. **Which sentences overlap each shot?** The
   [shot-to-narration map](data/level2-seven-minute/level2-shot-narration-map.json)
   records interval intersections in frames. All 54 shots overlap speech and all
   87 sentences are mapped; 35 sentences span a shot boundary. A cut within a
   sentence is a review locator, not automatically an error.
3. **Does the right visible action happen at the exact spoken word?** Not
   quantified here. The current director receives scene-level narration strings
   and shot slots, without explicit per-line start/end timestamps. Preserved
   timing and a relevant prompt cannot prove semantic or word/action alignment.

There is no claimed semantic-match percentage, forced word alignment, caption
OCR score, full human listening pass, or independent scientific-accuracy rating.
A useful next contribution is timestamp-aware shot direction plus a manually
scored set of narrated concepts and visible actions at known times. That would
extend this evidence rather than repeating video generation infrastructure.

## Limited visual inspection

Four raw clip stills were inspected during generation. The observations and
limitations are in [sample notes](data/level2-seven-minute/level2-visual-sample-notes.json).
For example, shot 017 depicts a boundary/hotspot idea with a straight seam in an
ocean-like surface. It is an illustration, not a geographic map, and needs a
human geology review. Shot 007 has a transient blended/double-exposure appearance.
These findings prevent treating successful rendering as a quality acceptance.

![Raw shot 017 sample, not an exact geographic map](media/level2-shot-017.png)

The following stills were extracted from the **final MP4**, including its locally
rendered captions. They are sparse checks of the delivered composition and
cannot establish the motion or quality of every shot.
The [final-frame observations](data/level2-seven-minute/level2-final-frame-notes.json)
record the visible subjects, captions and limits. For example, the 140-second
sample uses particle containers for density. At 418 seconds, one eruption
accompanies a summary of several mechanisms; it does not separately demonstrate
every narrated mechanism or establish exact word/action synchronization.

| Final MP4 sample | Frame |
| --- | --- |
| 10 seconds | ![Final video at 10 seconds](media/level2-final-010s.png) |
| 140 seconds | ![Final video at 140 seconds](media/level2-final-140s.png) |
| 280 seconds | ![Final video at 280 seconds](media/level2-final-280s.png) |
| 418 seconds | ![Final video at 418 seconds](media/level2-final-418s.png) |

## Reproduce the offline verification

The paid run used existing public pipeline functions in this order:
`full_video_timeline` → `plan_clips(full_video=True)` → `generate_clips` →
`integrate_clips` → `render_video`. It used the exact Fast model, 480p, silent
16:9 text-to-video, `watermark: false`, a shared director style, local narration,
captions and enabled background music. The dependency locks were retained.
Python 3.11, the project's pinned CPU Kokoro voice `af_heart`, and the installed
Remotion/FFmpeg toolchain were used; no alternative video model was substituted.

An existing completed run can be verified **without an API key or any model
request**, using the checked-in [validator](data/level2-seven-minute/verify_run.py):

```sh
.venv/bin/python docs/reviews/data/level2-seven-minute/verify_run.py \
  --repo . \
  --run runs/validation-level2-volcano7-480p/output \
  --provenance docs/reviews/data/level2-seven-minute/source-provenance.json \
  --recovery docs/reviews/data/level2-seven-minute/level2-recovery-observation.json \
  --out runs/level2-offline-verification
```

The command requires the original local media and manifests plus installed
Python/renderer dependencies. It is not runnable from the published small
evidence alone. It rewrites the run's local generation manifest through the
cached-reuse path, but cannot access a provider. Run without Python `-O`, because
the verifier uses assertions for its checks. This actual completed run passed
the validator; no new application-wide test-suite result is claimed by this PR.

Small evidence includes [per-clip checks](data/level2-seven-minute/level2-shots.csv),
[sanitized media probe](data/level2-seven-minute/level2-final-probe.json),
[provider metrics](data/level2-seven-minute/level2-task-metrics.json),
[metric summary](data/level2-seven-minute/level2-task-metrics-summary.json),
and [source hashes](data/level2-seven-minute/source-provenance.json).
Large MP4/source clips remain local, outside Git. No API keys, signed media URLs
or raw task IDs are included. One successful topic at 480p does not establish
720p reliability, arbitrary-topic reliability, or final Level 2 human acceptance.
