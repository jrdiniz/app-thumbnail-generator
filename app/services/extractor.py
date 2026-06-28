import math
import os
import subprocess


FFMPEG_BIN = os.getenv("FFMPEG_BIN", "ffmpeg")

_MIN_FRAMES = 6


def get_cached_frames(frames_base_dir: str, video_id: str) -> list[str]:
    target_dir = os.path.join(frames_base_dir, video_id)
    if not os.path.isdir(target_dir):
        return []
    frames = sorted(
        os.path.join(target_dir, f)
        for f in os.listdir(target_dir)
        if f.startswith("frame_") and f.endswith(".jpg")
    )
    if frames:
        return [os.path.abspath(f) for f in frames]
    return []


def extract_frames(
    video_path: str,
    frames_base_dir: str,
    video_id: str,
    duration: float,
    frame_interval: int,
    max_frames: int,
) -> list[str]:
    cached = get_cached_frames(frames_base_dir, video_id)
    if cached:
        return cached

    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Vídeo não encontrado: {video_path}")
    if not duration or duration <= 0:
        raise ValueError("Duração do vídeo inválida para extração de frames.")

    output_dir = os.path.join(frames_base_dir, video_id)
    os.makedirs(output_dir, exist_ok=True)

    target_count = max(
        _MIN_FRAMES, min(max_frames, math.ceil(duration / frame_interval))
    )

    frames = []
    for i in range(target_count):
        timestamp = (i + 0.5) * duration / target_count
        out_path = os.path.join(output_dir, f"frame_{i:04d}.jpg")
        ok = _extract_one(video_path, timestamp, out_path)
        if ok and os.path.exists(out_path) and os.path.getsize(out_path) > 0:
            frames.append(os.path.abspath(out_path))

    if not frames:
        raise RuntimeError("Nenhum frame foi extraído do vídeo.")

    frames.sort()
    return frames


def _extract_one(video_path: str, timestamp: float, out_path: str) -> bool:
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-ss",
        f"{timestamp:.3f}",
        "-i",
        video_path,
        "-frames:v",
        "1",
        "-q:v",
        "2",
        out_path,
    ]
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=60, check=False
        )
    except FileNotFoundError:
        raise RuntimeError("ffmpeg não encontrado no PATH do sistema.")
    except subprocess.TimeoutExpired:
        raise RuntimeError("Tempo excedido durante a extração de frames.")
    if result.returncode != 0 and not os.path.exists(out_path):
        return False
    return True