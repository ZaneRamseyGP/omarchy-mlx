#!/usr/bin/env python3
"""Stop on source drift. Review the model before updating any digest."""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "mlx.lock": "4715d37c044b8aff5b27ef65f816e82abdfad508147c42f80a94780cbbdf5483",
    "overlay/mlx/backend/omarchy/encoder.cpp": "7517cd2ccf681236fd86590e67081b74c2c9a6ab22d37e01a7cb7ea328922b16",
    "overlay/mlx/backend/omarchy/encoder.h": "dec7e7330857b9ad35b74b500d2a8633f9b44b0d64e537dd9ebe5733c9bec6dd",
    "overlay/mlx/backend/omarchy/dep_tracker.h": "a74d735e1125c836652ce92d36357e4463c32ed81f82a1a17e0264e428ec353d",
    "overlay/mlx/backend/omarchy/fused_chain.cpp": "f601f198280e35d856c8d422b47d6121c826812931782934ee5b83ea7faa5ca0",
    "overlay/mlx/backend/omarchy/fused_chain.h": "479c3fa180fb3a7724742181482b7911dfc81d5fd260ac59cd308b446c70c33b",
    "overlay/mlx/backend/omarchy/allocator.cpp": "e8ff0f22cb837aa507028e60066b056e5d8117496c098654be9264ff4b4c61b0",
    "overlay/mlx/backend/omarchy/primitives.cpp": "d94bbfacfb15c22c0bc4875a59db032cc291a22c5778b1e1b4cb40d354a4d6dd",
    "overlay/mlx/backend/omarchy/device.h": "b0f07d98cd43645b6a06135cd7969ab8aa7b5419f8434a0cc7b5791d1f450ceb",
    "overlay/mlx/backend/omarchy/qmm_prefill_select.h": "b56f677f62dddd4b3351e2975b7a612fadb1fe0b84c13c4b0b9c49bc06af3424",
    "overlay/mlx/backend/omarchy/shaders/qmm_coopmat.comp": "4c4a63d5515a303a8c136ea50bc107445911677e8c74ae9523521871c1741fa6",
    "overlay/mlx/backend/omarchy/shaders/sdpa_decode_native_rope.comp": "d13ab4730022bfa9d8993a049c74f2bd282db4b53f927a0bbb6d57e919044290",
    "overlay/mlx/backend/omarchy/shaders/qmm_vec.comp": "23c268db5b7d5a6c95606bb0fe017710205f26618f987f521abd6adb4f97ed98"
}

if __name__ == "__main__":
    stale = [name for name, digest in PINS.items()
             if sha256((ROOT / name).read_bytes()).hexdigest() != digest]
    if stale:
        raise SystemExit("Lean model needs review: " + ", ".join(stale))
    print(f"{len(PINS)} source pins match")
