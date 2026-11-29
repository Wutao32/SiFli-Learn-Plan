# Getting Started

# Getting Started




## Entry points

- `src/etc/data/app/com.application.lyra.demo/app.js`

- `src/etc/data/app/com.calculator.vela/app.js`




## From the documentation

Quoted verbatim from the repository's own install and usage documents.

### Installing sftool (`README.md:118-142`)

### Installing sftool

`sftool` is an open-source serial flashing tool for SiFli SoCs (SF32LB52 /
SF32LB56 / SF32LB58). Choose one of two installation methods:

**Option 1: Prebuilt binary** (recommended, no build toolchain required)

Download the `sftool-v{version}-{target}.tar.xz` matching your system
architecture from [GitHub Releases](https://github.com/OpenSiFli/sftool/releases),
extract and place `sftool` in your `PATH`:

```bash
# Example: x86_64 Linux
curl -L -o /tmp/sftool.tar.xz \
  https://github.com/OpenSiFli/sftool/releases/download/0.2.5/sftool-0.2.5-x86_64-unknown-linux-gnu.tar.xz
tar xf /tmp/sftool.tar.xz -C /tmp && sudo mv /tmp/sftool /usr/local/bin/
sftool --version    # verify installation
```

**Option 2: Cargo build**

```bash
cargo install sftool
```

### Toolchain Version Requirements (`README.md:87-105`)

### Toolchain Version Requirements

| Tool | Minimum Version |
|------|----------------|
| arm-none-eabi-gcc | 10.3 |
| cmake | 3.22 |
| ninja | 1.10 |
| python3 | 3.10 |

```bash
cmake -B cmake_out/lckfb_huangshan_pi -S "$PWD/nuttx" -GNinja \
  -DBOARD_CONFIG=../vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh \
  -DEXTRA_FLAGS="-Wno-cpp -Wno-deprecated-declarations"
cmake --build cmake_out/lckfb_huangshan_pi
```

The build produces `cmake_out/lckfb_huangshan_pi/nuttx.bin` (~1.5 MB), to
be flashed to the on-package NOR at offset `0x12010000`.

Next: **How It Works**

---

*Built from the code's structure. It states what is there, not why it is that
way. The explanatory prose is a separate, model-written layer.*
