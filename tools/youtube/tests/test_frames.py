import shutil
import subprocess

import pytest

from frames import choose_times, detect_scenes, extract_frames, frame_name


def test_choose_times_priority_gap_and_budget():
    times = choose_times([[10, 12, 50], [11, 30], [31, 70, 90]], duration=100, max_frames=4, min_gap=8)
    # 10 and 50 from hardware, 30 from chapters, 70 from scenes; 12/11/31 too close; budget 4.
    assert times == [10, 30, 50, 70]


def test_choose_times_drops_out_of_range():
    assert choose_times([[-1, 5, 200]], duration=100, max_frames=10) == [5]


def test_choose_times_fill_when_nothing_found():
    assert choose_times([[], []], duration=200, max_frames=10, fill_interval=60) == [30, 90, 150]


def test_frame_name():
    assert frame_name(3723.9) == "01-02-03.jpg"


ffmpeg_missing = shutil.which("ffmpeg") is None


@pytest.fixture(scope="module")
def sample_video(tmp_path_factory):
    """A 12 s video: 4 s black, 4 s gray, 4 s white — two hard scene changes."""
    d = tmp_path_factory.mktemp("vid")
    out = d / "sample.mp4"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for color in ("black", "gray", "white"):
        cmd += ["-f", "lavfi", "-i", f"color=c={color}:s=320x240:d=4:r=10"]
    cmd += ["-filter_complex", "[0][1][2]concat=n=3:v=1:a=0", "-pix_fmt", "yuv420p", str(out)]
    subprocess.run(cmd, check=True)
    return out


@pytest.mark.skipif(ffmpeg_missing, reason="ffmpeg not installed")
def test_detect_scenes_on_real_video(sample_video):
    scenes = detect_scenes(sample_video)
    assert len(scenes) == 2
    assert abs(scenes[0] - 4.0) < 0.2 and abs(scenes[1] - 8.0) < 0.2


@pytest.mark.skipif(ffmpeg_missing, reason="ffmpeg not installed")
def test_extract_frames_on_real_video(sample_video, tmp_path):
    written = extract_frames(sample_video, [1.0, 5.5, 9.0], tmp_path / "frames")
    assert [p.name for p in written] == ["00-00-01.jpg", "00-00-05.jpg", "00-00-09.jpg"]
    assert all(p.stat().st_size > 0 for p in written)
