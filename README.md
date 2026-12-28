# Climb the Planet – an arcade climber for the [WiFi Pineapple Pager](https://hak5.org/products/wifi-pineapple-pager)

<p align="center"><img src="docs/logo.png" width="300" alt="Climb the Planet shield: Tac-Pine with Sharky, NUTZ and the Turtle in front of the comms tower"></p>

[![Buy Me a Coffee](https://img.shields.io/badge/Buy_me_a_coffee-support-FFDD00?logo=buymeacoffee&logoColor=black)](https://www.buymeacoffee.com/sect0101)

<p align="center"><img src="docs/hero.gif" width="720" alt="Climb the Planet in motion: the title, a swinging bridge, channel pads, smashing through hazards, the fight with Evil Twin, and the whole crew free"></p>

Evil Twin has jammed the comms tower and locked up the team. Help **Tac-Pine** climb it, beat Evil Twin, and free **Sharky**, the **Turtle** and **NUTZ**. An original game with its own characters, levels, art and sounds. It never touches a radio.

> **Version 1.0.0.** Three stages, a boss fight and an ending. All three stages were played on a real Pager in 0.4.1.

**Written in DuckyScript™ + Bash (and Python standard library) for the WiFi Pineapple Pager. A community payload, not supported or guaranteed by Hak5.** The layout follows the official [hak5/wifipineapplepager-payloads](https://github.com/hak5/wifipineapplepager-payloads) library, so the payload folder can be copied straight to the Pager.

## Payloads

| Payload | Category | Description |
|---|---|---|
| [ClimbThePlanet](library/user/games/ClimbThePlanet) | user / games | Arcade climbing game: swinging bridges, falling packets, surges, deauther drones, channel hopping pads and a boss fight |

## In action

| | |
|:---:|:---:|
| ![Tac-Pine waits for the swinging cable bridge, rides it and jumps off on the other side](docs/bridge.gif)<br>Ride the swinging bridge | ![Tac-Pine jumps from pad to pad while the channel changes from 1 to 6 to 11](docs/channel-hop.gif)<br>Hop with the channels: 1, 6, 11 |
| ![Tac-Pine picks up the shield and smashes through hazards while it lasts](docs/smash.gif)<br>Encrypted! Smash through | ![Tac-Pine dodges shock waves on the roof and hits Evil Twin three times when his guard drops](docs/boss.gif)<br>Evil Twin on the roof |

Recorded on a PC straight from the game, at the game's own speed and ten pictures a second. The test player from `tools` has the buttons.

## Screenshots

Straight from the game, at twice the Pager's 480x222 screen size.

<p align="center"><img src="docs/title.png" width="49%" alt="Title screen with Tac-Pine and the stage choice"> <img src="docs/recon.png" width="49%" alt="Stage 1, Recon: Tac-Pine rides a swinging cable bridge, with TAK THE PLANET painted on the shed"></p>
<p align="center"><img src="docs/play.png" width="49%" alt="Near the top of Stage 1, with Sharky in his cage and Evil Twin above"> <img src="docs/channel-hop.png" width="49%" alt="Stage 2, Channel Hop: pads for channels 1, 6 and 11 and a live noise strip"></p>
<p align="center"><img src="docs/showdown.png" width="49%" alt="Stage 3, Showdown: a red line marks where Evil Twin is aiming"> <img src="docs/boss.png" width="49%" alt="The fight with Evil Twin on the roof, with his guard down"></p>
<p align="center"><img src="docs/clear.png" width="49%" alt="Stage cleared: the Turtle is freed"> <img src="docs/ending.png" width="49%" alt="The ending with the whole crew"></p>

## Quick start

1. Copy the `ClimbThePlanet` folder to `/root/payloads/user/games/` on the Pager.
2. Run **Climb the Planet** from the payload menu.

Full usage and how to beat each stage: [library/user/games/ClimbThePlanet/README.md](library/user/games/ClimbThePlanet/README.md).

## Play on a PC

On Windows with Python 3, run `python play_pc.py` (or double-click `play_pc.bat`). Arrow keys or WASD move, Space jumps, X pauses, + and - resize.

## Repository layout

```
library/
└── user/
    └── games/
        └── ClimbThePlanet/
            ├── payload.sh          # the payload: checks, screen takeover, launch
            ├── README.md           # full usage
            └── game/
                ├── play_pager.py   # Pager screen, buttons and buzzer
                ├── game.py         # screens and drawing
                ├── stage.py        # rules: physics, hazards and scoring
                ├── levels.py       # the stage layouts
                ├── sprites.py      # pixel art, as editable text
                ├── sounds.py       # sound effects and jingles
                ├── gfx.py, font.py # drawing in the Pager's screen format
                └── art/            # title artwork (text)
play_pc.py, play_pc.bat     # Windows version
tools/
├── make_pager_zip.py       # builds the ready-to-copy zip
└── test_stages.py          # a bot that proves every stage can be finished
```

## Legal

WiFi Pineapple and DuckyScript are trademarks of Hak5 LLC. This project is not affiliated with or endorsed by Hak5. The 5x7 bitmap font is from pagerctl by brAinphreAk ([MIT License](library/user/games/ClimbThePlanet/THIRD-PARTY-LICENSES.txt)).

## License

[GPL-3.0](LICENSE)
