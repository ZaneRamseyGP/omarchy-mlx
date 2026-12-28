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
    "overlay/mlx/backend/omarchy/fused_chain.cpp": "8a33ebec4033f4eedbc49ca7a7d0200f23f7cbaa7ee65ff40fbea47b37ffd901",
    "overlay/mlx/backend/omarchy/fused_chain.h": "479c3fa180fb3a7724742181482b7911dfc81d5fd260ac59cd308b446c70c33b",
    "overlay/mlx/backend/omarchy/allocator.cpp": "e8ff0f22cb837aa507028e60066b056e5d8117496c098654be9264ff4b4c61b0",
    "overlay/mlx/backend/omarchy/primitives.cpp": "6ea4c673663b547d93575cb2f50bcdb50973ccb994085c418835920ae4dc4a94",
    "overlay/mlx/backend/omarchy/device.h": "5fe037888efa2e2976c8918da04e9312fa6906b942970316546f66ad8f6337a8",
    "overlay/mlx/backend/omarchy/qmm_prefill_select.h": "031bf943ad5365075e0dd90ea39bd81afeff08af4b3f8f15a8aa7df83a98f060",
    "overlay/mlx/backend/omarchy/shaders/qmm_coopmat.comp": "920d3cc7d6f0cbcbb9af3fa430bde229fc68728a50f48af697215a4e4857a951",
    "overlay/mlx/backend/omarchy/shaders/sdpa_decode_native_rope.comp": "d13ab4730022bfa9d8993a049c74f2bd282db4b53f927a0bbb6d57e919044290",
    "overlay/mlx/backend/omarchy/shaders/qmm_vec.comp": "df078f98783e8c72e5ced599c6cca5dd4c82d61e25c525bfb16d39b200d028ed",
}

if __name__ == "__main__":
    stale = [name for name, digest in PINS.items()
             if sha256((ROOT / name).read_bytes()).hexdigest() != digest]
    if stale:
        raise SystemExit("Lean model needs review: " + ", ".join(stale))
    print(f"{len(PINS)} source pins match")
