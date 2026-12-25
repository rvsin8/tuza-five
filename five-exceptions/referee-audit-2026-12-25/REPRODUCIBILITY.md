# Reproducibility

## Exact source and environment

Source: https://github.com/rvsin8/tuza-five/tree/3be78abedb25d7fffb2246ae2073a6f1a816d2ce/five-exceptions
Commit: 3be78abedb25d7fffb2246ae2073a6f1a816d2ce
Tree: e8cc3ff1cb881caa742bb5471d50300fa2b3abd9
Five.tex Git blob: 720d885cd057742cec30ab61f928e152244751b6
Five.tex SHA-256: aae8d902fc703f9811edb1232e250d19f9bf016972c2ce209d98d241cfd799dd

Root run: fresh detached checkout in isolated scratch, Linux x86_64 6.18.64, Python 3.12.16, GNU C++ 14.2.0, Bash 5.2.37, gzip 1.13, Git 2.56.1, Node v24.24.0. No dependencies installed by the root, no edits to source. All 31 source hashes matched. Original replay exit 0, elapsed 10.452 seconds (root); separate certificate referee replay exit 0, elapsed 15.294 seconds. Replays checked the clean worktree afterwards. Exact outputs: root-replay.log and replay-audit.log.

## Command sequence

From a clean directory; keep audit scripts outside the manuscript checkout or use this additive audit directory as AUDIT_DIR. Run untrusted project code only in an appropriately isolated environment. The original replay uses a compiler, Python, gzip and shell tools; independent verifiers use the standard library only.

```sh
git clone https://github.com/rvsin8/tuza-five.git tuza-five-checked
git -C tuza-five-checked switch --detach 3be78abedb25d7fffb2246ae2073a6f1a816d2ce
cd tuza-five-checked/five-exceptions
sha256sum -c SHA256SUMS
bash reproduce.sh
git status --porcelain
# Set AUDIT_DIR to the directory containing this report and independent scripts:
# e.g. another detached checkout of the review branch's audit folder.
python3 "$AUDIT_DIR/independent_verifier.py" . --mutate
python3 "$AUDIT_DIR/author_corruptions.py" .
node "$AUDIT_DIR/sharpness.js"
node "$AUDIT_DIR/criticality.js"
# If supplied, see HAND_CASE_CHECK.md for exact secondary support-level replay.
(cd "$AUDIT_DIR" && sha256sum -c SHA256SUMS)
```

The independent reviewer parsed both certificate formats from scratch, used length/degree-component counting for residual linked covering rather than the original recursive partition procedure, and independently enumerated witness options. It visited all 912,210 textual and 47,577 binary nodes and rejected 11 controlled modifications. Original checkers were tested separately against 11 further negative cases (unknown opcodes, duplicate indices, bad cover, missing child, bogus impossibility leaf, truncation and trailing bytes). Logs contain exit codes, including expected nonzero failures. Negative tests were passed as designed; they do not certify robustness against every possible hostile input.

The standalone sharpness reconstruction independently executed in a V8 isolate, then with Node in the root environment; output matched byte-for-byte and SHA-256 matched. The classical criticality replay also ran in Node and confirmed all 29 edge deletion values. No use of the repo's data, source algorithms or certificates in either JS reconstruction, only the paper's explicit triangle table and chord list.

See SHA256SUMS for every audit artifact and SOURCE_SHA256SUMS for the pinned source's 31 entries. Timing in logs includes elapsed wall-clock of actual commands, not a claim of continuous work. Fresh reruns may differ in timestamps, durations and temporary paths while semantic outputs should agree. Checksum the delivered files, not a freshly generated timing transcript.

## Scope limitations

No Lean proof of the exact complete target manuscript, no independent human review, and no exhaustively verified priority. Passing the generator replay proves byte agreement, not mathematical soundness. The independently justified rule induction is necessary for the finite conclusion and hand proof for the full theorem.

## Coordinating reviewer cross-replays

The coordinating reviewer also ran the new verifier with `--mutate` on the exact pinned checkout, exit 0 (root-independent.log): both node counts and all 11 expected rejection categories independently reproduced. The hand-case-check script was replayed with Node, matching its archived JSON SHA-256 exactly (7,560 support checks). The updated sharpness script and output likewise matched their expected hashes. The T9 edge list was cross-replayed and visually matched to Dong–Luo (2025), Figure 1, p.3. This is a secondary confirmation of the AI-assisted reports, not a substitute for independent human assessment.
