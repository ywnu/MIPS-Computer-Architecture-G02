# CNE401 - Computer Architecture & Organization
# Group 02 - Integrated MIPS Program
# Assemble and run this file in MARS.
#
# Register contract:
# $s0=x, $s1=y, $s2=z, $s3=f, $s4=W
# calculate_f temporaries: $t0-$t4; status: $v1
# calculate_w temporaries: $t5-$t6
#
# Integer division is used. If x=0 or z=0, f is undefined and
# the program reports an error instead of attempting division.

.data
prompt_x: .asciiz "Enter x: "
prompt_y: .asciiz "Enter y: "
prompt_z: .asciiz "Enter z: "
label_x:  .asciiz "\nx = "
label_y:  .asciiz "\ny = "
label_z:  .asciiz "\nz = "
label_f:  .asciiz "\nf = "
label_w:  .asciiz "\nW = "
div_error: .asciiz "\nError: x and z must not be zero. f cannot be calculated.\n"
newline:  .asciiz "\n"

.text
.globl main
main:
    # Read x
    li $v0, 4
    la $a0, prompt_x
    syscall
    li $v0, 5
    syscall
    move $s0, $v0

    # Read y
    li $v0, 4
    la $a0, prompt_y
    syscall
    li $v0, 5
    syscall
    move $s1, $v0

    # Read z
    li $v0, 4
    la $a0, prompt_z
    syscall
    li $v0, 5
    syscall
    move $s2, $v0

    # Echo the entered values
    li $v0, 4
    la $a0, label_x
    syscall
    move $a0, $s0
    li $v0, 1
    syscall

    li $v0, 4
    la $a0, label_y
    syscall
    move $a0, $s1
    li $v0, 1
    syscall

    li $v0, 4
    la $a0, label_z
    syscall
    move $a0, $s2
    li $v0, 1
    syscall

    # Calculate f. $v1=1 means a zero denominator was detected.
    jal calculate_f
    move $s5, $v1          # Save f status; calculate_w uses $t5-$t6 only.

    # W is independent of f, so calculate it even if f is undefined.
    jal calculate_w

    bne $s5, $zero, calculation_error
    jal print_results
    j program_exit

calculation_error:
    li $v0, 4
    la $a0, div_error
    syscall
    # Print the valid W result even when f cannot be calculated.
    jal print_w_result
    j program_exit

print_w_result:
    li $v0, 4
    la $a0, label_w
    syscall
    move $a0, $s4
    li $v0, 1
    syscall
    jr $ra

# Print calculated f and W.
print_results:
    addiu $sp, $sp, -4
    sw $ra, 0($sp)

    li $v0, 4
    la $a0, label_f
    syscall
    move $a0, $s3
    li $v0, 1
    syscall

    li $v0, 4
    la $a0, label_w
    syscall
    move $a0, $s4
    li $v0, 1
    syscall

    lw $ra, 0($sp)
    addiu $sp, $sp, 4
    jr $ra

program_exit:
    li $v0, 10
    syscall

# ------------------------------------------------------------
# calculate_f
# f = ((x*y + 5) / (2*z)) - (z/x)
# Inputs: $s0=x, $s1=y, $s2=z
# Output: $s3=f; $v1=0 success, $v1=1 division-by-zero error
# Temporaries: $t0-$t4
# ------------------------------------------------------------
calculate_f:
    beq $s2, $zero, f_error
    beq $s0, $zero, f_error

    mul  $t0, $s0, $s1
    addi $t0, $t0, 5

    li   $t1, 2
    mul  $t2, $t1, $s2

    div  $t0, $t2
    mflo $t3

    div  $s2, $s0
    mflo $t4

    sub  $s3, $t3, $t4
    li   $v1, 0
    jr   $ra

f_error:
    li   $v1, 1
    jr   $ra

# ------------------------------------------------------------
# calculate_w
# W = (x | z) & (x ^ 15)
# Inputs: $s0=x, $s2=z
# Output: $s4=W
# Temporaries: $t5-$t6
# ------------------------------------------------------------
calculate_w:
    or   $t5, $s0, $s2
    xori $t6, $s0, 15
    and  $s4, $t5, $t6
    jr   $ra
    nop

