# Emu68Info

An AmigaOS 3.x command line tool that prints what a PiStorm / Emu68 machine is made of: the Raspberry Pi under the
emulator (board, revision, memory, clocks, voltage, temperature, power, MAC address...), Emu68 itself (version, JIT,
counters, debug registers, boot arguments, PowerPC) and the emulated Amiga (CPU, FPU, chipset, memory list, expansions, modules).

It is read only: no option writes to the hardware. Writing (JIT settings, LED, clock, resets) is the job of EmuControl.

The Raspberry Pi side is read from the Emu68 DeviceTree (`devicetree.resource`) and from the VideoCore mailbox, reached
through `mailbox.resource` of the Emu68 ROM. It works on the boards Emu68 runs on, including the
Compute Module 5 (Pi 5 family).

## Usage

    Emu68Info HELP
    Emu68Info BOARD
    Emu68Info AMIGA
    Emu68Info TEMPERATURE VOLTAGE

[Emu68Info.help](Emu68Info.help) is the full description, in the manner of the AmigaOS command help files.

`Emu68Info HELP` lists the options. Those marked `($RC)` also return their value as the return code.
With several options, the return code is that of the last one run, in the order of the program and not of the
command line: ask for a `($RC)` value on its own.

The complete output of `Emu68Info HELP`:

    Emu68Info 2.0 (30.12.2026) [GCC 6.5] Philippe CARPENTIER

    HELP               : Get this help
    AMIGA              : Get System Amiga information
    BOARD              : Get RPi    Board information
    BOARDID            : Get RPi    Board identifier ($RC)
    BOARDNAME          : Get RPi    Board Name
    BOARDREVISION      : Get RPi    Board Revision
    BOOTARGS           : Get RPi    Boot-Args
    CHIPID             : Get Amiga  Agnus/Alice ID ($RC)
    CHIPSET            : Get RPi    Chipset
    CLOCKRATE          : Get RPi    ARM clock rate in MHz ($RC)
    CLOCKRATES         : Get RPi    Clock rates
    CMDLINE            : Get RPi    Firmware command line
    COUNTERS           : Get Emu68  Counters information
    CPU                : Get RPi    CPU model
    DEBUG              : Get Emu68  Debug information
    DENISEID           : Get Amiga  Denise/Lisa ID ($RC)
    DETECT             : Get Emu68  Detection ($RC)
    DMA                : Get RPi    DMA information
    EXPANSION          : Get System Expansion list
    GITHASH            : Get Emu68  Git Hash
    IDSTRING           : Get Emu68  IdString
    JIT                : Get Emu68  JIT information
    MACADDRESS         : Get RPi    MAC address
    MACADDRESSES       : Get RPi    Ethernet, Bluetooth and WiFi addresses
    MAJOR              : Get Emu68  Major version (MAJOR.MINOR.PATCH)
    MEMLIST            : Get System Memory list
    MINOR              : Get Emu68  Minor version (MAJOR.MINOR.PATCH)
    MODULES            : Get System Module information
    PATCH              : Get Emu68  Patch version (MAJOR.MINOR.PATCH)
    POWERSTATE         : Get RPi    Power information
    PPC=POWERPC        : Get PowerPC information (calls the PowerPC)
    SERIALNUMBER       : Get RPi    Serial-Number
    TEMPERATURE        : Get RPi    Temperature information
    UPTIME             : Get RPi    UpTime ($RC)
    VARIANT            : Get Emu68  Variant (Host board)
    VERSION            : Get Emu68  Version (MAJOR.MINOR.PATCH)
    VOLTAGE            : Get RPi    Voltage information


## Build

With bebbo's `m68k-amigaos-gcc` 6.5, from WSL:

    make

The result is `build/Emu68Info` (stripped) and `build/Emu68Info.sym` (the same with debug symbols).
`SDK_INC` (default `/mnt/c/Developers/SDK/Include_H`) must hold `SDI_compiler.h`.

With CMake, as the Emu68-tools projects do:

    cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/toolchain.cmake [-DTOOLCHAIN_PATH=~/amiga-gcc]
    cmake --build build

`CMakeLists.txt` can also be added with `add_subdirectory(Emu68Info)` to Emu68-tools or Emu68Contribs, which then
bring their own toolchain. How the Compute Module 5 support works: [docs/CM5.md](docs/CM5.md).
Reference DeviceTree dumps of a CM5, a CM4 and a Pi 4B (serial numbers and MAC addresses zeroed) are in `docs/`.

## Files

| File | What it holds |
|---|---|
| `src/Main.c` | arguments (`ReadArgs`), the dispatch of the options, `HELP` |
| `src/Emu68Info.c` | the options that read the Raspberry Pi and Emu68 |
| `src/MailBox.c` | the messages to the VideoCore, through `mailbox.resource` |
| `src/PowerPC.c` | the PowerPC JIT, through `powerpc.library` |
| `src/Amiga.c` | the options that read the emulated Amiga |
| `src/Board.c` | board detection and the board name from the DeviceTree |
| `src/DeviceTree.c` | helpers over `devicetree.resource` |
| `src/Core.c` | formatting of sizes and frequencies |
| `src/Assembly.a` | `movec` reads of the Emu68 registers, chip identification, the CPU/FPU speed measures |
| `include/` | headers and inline stubs of `devicetree.resource`, `mailbox.resource` and `unicam.resource` |
