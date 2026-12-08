# Claude Prompt — Prepare the Group 02 MIPS Project Word Report

Prepare the final **editable Word (.docx) report** for Shaqra University, CNE 401 — Computer Architecture & Organization, Project Group 02.

## Repository and source files
Repository: https://github.com/ywnu/MIPS-Computer-Architecture-G02

Use these sources:
- Integrated program: `main.asm` on branch `main`.
- Instruction classification/encoding: `instruction_encoding.md` on branch `feature/instruction-encoding`.
- Actual MARS screenshots: branch `docs/mars-test-evidence`, folder `report-assets/`.
- The instructor's original assignment sheet is the authority for the exact requirements and exact instruction list. If unavailable, mark the instruction list as provisional and request confirmation. Do not invent instructions or claim the provisional list is the instructor's list.

## Required report structure

1. **Cover page**
   - Kingdom of Saudi Arabia, Ministry of Education, Shaqra University, College of Computing & Information Technology.
   - Course: CNE 401 — Computer Architecture & Organization.
   - Project Group 02; Second Term — 1448 AH; Due Week 14–15.
   - Student names and IDs: use placeholders until the team confirms them. Do not guess.
   - Instructor name: placeholder unless confirmed.

2. **Project overview and objectives**
   Preserve the assignment formulas:
   - f = ((x*y + 5) / (2*z)) - (z/x)
   - W = (x OR z) AND (x XOR 15)
   Explain integer arithmetic as implemented. Explain f is undefined for x=0 or z=0; W is independent and still calculated.

3. **Program design and register convention**
   - $s0=x, $s1=y, $s2=z, $s3=f, $s4=W.
   - $t0–$t4 are used by calculate_f; $t5–$t6 by calculate_w.
   - $v1 is the calculate_f status indicator (0 success, 1 zero-denominator error).
   Describe program flow from the integrated main.asm only.

4. **Instruction classification and binary encoding**
   - Explain R-Type, I-Type, J-Type and field widths.
   - Include instruction-by-instruction classification and binary fields from the team's encoding document.
   - Distinguish native instructions from pseudo-instructions; explain MARS expands pseudo-instructions.
   - Recalculate address-dependent J-Type target fields using the final integrated program layout. Do not reuse addresses from standalone module layouts.
   - Verify encodings against MARS Text Segment or another reliable assembler check.
   - IMPORTANT: the current instruction list is provisional unless it matches the exact list in the instructor's assignment sheet. Flag this clearly; do not silently claim it is confirmed.

5. **Testing and results**
   Insert all four original screenshots from `docs/mars-test-evidence/report-assets/` with figure numbers, captions, and concise test summaries:
   - Test 1 — Normal values: x=4, y=6, z=2; observed f=7, W=2.
   - Test 2 — Alternative values: x=3, y=4, z=2; observed f=4, W=0.
   - Test 3 — x is zero: x=0, y=6, z=2; f is not calculated because a denominator is zero; W=2.
   - Test 4 — z is zero: x=4, y=6, z=0; f is not calculated because a denominator is zero; W=0.
   These outputs are from actual MARS screenshots. Do not alter, fabricate, redraw, or replace the evidence. Keep all relevant console output visible and legible.

6. **Team contributions**
   Create a four-row table, with student names/IDs left as placeholders until confirmed:
   - Student 1: input/output — read x, y, z and display inputs/results.
   - Student 2: arithmetic calculation of f, including zero-denominator handling.
   - Student 3: bitwise calculation of W.
   - Student 4: instruction classification and binary encoding.
   Do not attribute work beyond each confirmed assigned part.

7. **Conclusion**
   Summarize what the program demonstrates and accurately report the four MARS console test cases. Do not claim unrun tests.

## Formatting and quality
- Deliver an editable .docx, not only Markdown or PDF.
- Use consistent heading styles, page numbers, clean tables, figure numbers/captions, and readable monospaced code.
- Use English for the main report.
- Include references only for sources actually consulted.
- Check spelling, formulas, binary field widths, table alignment, and page breaks.
- Do not fabricate names, IDs, instructor, section number, instruction list, or simulator evidence.

## Deliverables
Save the finished document as `Group02_Report.docx`. Also list missing details and unresolved validation items before submission.

Before finalizing, compare the report with the original assignment sheet and integrated main.asm. If the assignment sheet is unavailable, explicitly state that the exact assigned instruction list still needs confirmation.
