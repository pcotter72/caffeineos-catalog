# Emu68Meter

![Emu68Meter](Emu68Meter-0.6.png)

A CPU meter for PiStorm / Emu68 on AmigaOS 3.x. It shows the MIPS of the 68k, of the PowerPC and of the ARM cores, the
efficiency of the emulation, a scrolling history, and on the chip the temperature, the core voltage and the ARM clock of the Raspberry Pi.
The figures at the left of the gauges are the real values: the MIPS (or percent) now, and under it the maximum. The status bar is laid out from its texts: the Emu68 version and its date on the left, and packed against the right edge `THROTTLE`/`UNDERVOLT` (only while the firmware says so), the 5 V that reach the board and the lowest it has been (`4.76/4.74`, Pi 5 family only, each red below 4.75 V), the flags IC DC VBR (red = off) and the time since the Pi started.

It is a MUI 3.8 commodity that draws everything itself on a picture compiled into the program. It reads the Emu68 counters
and asks the VideoCore through `mailbox.resource`, and writes nothing to the hardware. It works on the boards Emu68 runs
on, including the Compute Module 5.

It is made to take nothing from the other programs: the process that draws only reads counters. What the VideoCore knows
(temperature, voltages, throttling) is asked by a process of its own, of priority 0, one request a second on every board, never two at once (the temperature every two seconds, the voltages and the throttling every four). The ARM
clock comes from the counters (cycles over the time the core was awake), without a wait. The PPC row lives when Emu68
has its PowerPC JIT (`powerpc.library`, `dtoverlay=emu68,ppc_enable`); a third process reads its counters twice a second.
Without it the row stays dark.

## Requirements

- AmigaOS 3.x with MUI 3.8 and Emu68 (68020 or better)
- `mailbox.resource` (in the ROM of Emu68) for the voltages and the throttling flags; without it they show `?`
- an RTG screen of 15 bits or more

## Usage

Start `Emu68Meter` from a shell or from `WBStartup`. It appears in Exchange; inactive, it reads and draws nothing.
`Del` resets the maxima, `Esc` quits.

Tool types:

| Tool type | Default | |
|---|---|---|
| `CX_POPUP` | 1 | 0 starts hidden |
| `CX_PRIORITY` | 1 | priority of the commodity |
| `DELAY` | | refresh period in 1/20 s; overrides the saved refresh rate |
| `DONOTWAIT` | | Workbench: do not wait for the program to end |
| `DRYRUN` | 0 | 1: invented values, nothing is read from Emu68 |
| `LOG` | | file the program writes its events to |

Menus: *Project* (About, About MUI, Hide, Quit), *Meter* (Reset maxima), *Settings* (Window mode, Refresh rate, MUI,
Snapshot settings).

- Window mode: window with borders (default), backdrop window, borderless window.
- Refresh rate: 10 per second to every 5 seconds (default 4 per second).
- *Snapshot settings* saves the mode and the rate in `ENV:Emu68Meter.prefs` and `ENVARC:Emu68Meter.prefs`, and the window
  position the MUI way.

ARexx port `EMU68METER`: `STATUS`, `MODE n`, `RATE n`, `RESET`, `ABOUT`, `SNAPSHOT`.

## Font

The picture is drawn for a small font. The archive holds `topaz6` (6 x 8 pixels):

1. Copy `Fonts/topaz6.font` and the drawer `Fonts/topaz6` to `FONTS:`.
2. Run `FixFonts`.
3. In the program, *Settings / MUI...*, page *Fonts*, set *Normal* to `topaz6/8` and save.

The program always uses the font of its MUI settings; it forces none.

## Build

With bebbo's `m68k-amigaos-gcc` 6.5, from WSL or Linux:

    make

This gives `build/Emu68Meter` (stripped) and `build/Emu68Meter.sym` (debug symbols). `SDK_INC` must point to a folder
holding `SDI_compiler.h`.

With CMake:

    cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/toolchain.cmake [-DTOOLCHAIN_PATH=~/amiga-gcc]
    cmake --build build

## Licence

Mozilla Public License 2.0: see `LICENSE`.
