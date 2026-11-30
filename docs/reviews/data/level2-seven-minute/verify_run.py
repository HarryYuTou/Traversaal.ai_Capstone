"""Offline verification of an existing full-video run; never submits model work.

Run from a repository checkout with its Python/renderer dependencies installed:
  .venv/bin/python verify_run.py --repo . --run runs/JOB/output --out evidence
Optional provenance/recovery JSON files enable the additional recorded checks.
The run must already be complete. Cached reuse rewrites only its local manifest.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--provenance', type=Path)
    parser.add_argument('--recovery', type=Path)
    args = parser.parse_args()
    root, run = args.repo.resolve(), args.run.resolve()
    sys.path.insert(0, str(root))
    from capstone_video import MODEL_ID
    from capstone_video.composition import require_full_coverage
    from capstone_video.pipeline import file_digest, generate_clips

    def load(name):
        return json.loads((run / name).read_text())

    timeline, base, plan, manifest = map(load, (
        'video/timeline.json', 'video/timeline.base.json',
        'video-plan.json', 'video-generation.json'))
    assert manifest['status'] == 'completed', 'Generation must finish first.'
    assert manifest['model'] == plan['model'] == MODEL_ID
    assert all(s['template'] == 'generated-video' for s in timeline['scenes'])
    assert timeline['visualMode'] == 'seedance-full'
    assert not timeline['chapters'] and timeline['titleFrames'] == 0
    require_full_coverage(timeline, plan)
    assert len(manifest['shots']) == len(plan['shots'])
    assert timeline['durationInFrames'] == base['durationInFrames']

    def lines(value):
        return [(line['id'], line['text'], line['from'], line['durationInFrames'])
                for scene in value['scenes'] for line in scene['lines']]

    assert lines(timeline) == lines(base), 'Original sentence timing changed.'
    provenance_checked = False
    if args.provenance:
        provenance = json.loads(args.provenance.read_text())
        for name, checksum in provenance['files'].items():
            path = run / ('video/timeline.base.json' if name == 'video/timeline.json' else name)
            assert file_digest(path) == checksum, 'Source changed: ' + name
        provenance_checked = True

    cli = root / 'renderer/node_modules/@remotion/cli/remotion-cli.js'

    def media(command, *options):
        return subprocess.run(['node', str(cli), command, *map(str, options)],
                              cwd=root, capture_output=True, text=True, check=True)

    rows = []
    for shot in plan['shots']:
        record = manifest['shots'][shot['id']]
        asset = run / 'video' / record['path']
        assert record['state'] == 'ready'
        assert record['path'] == f"generated/{shot['id']}.mp4"
        assert file_digest(asset) == record['media']['sha256']
        stream = json.loads(media('ffprobe', '-v', 'error', '-select_streams', 'v:0',
            '-count_frames', '-show_entries',
            'stream=nb_read_frames,r_frame_rate,width,height', '-of', 'json', asset).stdout)['streams'][0]
        assert int(stream['nb_read_frames']) == shot['durationInFrames']
        assert stream['r_frame_rate'] == '30/1'
        rows.append({'shotId': shot['id'], 'sceneId': shot['sceneId'],
            'offsetFrames': shot['offsetFrames'], 'durationInFrames': shot['durationInFrames'],
            'actualDecodedFrames': int(stream['nb_read_frames']),
            'normalizedWidth': stream['width'], 'normalizedHeight': stream['height'],
            'requestedSeconds': shot['requestSeconds'],
            'verifiedSha256': record['media']['sha256'],
            'sourceBytes': (run/'video/generated'/f"{shot['id']}-source.mp4").stat().st_size})

    class NoNetworkProvider:
        def __getattr__(self, name):
            raise AssertionError('Unexpected provider access: ' + name)

    attempts_before = [r['attempts'] for r in manifest['shots'].values()]
    reused = generate_clips(run, plan, NoNetworkProvider())
    assert reused['status'] == 'completed'
    assert attempts_before == [r['attempts'] for r in reused['shots'].values()]
    video = run / 'video.mp4'
    probe_text = media('ffprobe', '-v', 'error', '-show_streams', '-show_format',
                       '-of', 'json', video).stdout
    probe = json.loads(probe_text)
    duration = float(probe['format']['duration'])
    v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
    a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
    assert abs(duration - timeline['durationSeconds']) <= .2
    expected_size = {'480p': (854, 480), '720p': (1280, 720)}[plan['resolution']]
    assert (v['width'], v['height']) == expected_size and v['r_frame_rate'] == '30/1'
    assert int(v['nb_frames']) == timeline['durationInFrames']
    media('ffmpeg', '-v', 'error', '-xerror', '-i', video,
          '-c:v', 'rawvideo', '-c:a', 'pcm_s16le', '-f', 'null', '-')
    summary = {'status': 'technical-checks-passed', 'model': MODEL_ID,
        'resolution': plan['resolution'], 'durationSeconds': duration,
        'timelineSeconds': timeline['durationSeconds'],
        'mp4TimelineErrorMs': abs(duration-timeline['durationSeconds'])*1000,
        'videoFrames': int(v['nb_frames']), 'width': v['width'], 'height': v['height'],
        'fps': v['r_frame_rate'], 'audioCodec': a['codec_name'],
        'audioSampleRate': a['sample_rate'], 'shotCount': len(rows),
        'sceneCount': len(timeline['scenes']), 'coveragePercent': 100, 'gaps': 0, 'overlaps': 0,
        'allClipHashesVerified': True, 'completedClipReuseWithoutNetwork': 'passed',
        'allNormalizedClipFrameCountsVerified': True, 'sentenceCount': len(lines(timeline)),
        'sentenceTimelinePreserved': True, 'fullAudioVideoDecode': 'passed',
        'sourceProvenanceHashesVerified': provenance_checked,
        'requestedSeconds': plan['requestedSeconds'],
        'submittedSeconds': manifest['submittedSeconds'],
        'estimatedVideoCostCny': manifest.get('estimatedCostCny'),
        'claudeDirectorEstimatedUsd': load('video-planning.json')['estimatedCostUsd'],
        'finalVideoSha256': file_digest(video),
        'provenance': 'Existing real narration reused; not a fresh script or browser acceptance run.',
        'unverified': ['full human playback/listening', 'word-level semantic/action alignment',
                       'arbitrary-topic reliability']}
    if args.recovery:
        recovery = json.loads(args.recovery.read_text())
        record = manifest['shots'][recovery['activeShotId']]
        assert record['state'] == 'ready'
        assert len(record['attempts']) == recovery['activeAttemptsBefore']
        task_hash = hashlib.sha256(record['attempts'][-1]['taskId'].encode()).hexdigest()
        assert task_hash == recovery['taskIdSha256Before'] == recovery['taskIdSha256After']
        assert recovery['sameCloudTaskReused'] and recovery['completedClipsStillReady']
        summary['realInterruptionRecovery'] = {
            'completedClipsReused': len(recovery['readyShotIdsBefore']),
            'interruptedShot': recovery['activeShotId'], 'sameCloudTaskReused': True,
            'additionalSubmissionsForInterruptedShot': 0, 'interruptedShotEventuallyReady': True}
    summary['postAttempts'] = sum(len(r['attempts']) for r in manifest['shots'].values())
    summary['successfulTasks'] = sum(a.get('status') == 'succeeded'
        for r in manifest['shots'].values() for a in r['attempts'])
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out/'level2-seven-minute-results.json').write_text(json.dumps(summary, indent=2)+'\n')
    (args.out/'level2-final-probe.json').write_text(probe_text)
    with (args.out/'level2-shots.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
