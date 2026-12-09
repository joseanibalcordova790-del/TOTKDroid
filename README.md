

A native port of *The Legend of Zelda: Tears of the Kingdom* (Nintendo Switch, version **1.4.3**) for Android, in
beta. This is **not emulation**: the game's own ARM64 code runs directly on your phone's CPU, the Switch's system
is replaced by the runtime, and its graphics (NVN) are translated to Vulkan.

It is built on the engine of **[LAS 

Formerly **TOTKRecompAndroid**: renamed once the game's code ran natively and the recompiled build left the app
(2026-10-30). The old repository address redirects here; the app keeps its Android id (`com.totkrecompandroid`), so
it updates over an installed copy with its saves.

> [!WARNING]
> **Beta.** On the phone (with the Turnip driver) a new game or a save plays through the prologue, the cave and the
> Great Sky Island; most of the map has not been played yet. With Video > Frame rate 60, a cool POCO F7 Ultra holds 60
> fps in the prologue and 54-57 in the island's woods; over long sessions its heat brings that down to ~45. The plan
> and the state of each phase are in [docs/TOTK-PORT.md](docs/TOTK-PORT.md) (in Portuguese).
> Releases: [Releases](https://github.com/mamcjr/TOTKDroid/releases).

## Supported platform

Android only (arm64, Vulkan). Windows, Linux or macOS may be used as development hosts with the Android SDK/NDK.

## Status

- The app (start screen, settings, touch controls, controllers, mods, Vulkan driver choice) comes from
  BOTWRecompAndroid and builds.
- 1.4.3 runs on Nintendo SDK 20.5.22, the line of BOTW 1.8.2's 20.5.6 (NVN 55): what the engine learned from BOTW 1.8.2
  applies. The game's patches and much of what is known about it come from
  [MacNativeGames](https://github.com/ly05010419/MacNativeGames), which runs this very build natively on Macs and iPhones.
- The game's code runs natively on the 

*The Legend of Zelda* and *Tears of the Kingdom* are trademarks of Nintendo. This project is not affiliated with or
endorsed by Nintendo.
