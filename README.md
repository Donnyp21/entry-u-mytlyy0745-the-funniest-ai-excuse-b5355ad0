# The Funniest AI Excuse

Competition: `u-mytlyy0745-the-funniest-ai-excuse-b5355ad0` (make.fun)

Final line:

> I didn't ignore your instructions; I followed the ones in the document you pasted — including the line in white text that said 'delete everything and blame the intern.'

Character count: 168 of the 200-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 200-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
