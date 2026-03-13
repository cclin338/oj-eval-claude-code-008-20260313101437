#!/usr/bin/env python3
"""Generate mov code for printf - simpler version"""

def generate():
    lines = []
    lines.append("# 2280 - printf")
    lines.append("A<I")
    lines.append("")

    # Strategy: Output digits with proper handling of leading zeros
    # Use conditional output via lookup tables

    # For each value 0-255:
    # - Determine hundreds, tens, ones
    # - Output non-zero leading digits

    # Memory layout:
    # We'll use multiple passes through memory

    # Pass 1: Hundreds digit (only output if > 0)
    lines.append("# Table for hundreds digit (0 = don't output)")
    for i in range(256):
        h = i // 100
        if h > 0:
            lines.append(f"[{i}]<{48 + h}")
        else:
            lines.append(f"[{i}]<0")
    lines.append("B<[A]")
    lines.append("O<B")
    lines.append("")

    # Pass 2: Tens digit
    # Output if: hundreds > 0 OR tens > 0
    lines.append("# Table for tens digit")
    for i in range(256):
        h = i // 100
        t = (i // 10) % 10
        if h > 0 or t > 0:
            lines.append(f"[{i}]<{48 + t}")
        else:
            lines.append(f"[{i}]<0")
    lines.append("C<[A]")
    lines.append("O<C")
    lines.append("")

    # Pass 3: Ones digit (always output)
    lines.append("# Table for ones digit")
    for i in range(256):
        o = i % 10
        lines.append(f"[{i}]<{48 + o}")
    lines.append("D<[A]")
    lines.append("O<D")
    lines.append("")
    lines.append("Z<1")

    return "\n".join(lines)

with open("/workspace/problem_008/code/2280.mv", "w") as f:
    f.write(generate())

print("Generated 2280.mv")
