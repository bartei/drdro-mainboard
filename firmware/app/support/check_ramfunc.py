#
# PlatformIO extra script: guard the motion ISR's SRAM-alias execution.
#
# main.c (MotionIsrFastFetch) runs TIM1_BRK_TIM9_IRQHandler -> SynchroRefreshTimerIsr
# through the Code-region alias of SRAM, at an address 0x2000_0000 lower than the
# one they were linked at. That is only correct while every branch on that path
# stays inside those two functions: a PC-relative call to anything else (a flash
# function, a libgcc helper) would land 0x2000_0000 short of its target. This
# fails the build if one appears.
#
import re
import subprocess

Import("env")

ISR_PATH = ("TIM1_BRK_TIM9_IRQHandler", "SynchroRefreshTimerIsr")


def check(target, source, env):
    elf = str(target[0])
    nm = env.subst("$NM") or "arm-none-eabi-nm"
    objdump = env.subst("$OBJDUMP") or "arm-none-eabi-objdump"
    ranges = {}
    for line in subprocess.check_output([nm, "-S", elf], text=True).splitlines():
        parts = line.split()
        if len(parts) == 4 and parts[3] in ISR_PATH:
            start, size = int(parts[0], 16), int(parts[1], 16)
            ranges[parts[3]] = (start, start + size)
    missing = [f for f in ISR_PATH if f not in ranges]
    if missing:
        raise SystemExit("check_ramfunc: symbol(s) not found: %s" % ", ".join(missing))
    for name, (lo, hi) in ranges.items():
        if not (0x20000000 <= lo < 0x20020000):
            raise SystemExit("check_ramfunc: %s is not in SRAM (0x%08x): keep it RAM_FUNC" % (name, lo))

    bad = []
    for name in ISR_PATH:
        lo, hi = ranges[name]
        out = subprocess.check_output([objdump, "-d", "--no-show-raw-insn",
                                       "--start-address=0x%x" % lo,
                                       "--stop-address=0x%x" % hi, elf], text=True)
        for line in out.splitlines():
            m = re.match(r"^\s*([0-9a-f]+):\s+(\S+)\s+(.*)$", line)
            if not m:
                continue
            insn, ops = m.group(2).lower(), m.group(3)
            if insn.startswith("blx") or (insn.startswith("bx") and "lr" not in ops):
                bad.append("%s: %s %s (register branch)" % (name, insn, ops.strip()))
                continue
            if not (insn.startswith("b") or insn.startswith("cb")):
                continue
            t = re.search(r"\b([0-9a-f]{8})\s+<", ops)
            if not t:
                continue
            dest = int(t.group(1), 16)
            if not any(lo <= dest < hi for lo, hi in ranges.values()):
                bad.append("%s: %s %s" % (name, insn, ops.strip()))
    if bad:
        raise SystemExit("check_ramfunc: branch leaves the alias-run ISR path "
                         "(see MotionIsrFastFetch in main.c):\n  " + "\n  ".join(bad))
    print("check_ramfunc: motion ISR path is self-contained (%s)" % ", ".join(ISR_PATH))


env.AddPostAction("$BUILD_DIR/${PROGNAME}.elf", check)
