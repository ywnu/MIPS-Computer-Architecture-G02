
# Calculate F
# f = ((x * y + 5) / (2 * z)) - (z / x)

# $s0 = x
# $s1 = y
# $s2 = z
# $s3 = f

calculate_f:

    # Check if x or z equals zero
    beq $s2, $zero, f_error
    beq $s0, $zero, f_error

    # Calculate x * y + 5
    mul  $t0, $s0, $s1
    addi $t0, $t0, 5

    # Calculate 2 * z
    li   $t1, 2
    mul  $t2, $t1, $s2

    # Calculate (x * y + 5) / (2 * z)
    div  $t0, $t2
    mflo $t3

    # Calculate z / x
    div  $s2, $s0
    mflo $t4

    # Calculate final result
    sub  $s3, $t3, $t4

    li   $v1, 0
    jr   $ra

f_error:
    li   $v1, 1
    jr   $ra
