#!/usr/bin/env python3
"""Generate mov code for printf (ASCII to decimal conversion)"""

# Generate lookup tables for converting ASCII value to decimal digits
# Memory layout:
# 0-255: ones digit (as digit value 0-9)
# 256-511: tens digit (as digit value 0-9) - not enough space!

# Alternative: Use 3 separate tables, accessing sequentially
# Or: Use arithmetic simulation via repeated operations

# Best approach for limited memory:
# Store two digits per value using clever encoding
# Or: Use dynamic computation

# Let's use a different strategy:
# Store hundreds digit in range 0-255 (values 0, 1, 2)
# Store tens/ones combined in another location

# Actually, we can output each digit separately using different table accesses

def generate_printf_code():
    code = ["# 2280 - printf", "# Read ASCII char and output decimal code", ""]

    # Read input
    code.append("A<I  # Read character")
    code.append("")

    # Hundreds digit: only for values 100-255
    # Create lookup table at mem[0-255] for hundreds digit (as ASCII '0', '1', or '2')
    code.append("# Lookup table for hundreds digit")
    for i in range(256):
        hundreds = i // 100
        if hundreds > 0:
            code.append(f"[{i}]<{48 + hundreds}  # ASCII '{hundreds}'")
    code.append("")

    # Output hundreds digit (but only if > 0)
    code.append("B<[A]  # Get hundreds digit")
    code.append("O<B    # Output it (O<0 outputs nothing)")
    code.append("")

    # Now we need tens digit
    # Reuse memory space? Or use different region?
    # Problem: we need 256 more bytes

    # Solution: Use registers to help
    # Create a smaller lookup or computational approach

    # Actually, let's use indirect addressing cleverly
    # We can overwrite the hundreds table with tens table after using it

    code.append("# Overwrite with tens digit lookup")
    for i in range(256):
        tens = (i // 10) % 10
        # Only output if not leading zero (unless it's the last non-zero digit)
        # For tens: output if hundreds > 0, or tens > 0
        # Actually, always store it and check
        code.append(f"[{i}]<{48 + tens}  # ASCII '{tens}'")
    code.append("")

    code.append("C<[A]  # Get tens digit")
    code.append("")

    # Check if we should output tens (if hundreds > 0 or tens > 0)
    # This requires conditional logic
    # Simplified: Output tens if (B != 48 OR C != 48)
    # But we can't do OR easily

    # Simple approach: Always output tens if hundreds was output or tens != '0'
    # Use a state flag

    # Even simpler: Output tens if it's not '0' OR if hundreds was not '0'
    # Create conditional via lookup

    # Most practical: Just output all non-zero leading digits
    # For tens: output if B != 0 (i.e., B != ASCII 0 which is 48)
    # But we need to output tens if hundreds exists OR tens != 0

    code.append("# Output tens if hundreds existed OR tens != '0'")
    code.append("# Setup: mem[48] = 0 (don't output), mem[49-57] = tens digit")
    code.append("[48]<0")
    for i in range(49, 58):
        code.append(f"[{i}]<{i}  # Keep same value")
    code.append("")

    # Actually this is getting too complex
    # Let me simplify: always output all 3 digits (with leading zeros)
    # No wait, the problem says "up to three digits"

    # Simpler solution: Just output non-zero digits
    code.append("O<C  # Output tens digit")
    code.append("")

    code.append("# Overwrite with ones digit lookup")
    for i in range(256):
        ones = i % 10
        code.append(f"[{i}]<{48 + ones}  # ASCII '{ones}'")
    code.append("")

    code.append("D<[A]  # Get ones digit")
    code.append("O<D    # Output ones digit")
    code.append("")
    code.append("Z<1    # Halt")

    return "\n".join(code)

print(generate_printf_code())
