"""
CNE 401 - Group 02 - Instruction Encoding Check (feature/instruction-encoding)

Builds the 32-bit machine code of each instruction from its fields
(opcode, rs, rt, rd, shamt, funct, immediate, target) and compares the
result with the hexadecimal value written in instruction_encoding.md.

Run:  python3 verify_encoding.py
"""

REG = {"$zero": 0, "$at": 1, "$v0": 2, "$v1": 3, "$a0": 4,
       "$t0": 8, "$t1": 9, "$t2": 10, "$t3": 11, "$t4": 12, "$t5": 13, "$t6": 14,
       "$s0": 16, "$s1": 17, "$s2": 18, "$s3": 19, "$s4": 20,
       "$sp": 29, "$ra": 31}


def r_type(opcode, rs, rt, rd, shamt, funct):
    # 6 | 5 | 5 | 5 | 5 | 6 bits
    return (opcode << 26) | (REG[rs] << 21) | (REG[rt] << 16) | (REG[rd] << 11) | (shamt << 6) | funct


def i_type(opcode, rs, rt, imm):
    # 6 | 5 | 5 | 16 bits (negative immediates use two's complement)
    return (opcode << 26) | (REG[rs] << 21) | (REG[rt] << 16) | (imm & 0xFFFF)


def j_type(opcode, address):
    # 6 | 26 bits; target = address / 4 (lowest 26 bits)
    return (opcode << 26) | ((address >> 2) & 0x3FFFFFF)


# (instruction, source file, encoded value, expected hex)
TABLE = [
    # calculate_w.asm
    ("or   $t5, $s0, $s2",   "calculate_w.asm", r_type(0, "$s0", "$s2", "$t5", 0, 0x25), 0x02126825),
    ("xori $t6, $s0, 15",    "calculate_w.asm", i_type(0x0E, "$s0", "$t6", 15),          0x3A0E000F),
    ("and  $s4, $t5, $t6",   "calculate_w.asm", r_type(0, "$t5", "$t6", "$s4", 0, 0x24), 0x01AEA024),
    ("jr   $ra",             "calculate_w.asm", r_type(0, "$ra", "$zero", "$zero", 0, 0x08), 0x03E00008),
    ("nop  (sll $0,$0,0)",   "calculate_w.asm", r_type(0, "$zero", "$zero", "$zero", 0, 0x00), 0x00000000),
    # calculate_f.asm
    ("beq  $s2, $zero, f_error", "calculate_f.asm", i_type(0x04, "$s2", "$zero", 12),   0x1240000C),
    ("beq  $s0, $zero, f_error", "calculate_f.asm", i_type(0x04, "$s0", "$zero", 11),   0x1200000B),
    ("mul  $t0, $s0, $s1",   "calculate_f.asm", r_type(0x1C, "$s0", "$s1", "$t0", 0, 0x02), 0x72114002),
    ("addi $t0, $t0, 5",     "calculate_f.asm", i_type(0x08, "$t0", "$t0", 5),           0x21080005),
    ("mul  $t2, $t1, $s2",   "calculate_f.asm", r_type(0x1C, "$t1", "$s2", "$t2", 0, 0x02), 0x71325002),
    ("div  $t0, $t2",        "calculate_f.asm", r_type(0, "$t0", "$t2", "$zero", 0, 0x1A), 0x010A001A),
    ("mflo $t3",             "calculate_f.asm", r_type(0, "$zero", "$zero", "$t3", 0, 0x12), 0x00005812),
    ("div  $s2, $s0",        "calculate_f.asm", r_type(0, "$s2", "$s0", "$zero", 0, 0x1A), 0x0250001A),
    ("mflo $t4",             "calculate_f.asm", r_type(0, "$zero", "$zero", "$t4", 0, 0x12), 0x00006012),
    ("sub  $s3, $t3, $t4",   "calculate_f.asm", r_type(0, "$t3", "$t4", "$s3", 0, 0x22), 0x016C9822),
    # main.asm (input/output module, standalone layout)
    ("syscall",              "main.asm", r_type(0, "$zero", "$zero", "$zero", 0, 0x0C),  0x0000000C),
    ("addiu $sp, $sp, -4",   "main.asm", i_type(0x09, "$sp", "$sp", -4),                 0x27BDFFFC),
    ("sw   $ra, 0($sp)",     "main.asm", i_type(0x2B, "$sp", "$ra", 0),                  0xAFBF0000),
    ("lw   $ra, 0($sp)",     "main.asm", i_type(0x23, "$sp", "$ra", 0),                  0x8FBF0000),
    ("addiu $sp, $sp, 4",    "main.asm", i_type(0x09, "$sp", "$sp", 4),                  0x27BD0004),
    ("jal  print_newline",   "main.asm", j_type(0x03, 0x0040011C),                       0x0C100047),
    ("j    program_exit",    "main.asm", j_type(0x02, 0x00400130),                       0x0810004C),
    # pseudo-instructions after MARS expansion
    ("li $v0, 4   -> addiu $v0, $zero, 4",   "main.asm", i_type(0x09, "$zero", "$v0", 4),   0x24020004),
    ("move $s0, $v0 -> addu $s0, $zero, $v0", "main.asm", r_type(0, "$zero", "$v0", "$s0", 0, 0x21), 0x00028021),
    ("la $a0, prompt_x -> lui $at, 0x1001",  "main.asm", i_type(0x0F, "$zero", "$at", 0x1001), 0x3C011001),
    ("la $a0, prompt_x -> ori $a0, $at, 0",  "main.asm", i_type(0x0D, "$at", "$a0", 0),   0x34240000),
    ("li $t1, 2   -> addiu $t1, $zero, 2",   "calculate_f.asm", i_type(0x09, "$zero", "$t1", 2), 0x24090002),
]


def main():
    passed = 0
    for text, source, word, expected in TABLE:
        ok = word == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {text:<42} 0x{word:08X}  {word:032b}  ({source})")
    print(f"\n{passed}/{len(TABLE)} encodings match the documented hexadecimal values.")


if __name__ == "__main__":
    main()
