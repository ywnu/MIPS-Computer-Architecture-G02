# Instruction Classification and Binary Encoding

**Course:** CNE 401 — Computer Architecture & Organization (Shaqra University)  
**Group:** 02 — Student 4  
**Branch:** `feature/instruction-encoding`

## 1. Status of the instruction list

The original assignment sheet with the required instruction list was **not available** when this work was done.

- **Provisional list (used here):** every instruction that appears in the group's own assembly modules:
  - `calculate_w.asm` (branch `feature/calculate-w`)
  - `calculate_f.asm` (branch `feature/calculate-f`)
  - `main.asm` (branch `feature/input-output`)
- **Confirmed:** the encoding *rules* (field sizes, opcodes, funct codes, register numbers). These follow the MIPS32 standard and MARS 4.5.
- **To do when the assignment sheet is available:** compare its instruction list with Table 5. Any extra instruction can be encoded with the same steps (Section 4).

None of the other modules were changed. Their code was only read.

## 2. The three MIPS instruction formats

Every MIPS instruction is exactly **32 bits**. The **opcode** (first 6 bits) tells the CPU which format to use.

| Format | Fields (bit sizes) | Used for |
|---|---|---|
| **R-Type** | `opcode(6) rs(5) rt(5) rd(5) shamt(5) funct(6)` | Register-to-register operations. Opcode is `000000` (or `011100` for `mul`); the **funct** field picks the operation. |
| **I-Type** | `opcode(6) rs(5) rt(5) immediate(16)` | Operations with a constant, load/store, and branches. |
| **J-Type** | `opcode(6) target(26)` | Jumps (`j`, `jal`). |

```text
R-Type: | opcode | rs    | rt    | rd    | shamt | funct  |
        | 31-26  | 25-21 | 20-16 | 15-11 | 10-6  | 5-0    |

I-Type: | opcode | rs    | rt    | immediate             |
        | 31-26  | 25-21 | 20-16 | 15-0                  |

J-Type: | opcode | target                                |
        | 31-26  | 25-0                                  |
```

Field meanings:

- **rs** — first source register.
- **rt** — second source register (R-Type), or the **destination** register (I-Type arithmetic and `lw`).
- **rd** — destination register (R-Type only).
- **shamt** — shift amount (0 for all instructions here except shifts).
- **funct** — selects the exact R-Type operation.
- **immediate** — 16-bit constant, memory offset, or branch offset (two's complement for negatives).
- **target** — jump address divided by 4 (26 bits).

## 3. Register numbers used

| Register | Number | 5-bit binary | | Register | Number | 5-bit binary |
|---|---|---|---|---|---|---|
| `$zero` | 0 | `00000` | | `$t6` | 14 | `01110` |
| `$at` | 1 | `00001` | | `$s0` (x) | 16 | `10000` |
| `$v0` | 2 | `00010` | | `$s1` (y) | 17 | `10001` |
| `$v1` | 3 | `00011` | | `$s2` (z) | 18 | `10010` |
| `$a0` | 4 | `00100` | | `$s3` (f) | 19 | `10011` |
| `$t0` | 8 | `01000` | | `$s4` (W) | 20 | `10100` |
| `$t1` | 9 | `01001` | | `$sp` | 29 | `11101` |
| `$t2` | 10 | `01010` | | `$ra` | 31 | `11111` |
| `$t3` | 11 | `01011` | | | | |
| `$t4` | 12 | `01100` | | | | |
| `$t5` | 13 | `01101` | | | | |

## 4. How to encode one instruction (worked examples)

### R-Type: `or $t5, $s0, $s2` (from `calculate_w.asm`)

Assembly order is `or rd, rs, rt`, so rd = `$t5`, rs = `$s0`, rt = `$s2`.

| Field | opcode | rs (`$s0`) | rt (`$s2`) | rd (`$t5`) | shamt | funct (`or`) |
|---|---|---|---|---|---|---|
| Decimal | 0 | 16 | 18 | 13 | 0 | 37 (0x25) |
| Binary | `000000` | `10000` | `10010` | `01101` | `00000` | `100101` |

Joined: `0000 0010 0001 0010 0110 1000 0010 0101` → group into 4 bits → **`0x02126825`**

### I-Type: `xori $t6, $s0, 15` (from `calculate_w.asm`)

Assembly order is `xori rt, rs, imm`, so rt = `$t6` (destination), rs = `$s0`.

| Field | opcode (`xori`) | rs (`$s0`) | rt (`$t6`) | immediate |
|---|---|---|---|---|
| Decimal | 14 (0x0E) | 16 | 14 | 15 |
| Binary | `001110` | `10000` | `01110` | `0000000000001111` |

Joined: `0011 1010 0000 1110 0000 0000 0000 1111` → **`0x3A0E000F`**

### J-Type: `jal print_newline` (from `main.asm`)

When `main.asm` is assembled alone in MARS, `print_newline` is at address `0x0040011C`.

1. Target = address ÷ 4 = `0x0040011C >> 2` = `0x0100047`
2. Keep the lowest 26 bits: `00 0001 0000 0000 0000 0100 0111`
3. Opcode for `jal` = 3 = `000011`

Joined: `0000 1100 0001 0000 0000 0000 0100 0111` → **`0x0C100047`**

### Branch offset: `beq $s2, $zero, f_error` (from `calculate_f.asm`)

The branch offset counts **instructions** from the instruction *after* the branch (PC + 4):

- `beq` is instruction #0, so PC + 4 points to instruction #1.
- `f_error` is instruction #13 (count includes `li` expanded to one `addiu`).
- Offset = 13 − 1 = **12** → immediate `0000000000001100` → **`0x1240000C`**

Because the offset is *relative*, it stays the same after integration as long as the code inside `calculate_f.asm` does not change.

## 5. Complete encoding table

Addresses are from assembling each file **alone** in MARS (text segment starts at `0x00400000`).

### 5.1 Native (real) instructions

| # | Instruction | Source | Type | opcode | rs | rt | rd | shamt | funct | immediate / target | 32-bit binary | Hex |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `or $t5, $s0, $s2` | calculate_w | R | 000000 | 10000 | 10010 | 01101 | 00000 | 100101 | — | `000000 10000 10010 01101 00000 100101` | `0x02126825` |
| 2 | `xori $t6, $s0, 15` | calculate_w | I | 001110 | 10000 | 01110 | — | — | — | 0000000000001111 | `001110 10000 01110 0000000000001111` | `0x3A0E000F` |
| 3 | `and $s4, $t5, $t6` | calculate_w | R | 000000 | 01101 | 01110 | 10100 | 00000 | 100100 | — | `000000 01101 01110 10100 00000 100100` | `0x01AEA024` |
| 4 | `jr $ra` | all modules | R | 000000 | 11111 | 00000 | 00000 | 00000 | 001000 | — | `000000 11111 00000 00000 00000 001000` | `0x03E00008` |
| 5 | `nop` (= `sll $0,$0,0`) | calculate_w | R | 000000 | 00000 | 00000 | 00000 | 00000 | 000000 | — | `000000 00000 00000 00000 00000 000000` | `0x00000000` |
| 6 | `beq $s2, $zero, f_error` | calculate_f | I | 000100 | 10010 | 00000 | — | — | — | 0000000000001100 (+12) | `000100 10010 00000 0000000000001100` | `0x1240000C` |
| 7 | `beq $s0, $zero, f_error` | calculate_f | I | 000100 | 10000 | 00000 | — | — | — | 0000000000001011 (+11) | `000100 10000 00000 0000000000001011` | `0x1200000B` |
| 8 | `mul $t0, $s0, $s1` | calculate_f | R | 011100 | 10000 | 10001 | 01000 | 00000 | 000010 | — | `011100 10000 10001 01000 00000 000010` | `0x72114002` |
| 9 | `addi $t0, $t0, 5` | calculate_f | I | 001000 | 01000 | 01000 | — | — | — | 0000000000000101 | `001000 01000 01000 0000000000000101` | `0x21080005` |
| 10 | `mul $t2, $t1, $s2` | calculate_f | R | 011100 | 01001 | 10010 | 01010 | 00000 | 000010 | — | `011100 01001 10010 01010 00000 000010` | `0x71325002` |
| 11 | `div $t0, $t2` | calculate_f | R | 000000 | 01000 | 01010 | 00000 | 00000 | 011010 | — | `000000 01000 01010 00000 00000 011010` | `0x010A001A` |
| 12 | `mflo $t3` | calculate_f | R | 000000 | 00000 | 00000 | 01011 | 00000 | 010010 | — | `000000 00000 00000 01011 00000 010010` | `0x00005812` |
| 13 | `div $s2, $s0` | calculate_f | R | 000000 | 10010 | 10000 | 00000 | 00000 | 011010 | — | `000000 10010 10000 00000 00000 011010` | `0x0250001A` |
| 14 | `mflo $t4` | calculate_f | R | 000000 | 00000 | 00000 | 01100 | 00000 | 010010 | — | `000000 00000 00000 01100 00000 010010` | `0x00006012` |
| 15 | `sub $s3, $t3, $t4` | calculate_f | R | 000000 | 01011 | 01100 | 10011 | 00000 | 100010 | — | `000000 01011 01100 10011 00000 100010` | `0x016C9822` |
| 16 | `syscall` | main | R | 000000 | 00000 | 00000 | 00000 | 00000 | 001100 | — | `000000 00000 00000 00000 00000 001100` | `0x0000000C` |
| 17 | `addiu $sp, $sp, -4` | main | I | 001001 | 11101 | 11101 | — | — | — | 1111111111111100 (−4) | `001001 11101 11101 1111111111111100` | `0x27BDFFFC` |
| 18 | `sw $ra, 0($sp)` | main | I | 101011 | 11101 | 11111 | — | — | — | 0000000000000000 | `101011 11101 11111 0000000000000000` | `0xAFBF0000` |
| 19 | `lw $ra, 0($sp)` | main | I | 100011 | 11101 | 11111 | — | — | — | 0000000000000000 | `100011 11101 11111 0000000000000000` | `0x8FBF0000` |
| 20 | `addiu $sp, $sp, 4` | main | I | 001001 | 11101 | 11101 | — | — | — | 0000000000000100 | `001001 11101 11101 0000000000000100` | `0x27BD0004` |
| 21 | `jal print_newline` | main | J | 000011 | — | — | — | — | — | target 0x0100047 (addr 0x0040011C) | `000011 00000100000000000001000111` | `0x0C100047` |
| 22 | `j program_exit` | main | J | 000010 | — | — | — | — | — | target 0x010004C (addr 0x00400130) | `000010 00000100000000000001001100` | `0x0810004C` |

**Summary by type (22 native instructions):**

| Type | Instructions | Count |
|---|---|---|
| R-Type | `or`, `and`, `jr`, `nop`, `mul` ×2, `div` ×2, `mflo` ×2, `sub`, `syscall` | 12 |
| I-Type | `xori`, `beq` ×2, `addi`, `addiu` ×2, `sw`, `lw` | 8 |
| J-Type | `jal`, `j` | 2 |

### 5.2 Pseudo-instructions (MARS expands them first)

Pseudo-instructions are not real machine instructions. MARS replaces each one with one or two real instructions, and the real ones are encoded.

| Pseudo-instruction | Source | MARS expands to | Type | 32-bit binary | Hex |
|---|---|---|---|---|---|
| `li $v0, 4` | main | `addiu $v0, $zero, 4` | I | `001001 00000 00010 0000000000000100` | `0x24020004` |
| `li $t1, 2` | calculate_f | `addiu $t1, $zero, 2` | I | `001001 00000 01001 0000000000000010` | `0x24090002` |
| `move $s0, $v0` | main | `addu $s0, $zero, $v0` | R | `000000 00000 00010 10000 00000 100001` | `0x00028021` |
| `la $a0, prompt_x` | main | `lui $at, 0x1001` | I | `001111 00000 00001 0001000000000001` | `0x3C011001` |
| | | `ori $a0, $at, 0x0000` | I | `001101 00001 00100 0000000000000000` | `0x34240000` |

(`prompt_x` is the first item in `.data`, so its address is `0x10010000`. Other `li`, `move` and `la` lines follow the same pattern with different registers, numbers or addresses.)

## 6. Notes and limits

- **`mul` is MIPS32, not original MIPS-I.** It uses opcode `011100` (SPECIAL2) with funct `000010`, but it still has the **R-Type field layout**. MARS treats it as a real instruction. Older textbooks use `mult` + `mflo` instead.
- **`div $t0, $t2`** (two registers) is the real instruction: it puts the quotient in LO and the remainder in HI. The `rd` field is `00000`.
- **J-Type targets and `la` addresses depend on where the code is placed.** Rows 21–22 and the `la` row are correct for `main.asm` assembled alone. After the modules are joined into one file, MARS will give new addresses, so these hex values will change. The formats and opcodes stay the same.
- **Branch offsets (`beq`) are relative**, so rows 6–7 stay correct after integration unless `calculate_f.asm` itself is edited.

## 7. Verification

| Check | Method | Result |
|---|---|---|
| Field-by-field rebuild | `python3 verify_encoding.py` builds each word from its fields and compares with the hex above | **27 / 27 match** |
| MARS encoding rules | Compared every row with the bit templates in MARS 4.5's instruction set source (`InstructionSet.java`, `PseudoOps.txt`) | **27 / 27 match** |
| MIPS standard | Opcodes, funct codes and register numbers checked against the MIPS reference data ("green sheet") | Consistent |
| MARS simulator run | Open each module in MARS → **Assemble** → compare the **Code** column of the Text Segment window | **To be done by the student in MARS** (steps below) |

### How to check in MARS

1. Open `calculate_w.asm` in MARS and click **Assemble** (F3).
2. In the **Execute** tab, look at the **Text Segment** window. The **Code** column shows the hex for each instruction. The **Basic** column shows the real instruction after pseudo-instruction expansion.
3. Compare with Table 5.1 / 5.2. For example, the first row should show `0x02126825` for `or $13,$16,$18`.
4. Repeat for `calculate_f.asm` and `main.asm`.
5. Take a screenshot of the Text Segment window as evidence.

Note: MARS shows registers by number in the **Basic** column (for example `$13` instead of `$t5`). Use Section 3 to convert.
