# Real duration-extension validation: volcano explainer

Date: November 29, 2026 (America/Los_Angeles). Code: `b919be8`, PR #25.

The real Level 1 pipeline produced a seven-minute video, and a controlled copy
then exercised the repaired extension placement with real model requests and TTS.
This verifies duration and chapter placement for this case. It is not a claim of
arbitrary-topic reliability, full human acceptance, or word-level semantic sync.

## Runs and provenance

Topic: how volcanoes form and erupt. Audience: middle-school students.
All recorded served models were `claude-opus-5-5`. Narration used pinned Kokoro
on CPU, normal speed 1.0; Remotion rendered 1080p at 30 fps, concurrency 2,
with background music and a separate 720p sharing copy. No Seedance calls.

**Visual representativeness:** the successful run deliberately excludes motion
and process templates after the default animation attempt failed. Its slide/card
appearance is a consequence of that test configuration, not removal or regression
of the team's character animation, sketch staging, lighting or shadow features.
Use it as a duration/chapter regression sample, not a final product showcase or
evidence that the team's PPT-like-video criticism has been resolved. A successful
default animation run still needs separate validation.

| Run | Configuration and result | Estimated API cost |
| --- | --- | ---: |
| `validation-volcano-7min-01` | Default template routing selected motion/comparison/definition. Failed at chapter 2 when output reached 16,000 tokens; no narration or MP4. Failure retained. | $0.9106 |
| `validation-volcano-7min-02` | Explicit existing concept/comparison/definition vocabulary; six chapters, 19 scenes, 87 narration lines. Planning and review completed without manual scene-plan edits. | $0.5256 planning + $0.1460 review |
| `validation-volcano-extension-450` | Controlled copy of the second run; target/minimum raised from 420 to 450 seconds. Existing generation, review, TTS and render code performed the extension. This is not an independent live planning attempt. | $0.3239 extension generation/review |

Total estimated API usage: **$1.9061**. These are repository list-price estimates,
not a provider invoice. There were two live planning attempts, one successful;
this small, differently configured sample does not establish a general success rate.

The first completed run naturally measured 422.866667 seconds, so its 420-second
check passed with no extension. The separate 450-second requirement was needed
to exercise the repair; the baseline was preserved. No silence, repeated footage
or slower speech was added to meet the requirement.

## Extension result

One accepted extension increased the timeline from **422.866667 to 461.433333 s**.
The resulting plan has 21 scenes and 95 narration lines. It reused 83 of the
original 87 audio lines; normal review rewrote four original lines. Original scene
and narration IDs and their relative order were preserved.

The existing final chapter stayed exactly:

```text
chapter-06: Recap: From Melted Rock to Eruption
scene-17 -> scene-18 -> scene-19
```

The preceding chapter now ends:

```text
scene-14 -> scene-15 -> scene-16
-> duration-01-scene-01 (What Makes Magma Sticky?)
-> duration-01-scene-02 (Heat and Silica Set the Thickness)
-> chapter-06 / scene-17
```

Both added scenes are in chapter 5, before all three recap scenes. New material
starts at frame 10,853 (361.766667 s); the second addition starts at frame 11,385
(379.5 s). The recap chapter card begins at frame 12,013 (400.433333 s), followed
by its first scene at frame 12,058 (401.933333 s).

## Quantitative timing checks

| Metric | Original | Extended |
| --- | ---: | ---: |
| Scenes / narration lines | 19 / 87 | 21 / 95 |
| Timeline / picture duration | 422.866667 s | 461.433333 s |
| Actual MP4 container duration | 422.869 s | 461.440 s |
| Container vs timeline error | 2.333 ms | 6.667 ms |
| Video frames | 12,686 | 13,843 |
| Narration lines with matching VTT text | 87/87 | 95/95 |
| Narration intervals contained in their assigned scene | 87/87 | 95/95 |
| Maximum VTT vs timeline boundary error | 0.333 ms | 0.333 ms |
| Mean / maximum frame-rounding padding per line | 12.548 / 25 ms | 12.719 / 25 ms |
| Original WAV vs placed samples in combined narration PCM | Exact, all 87 lines | Exact, all 95 lines |
| Full MP4 audio/video decode with FFmpeg `-xerror` | Passed | Passed |

Both MP4s contain H.264 1920x1080 video at 30 fps and 48 kHz AAC audio.
The duration checks apply to the final encoded files, not only the planned length.

Method: compare each source WAV's actual sample count/rate with its timeline
interval. Padding is `durationInFrames / fps - sampleCount / sampleRate`.
Parse each VTT cue and compare its boundaries and normalized text against the
timeline and manifest. Confirm the interval lies inside its scene. At every
line's scheduled sample offset, compare source PCM with the assembled narration
WAV, sample for sample. Independently probe MP4 streams and decode the full files.
Machine-readable measurements, file hashes and per-line rows are in
[measurements.json](data/volcano-duration/measurements.json),
[baseline CSV](data/volcano-duration/validation-volcano-7min-02-alignment.csv) and
[extension CSV](data/volcano-duration/validation-volcano-extension-450-alignment.csv).

These checks validate authored sentence timing and audio assembly. The 0.333 ms
VTT result is timestamp rounding, not perceptual word accuracy. Rendered captions
have fades/morphs (up to 10 frames for the existing line-change morph), which are
not measured by VTT boundaries. No final-MP4 OCR, forced word alignment, ASR-based
transcript check, or keyword-to-visual-event annotation was performed. AAC encoding
and background music also mean the final audio is not expected to be PCM-identical.

## Rendered-frame review and remaining quality work

Actual encoded frames were inspected at 365, 385 and 408 seconds: the first
added explanation, the second addition, and the recap. At these checkpoints the
chapter labels, content and readable captions match the intended scenes. These
three samples do not establish complete playback/listening or semantic accuracy.

![Added silica explanation, 365 seconds](media/volcano-silica.png)
![Added temperature comparison, 385 seconds](media/volcano-temperature.png)
![Recap after both additions, 408 seconds](media/volcano-recap.png)

The existing model review reported no remaining visual issues after a repair to
the first added scene. It retained four low-severity editorial findings: a
chapter-wrap-up line before the additions, a reused soda analogy, a redundant
thickness summary, and slightly ambiguous wording in the recap. These are model
findings, not independent human ratings. The structural placement is fixed;
perfect narrative flow has not been established. Full human listening, factual
review and keyword/action synchrony remain unverified. This case uses slide-style
templates and cannot demonstrate complex animated-action sync or Level 2 quality.

## Environment and artifact handling

Python 3.11.18, Node 24.22.0, locked project dependencies, Kokoro 0.9.4 and
torch 2.8.0. The long workspace path prevented the bundled phonemizer from
finding its data. Moving the isolated virtual environment to a short temporary
path, with a `.venv` symlink, resolved initialization without source or model changes.
The 23-second built-in real TTS smoke test passed before the live attempts.

Videos, audio, API records and local diagnostics remain in ignored `runs/`
directories and the local deliverables folder. They are not committed. This
report contains no credentials. The evidence update changes documentation and
measurements only; the previously reported 19 duration tests and 428 passing
Python tests (one skipped) apply to the unchanged implementation.
