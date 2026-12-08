# CNE401 - Group 02 - W calculation module
# W = (x | z) & (x ^ 15)
# Inputs: $s0 = x, $s2 = z; output: $s4 = W

.text
.globl calculate_w
calculate_w:
    or   $t5, $s0, $s2
    xori $t6, $s0, 15
    and  $s4, $t5, $t6
    jr   $ra
    nop
