#!/usr/bin/env python3
"""
Signaler — broen mellom padden og daemonen.

Padden vet ingenting om hvilken app du bruker; den sender bare tastetrykk. Så vi
binder hver fysisk tast/knott til et *signal*: en kombinasjon ingenting annet bruker.
Daemonen fanger signalet og bestemmer hva som faktisk skal skje.

macOS har virtuelle tastekoder kun for F13–F20 (åtte). Vi trenger 24 signaler
(12 taster + 4 knotter × 3), så vi bruker tre modifikatornivåer:

    nivå 0:  ctrl+alt + F13–F20        (8)
    nivå 1:  ctrl+shift + F13–F20      (8)
    nivå 2:  ctrl+alt+shift + F13–F20  (8)

MERK — bruk aldri F13–F20 uten modifikatorer. Karabiner, SupaKey og TellyKeys
remapper Caps Lock til F18 med hidutil, så et bart F18 er noen andres Caps Lock.
Daemonen vår ligger foran deres i tap-kjeden og svelger keyDown, og da ser de
bare keyUp: Caps Lock blir helt død. Målt 18.08.2026 med research/sniff_tap.py.

MERK — ikke bruk «hyper» (cmd+ctrl+shift+alt) heller. Samme verktøy bruker den
stakken til Caps Lock, og da slår Caps Lock seg av og på hver gang du rører
padden. ctrl+alt+shift er nærme, men uten cmd, og kolliderer ikke.
"""
import device

FKEYS = [f"f{i}" for i in range(13, 21)]           # F13–F20
TIERS = ["ctrl+alt+", "ctrl+shift+", "ctrl+alt+shift+"]

# Alle mål i fysisk rekkefølge: 12 taster, så knottene
TARGETS = [f"key{n}" for n in range(5, 17)] + \
          [f"knob{n}.{a}" for n in (1, 2, 3, 4) for a in ("left", "press", "right")]

SIGNALS = {t: TIERS[i // 8] + FKEYS[i % 8] for i, t in enumerate(TARGETS)}
BY_SIGNAL = {v: k for k, v in SIGNALS.items()}

assert len(SIGNALS) == 24 and len(BY_SIGNAL) == 24, "signalene må være unike"


def spec_for(target: str) -> str:
    """Bindingen som skal flashes til padden for et gitt mål."""
    return SIGNALS[target]


def key_id_for(target: str) -> int:
    return device.resolve(target)


if __name__ == "__main__":
    for t in TARGETS:
        print(f"{t:16s}  id {key_id_for(t):2d}   ->  {SIGNALS[t]}")
