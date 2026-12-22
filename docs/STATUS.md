# drDRO mainboard — status & resume point

**Current revision:** `hw-v1.5.3` · 2026-12-21 · **reviewed, ready to order.**
The silkscreen, the git tag and the project in `pcb/DRDRO Mainboard V1.5/` carry the
same revision. Netlist: 203 components, 176 nets, schematic and PCB identical.

**This file is the authoritative current status.** Per-subsystem detail lives in the
design docs (index at bottom). The `*_todo.md` files are historical working notes.

## What the board is
5-axis DRO mainboard. STM32F411RET6 (LQFP64) + 5× universal encoder inputs
(differential RS-422 *or* single-ended TTL, no mux, A/B only) + 3× stepper
STEP/DIR/ENA outputs (via ULN2003) + RS-485 + W5500 SPI Ethernet + 6× opto-isolated
inputs + 2× 0–10 V analog outputs + 24V→5V (LMR33630 buck) →3.3V (AMS1117) power.
Fab: JLCPCB.

## Subsystem status — verified against the hw-v1.5.3 netlist
| Subsystem | As built |
|---|---|
| Power: 24V→5V buck | U2 LMR33630ADDAR, U3 10 µH. Input: CN1 → U1 PPTC → D1 SL10100 (reverse polarity), D2 SMBJ26CA TVS. FB = R4+R6 (84k) over R64+R7 (20k + 2k trimmer) → **4.82–5.20 V, set with R7** |
| Power: 5V→3.3V + MCU power | U4 AMS1117; all 5 VDD/VSS pairs wired, VCAP 2.2 µF (C22) |
| MCU pin assignment | U6; encoders on TIM1–5, see `mcu_pinmap.md` |
| Reset + BOOT0 | pull-up R8 / pull-down R11, steering diodes D3/D4, buttons RESET and BOOT |
| Encoder inputs | one AM26LV32EIDR per DB9: **U7=ENC1=J6**, U8=ENC2=J2, U9=ENC3=J3, U10=ENC4=J4, U11=ENC5=J5. 2.2k bias, no termination, spare channels tied off. Index-Z is not wired (descoped) |
| Motor outputs | PC0–3/PC10–12 → U18 ULN2003 → CN6/CN7 |
| RS-485 | U5 SP3485EN, DE on PA11, 680 Ω bias, 120 Ω termination (R12) → CN3 |
| Ethernet | U19 W5500, 25 MHz X2, RJ45 J1; pull-ups R35 (SCSn), R29 (RSTn), R34 (INTn) |
| Digital inputs | IN1–6 on CN4/CN5 → U12–U17 TLP2309 |
| Analog outputs | U20 GP8403 on I²C1 (addr 0x58), 1 µF + SMAJ12A + 47 Ω per output → CN9 |

## Layout — hw-v1.5.3
- 4 layers: top signal + GND pour / inner 1 solid GND / inner 2 3V3 / bottom signal +
  GND pour. A 2-layer version was tried and dropped.
- All SMD parts are on the top side.
- EasyEDA DRC: 0 errors. Exported Gerbers checked independently: no opens or shorts,
  both inner planes intact, non-GND copper ≥ 4.5 mm from the screw-hole centres.
- Relative to the version reviewed just before it, only the silkscreen text changed.

## Order checklist (JLCPCB)
1. Export Gerbers, BOM and placement file **fresh from this revision**. The Ethernet
   block was renumbered, so older BOM/placement files put wrong parts on the board.
2. 4-layer, 1.6 mm, 1 oz outer copper; inner 1 = GND, inner 2 = 3V3.
3. No impedance control, no filled vias — both cost extra and aren't needed.
4. Assembly: deselect CN2 and CN11–CN17 (loose mating plugs, supplied separately).
5. Check part stock and rotations in the JLCPCB preview (not verified in this review).

## Decisions — don't reopen
- **Index-Z:** descoped (2026-07-09); DB9 pin 6 stays free.
- **Surge protection on IN1–6:** rejected (2026-12-21); keep the board cheap.
- **Optos on board 5 V:** OK as designed (2026-07-09).
- **4–20 mA outputs:** dropped (2026-07-10), 0–10 V only.

## FIRMWARE notes
- **SPI NSS**: drive PB12 as **GPIO software CS** (SPI2 SSM=1/SSI=1), *not* HW-NSS —
  W5500 needs SCSn to frame each transaction (VDM mode).
- **Encoders**: ENC5 must use **TIM5 (AF2)**, not TIM2 (PA0/PA1 are both).
- **RS-485**: assert PA11 (DE) before TX, deassert in USART **TC** interrupt
  (F411 has no hardware DEM). USART1 on APB2 → 10Mbps clean.
- **ISO_IN1–6**: enable STM32 internal pull-ups (TLP2309 open-collector outputs).
- **Motor STEP**: no free timer channels (TIM1–5 = encoders) → GPIO/DMA step gen.

## BRING-UP checklist
- [ ] **Set the 5 V rail with R7 before connecting any encoder.**
- [ ] 5V rail correct across 0–2A load; efficiency/thermal at 2A.
- [ ] 3.3V rail; MCU boots; SWD connects.
- [ ] Each encoder counts (differential + single-ended scale).
- [ ] RS-485 loopback at target baud; W5500 link + ping; each motor STEP/DIR.
- [ ] Ethernet: re-run the per-mode test (`-D NET_SELFTEST=1`). The 10BASE-T-only
      limit was measured on 2026-07-31 on an earlier revision; the Ethernet layout has
      been rerouted since.

## Document index
- `STATUS.md` — this file (authoritative current state).
- `mcu_pinmap.md` — full verified STM32F411 pin map + AF audit.
- `power_supply_design.md` — buck + RS-485 detail, decisions, equations, review rounds.
- `encoder_input_design.md` — universal encoder front-end design + rationale.
- `board_review_todo.md` — full-board review findings (historical, July 2026).
- `encoder_input_todo.md` — historical; the encoder front-end is final.
- `power_supply_todo.md` — historical working notes (power stage complete).

## History — July 2026 reviews (superseded)
These describe earlier revisions. Part numbers, via counts and order settings below no
longer apply; use the sections above.

### PCB layout — FINAL pre-order review 2026-07-11 (`Gerber_PCB1_2026-07-11.zip`)
Reviewed from Gerber + drill + flying-probe + `.epru` (no raw-Gerber renderer here;
the `.epro2` `.webp` previews are stale — old mux-era layout, ignored).
- [x] **Layer set complete** for fab: 2 outer + **2 inner copper (Inner1/Inner2)**,
      both masks/silks, **top paste only → all SMD top-side** (no bottom SMD — confirm
      intended), board-outline, 3 drill files, flying-probe. Board **178.05×75.69 mm**.
- [x] **Impedance stackup SET = `JLC04161H-7628`** (JLCPCB 4-layer, 1.6 mm; L1→L2
      = 0.2104 mm 7628 prepreg). **Ethernet diff pairs present at W=0.2 mm** (8 mil) →
      100 Ω differential; TXP/TXN & RXP/RXN run ~10–12 mm U19→magjack J6 on top. GOOD.
- [x] **U20 GP8403 analog + CN9** placed top; EP→GND; nets per netlist. GOOD.
- [x] **U5 SP3485EN SOIC-8** placed (RS485), pinout verified. GOOD.
- [x] **Fab limits OK for JLCPCB**: min via drill **0.305 mm** (≥0.3 std), min trace
      **0.203 mm / 8 mil** (≫3.5 mil min), 1033 vias, standard hole sizes. 2× 3.3 mm
      NPTH mounting holes (a 178 mm board often wants 4 — confirm mechanical intent).
- [ ] 🛒 **ORDER-TIME CHECKLIST (JLCPCB):** (1) **4-layer**, 1.6 mm; (2) **Impedance
      Control = YES**, stackup **JLC04161H-7628**; (3) confirm Inner1(L2) is solid GND,
      unbroken under the U19→J6 pairs; (4) pairs stay top-layer, intra-pair length
      matched (raw pad offset ~2.3–2.7 mm — fine for 100BASE-TX). Project renamed to
      **"V1.5 Final"** (matches silk); still confirm 4-layer at order.
- [x] **Final routing pass re-verified 2026-07-11** (Gerber 01:50, `.epro2` V1.5
      Final): flying-probe connectivity unchanged vs the reviewed design — all parts
      present, no stray muxes, diff pairs intact, stackup + 0.2 mm pairs retained,
      fab limits unchanged. Copper edit was routing polish only. Netlist connectivity
      unaffected (`Netlist_Schematic1_2026-07-10.net` still current for wiring).

### PCB layout — reviewed 2026-07-09 (`Gerber_PCB1_2026-07-09.zip`)
4-layer, 178.3×76.0mm. **Inner1 = solid GND plane (unbroken); Inner2 = full plane
too** (confirm its net). 1106 stitching vias + component holes. Reviewed via
rendered layers.
- [x] **Buck U2 EP → GND**: via-stitched thermal array present under U2, plus dense
      GND stitching. GOOD. (SW→L short: U2/U3 adjacent; HF input cap C3 at U2.)
- [x] Encoder receivers U7–U11 placed AT their DB9s (best differential SI). GOOD.
- [x] W5500: decoupling clustered at U19 AVDD pins, X2+load caps close, EXRES/PMODE
      in place, diff pairs routed together to J6. GOOD.
- [x] MCU: clean 45° fan-out, crystal caps (C17/C21) at U6, VCAP C22 near. GOOD.
- [ ] ~~U5 DFN EP → GND~~ — moot once U5 → SP3485EN SOIC-8 (no exposed pad).
- [ ] 🔍 Confirm **Inner2 plane net**; if it's a 2nd GND, verify 5V/3V3/24V trace
      widths on outer layers carry the current (power traces looked adequately wide).
- [ ] Local 100nF per logic IC (14×100nF on board) — verify per-IC coverage;
      TLP2309 datasheet wants a 0.1µF at each opto's Vcc(6)–GND(4).
- [ ] 🔍 Cap voltage/case: CIN C1/C2 = 1206 10µF (design specified 1210/50V);
      COUT C8/C10/C12/C13 = 22µF **0805** (design specified 1210). Confirm
      CIN ≥50V, COUT ≥16–25V; account for DC-bias derating in the smaller cases.
- [ ] 🔍 Verify diode orientation in schematic: D1 (TVS, shunt→GND), D2 (SL10100
      series→VIN, reverse-polarity), D3/D4 (1N5819WS reset steering).
- [ ] MCU crystal X1 (12pF) load caps vs its CL — verify. (W5500 X2 18pF = OK.)
- [ ] Keep buck hot loop tight; FB trace away from SW/inductor; W5500 diff pairs
      length-matched; RJ45 shield/Bob-Smith (HR911105A likely internal — verify).
