# CHANGELOG


## v1.3.3-beta.1 (2026-12-25)

### Performance Improvements

- **motion**: Build with -O2 and trim the motion ISR
  ([`126bfc6`](https://github.com/bartei/drdro-mainboard/commit/126bfc672d8ac0e79137b4249b1a6626ce8cc1af))


## v1.3.2 (2026-12-25)


## v1.3.2-beta.1 (2026-12-25)

### Bug Fixes

- **rs485**: Keep the receiver alive through line errors
  ([`65db2e5`](https://github.com/bartei/drdro-mainboard/commit/65db2e5fd9adaa31016be23c87ba28c34897e11b))


## v1.3.1 (2026-12-25)


## v1.3.1-beta.2 (2026-08-30)

### Bug Fixes

- **net**: Bound the PHY/DHCP hunt and retry W5500 bring-up
  ([`0ea99f9`](https://github.com/bartei/drdro-mainboard/commit/0ea99f9a70b65af13ddbd1cbacb8b60043f299f3))

### Chores

- **software**: Drop the host software and its release plumbing
  ([`a0ed2ae`](https://github.com/bartei/drdro-mainboard/commit/a0ed2aec404bd9c3f33cb8c93806d8fe7f754d90))


## v1.3.1-beta.1 (2026-08-30)

### Bug Fixes

- **net**: Bound the PHY/DHCP hunt and ignore the phantom link on an open port
  ([`5218a90`](https://github.com/bartei/drdro-mainboard/commit/5218a90a84416d2356223a2869c732a850ce0f5f))

- **protocol**: Bound the shared CLI lock so a stalled peer can't wedge serial
  ([`f436e00`](https://github.com/bartei/drdro-mainboard/commit/f436e00d92d59274e681baee44a2d8431489e9d3))

- **rs485**: Serialize bus writers and bound the TC wait
  ([`b01f66f`](https://github.com/bartei/drdro-mainboard/commit/b01f66fbbf9605e8a9189442cd27d871bec3cec2))

### Chores

- **hardware**: Add V1.5 2-layer PCB project and refresh enclosure models
  ([`280721c`](https://github.com/bartei/drdro-mainboard/commit/280721c80b5e7b58008882eb086e497c996172a0))

- **hardware**: Release board revision hw-v1.5.3
  ([`d9a9a55`](https://github.com/bartei/drdro-mainboard/commit/d9a9a55f4d9d47a3db996bc9847c45e9026d89df))

- **hardware**: Remove legacy EasyEDA eprj2 project file
  ([`2312ea2`](https://github.com/bartei/drdro-mainboard/commit/2312ea27dd8aa775532fb6ab960b80b46e263b6a))


## v1.3.0 (2026-08-21)


## v1.3.0-beta.3 (2026-08-20)

### Bug Fixes

- Use ferrite beads with higher stock availability on jlcpcb. fix speed reporting
  ([`5cc9490`](https://github.com/bartei/drdro-mainboard/commit/5cc9490ae9a505446319f95aa2d34cb9a4776cb9))

### Documentation

- **update**: Record beta validation results in the tracker
  ([`e7353cf`](https://github.com/bartei/drdro-mainboard/commit/e7353cf87e7776846d4aa16fd7e5fcab3b6a1de8))


## v1.3.0-beta.2 (2026-08-03)

### Bug Fixes

- **compat**: Treat PEP 440 and git-tag prerelease spellings as equal
  ([`aaab481`](https://github.com/bartei/drdro-mainboard/commit/aaab481e47ece5459d86a49f1bf130876f568bc1))


## v1.3.0-beta.1 (2026-08-03)

### Bug Fixes

- **tests**: Pin the Kivy window provider so headless runs can't exit(102)
  ([`fd5e359`](https://github.com/bartei/drdro-mainboard/commit/fd5e359b433da76ac85da117ceddb181c7004c8f))

- **tests**: Wait for accept() before dropping the mock board connection
  ([`b08640a`](https://github.com/bartei/drdro-mainboard/commit/b08640a26a6422275232b5209a5d4593da788bc6))

### Chores

- **hardware**: Update board project file; remove H723 variant design notes
  ([`4ed6759`](https://github.com/bartei/drdro-mainboard/commit/4ed6759ff717ab47c1a4e2f521bbf1c3715ec5d3))

- **software**: Add drDRO host software — Kivy port with Ethernet transport
  ([`e539b67`](https://github.com/bartei/drdro-mainboard/commit/e539b67091efeb1d515c2a923027dc1f214adbb4))

### Continuous Integration

- **release**: Surface host-test failures as annotations
  ([`8830f8b`](https://github.com/bartei/drdro-mainboard/commit/8830f8b967db2692c5010840cca3e57955a71d82))

### Features

- **update**: Single-version stack releases with one-step updates
  ([`6e24594`](https://github.com/bartei/drdro-mainboard/commit/6e24594c8ff1fcbf513d44d6a5ecc492fefd4e0f))


## v1.2.0 (2026-08-01)

### Features

- **protocol**: Configurable RS-485 baud up to 1 Mbaud (com.baud)
  ([`a6545db`](https://github.com/bartei/drdro-mainboard/commit/a6545dbf303b7801559bfebf5b0e0ef854b683f7))


## v1.1.1 (2026-08-01)

### Bug Fixes

- **boot**: Harden the bootloader-jump path found by RS-485 update testing
  ([`bcfb676`](https://github.com/bartei/drdro-mainboard/commit/bcfb676559fb0302801f65e07faffac5d21c8b49))


## v1.1.0 (2026-08-01)

### Bug Fixes

- **boot**: Survive a hung I2C bus at startup
  ([`73e19b1`](https://github.com/bartei/drdro-mainboard/commit/73e19b1443aecc818b0317f092e7e6ff6a3b056a))

### Features

- **protocol**: Report encoder count as read-only scales.count
  ([`0dc3c82`](https://github.com/bartei/drdro-mainboard/commit/0dc3c824603b56a8e88b144aa905cd6c10366872))


## v1.0.1 (2026-08-01)

### Bug Fixes

- **release**: Regenerate CHANGELOG.md on every release
  ([`ca3e73d`](https://github.com/bartei/drdro-mainboard/commit/ca3e73d9b84efee794b91dc2e629c2db601065ca))


## v1.0.0 (2026-08-01)

- Initial Release
