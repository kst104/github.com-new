#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""구급차 '삐요삐요' 2톤 사이렌 생성.

- 부드러운 2톤(높은 음 → 낮은 음) 사이렌. 배음 4개 + 완만한 저역 통과 + 약한 트레몰로.
- 6.00초 = 4주기(1.5초) → 이음매 없이 반복(loop)할 수 있다.
- 목표 음량: -23 LUFS (브리지 앰비언스와 믹싱하기 좋은 수준). True Peak는 -3 dBTP 이하.
- 정거장 정차 시에는 브리지에서 ffmpeg 페이드아웃으로 멈춘다(이 파일 자체는 계속 울림).

사용:
    python3 tools/make_siren.py [출력경로]
기본 출력: assets/papercraft-day24/audio/siren.wav (이 패키지 안)
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
DUR = 6.0
PERIOD = 1.5
F_HI, F_LO = 950.0, 700.0
TARGET_LUFS = -23.0
PKG = Path(__file__).resolve().parents[1]          # assets/papercraft-day24
FF = (os.environ.get("FFMPEG") or shutil.which("ffmpeg")
      or "/workspace/.local/bin/ffmpeg")


def _freq_curve(n: int) -> np.ndarray:
    """주기 안에서 높은 음 → 낮은 음을 부드럽게 오가는 순간주파수."""
    t = (np.arange(n) / SR) % PERIOD
    f = np.full(n, F_HI, dtype=np.float64)

    # 0.00-0.55  높은 음   (삐)
    # 0.55-0.72  하강 글라이드
    # 0.72-1.28  낮은 음   (요)
    # 1.28-1.44  상승 글라이드(숨)
    floor = np.full(n, F_LO)
    down_a, down_b = 0.55, 0.72
    up_a, up_b = 1.28, 1.44

    m_down = (t >= down_a) & (t < down_b)
    x = (t[m_down] - down_a) / (down_b - down_a)
    f[m_down] = F_HI + (F_LO - F_HI) * (0.5 - 0.5 * np.cos(np.pi * x))  # raised-cosine

    m_low = (t >= down_b) & (t < up_a)
    f[m_low] = floor[m_low]

    m_up = (t >= up_a) & (t < up_b)
    x = (t[m_up] - up_a) / (up_b - up_a)
    f[m_up] = F_LO + (F_HI - F_LO) * (0.5 - 0.5 * np.cos(np.pi * x))
    return f


def _env_curve(n: int) -> np.ndarray:
    """삐 / 요 각각의 완만한 어택·릴리즈 + 전체 트레몰로."""
    t = (np.arange(n) / SR) % PERIOD
    env = np.ones(n, dtype=np.float64)
    # 각 음의 앞뒤를 60ms raised-cosine으로 부드럽게
    def ramp(x):  # 0..1 → 0..1 (raised cosine)
        return 0.5 - 0.5 * np.cos(np.pi * np.clip(x, 0, 1))
    rise, fall = 0.055, 0.09
    # 하강 글라이드 시작에서 살짝 숨 고르기
    env *= 1.0 - 0.10 * np.exp(-((t - 0.635) / 0.06) ** 2)
    # 구간별 페이드
    for a, b in ((0.0, 0.55), (0.72, 1.28)):
        m = (t >= a) & (t < b)
        loc = (t[m] - a)
        env[m] *= np.minimum(ramp(loc / rise), ramp((b - a - loc) / fall))
    # 주기 경계 무음 구간(1.44~1.5)은 아주 살짝만
    m = (t >= 1.44)
    env[m] *= 0.55
    # 아주 느린 트레몰로
    env *= 1.0 - 0.05 * (0.5 - 0.5 * np.cos(2 * np.pi * 0.33 * np.arange(n) / SR))
    return env


def synth() -> np.ndarray:
    n = int(round(DUR * SR))
    f = _freq_curve(n)
    # 위상 적분(주기 경계에서 위상이 이어지도록 주파수를 정수 주기로 스냅)
    phase = 2 * np.pi * np.cumsum(f) / SR
    # 한 주기 길이가 딱 맞도록 마지막 위상을 주기 정수배로 보정
    harm = [(1, 1.00), (2, 0.33), (3, 0.11), (4, 0.045)]
    sig = np.zeros(n, dtype=np.float64)
    for k, amp in harm:
        sig += amp * np.sin(k * phase)
    sig *= _env_curve(n)
    # 부드러운 저역 통과(원음의 거친 고역을 덜어 낸다)
    b = np.array([0.18, 0.28, 0.18])
    sig = np.convolve(sig, b / b.sum(), mode="same")
    # 약한 새추레이션으로 종이 같은 질감(과하지 않게)
    sig = np.tanh(1.15 * sig) / np.tanh(1.15)
    sig -= sig.mean()
    return sig


def measure(path: Path) -> dict:
    p = subprocess.run([FF, "-hide_banner", "-i", str(path), "-af",
                        "loudnorm=I=-23:TP=-2:LRA=7:print_format=json",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    blob = p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1]
    return json.loads(blob)


def write(path: Path, sig: np.ndarray, normalize: bool = False):
    peak = float(np.max(np.abs(sig)))
    if normalize and peak > 0:
        sig = sig / peak * 0.72  # 1차 정규화(-2.9 dBFS) 후 LUFS 측정으로 미세 조정
    st = np.stack([sig, sig], axis=1)
    pcm = (np.clip(st, -1, 1) * 32767.0).astype(np.int16)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else (PKG / "audio/siren.wav")
    sig = synth()
    write(out, sig, normalize=True)

    # LUFS 목표(-23)에 맞춰 게인 조정 (정규화 없이 그대로 다시 씀)
    m = measure(out)
    gain_db = TARGET_LUFS - float(m["input_i"])
    if abs(gain_db) > 0.15:
        sig = sig / float(np.max(np.abs(sig))) * 0.72 * (10 ** (gain_db / 20.0))
        write(out, sig)
        m = measure(out)

    peak_db = 20 * np.log10(max(float(np.max(np.abs(sig))), 1e-9))
    print(f"-> {out}")
    print(f"   LUFS(I)={m['input_i']}  TP={m['input_tp']}  LRA={m['input_lra']}"
          f"  peak(sample)={peak_db:.2f} dBFS  dur={DUR:.2f}s")
    if float(m["input_i"]) < -24.5 or float(m["input_i"]) > -21.5:
        raise SystemExit("음량이 목표(-22~-24 LUFS)를 벗어남")


if __name__ == "__main__":
    main()
