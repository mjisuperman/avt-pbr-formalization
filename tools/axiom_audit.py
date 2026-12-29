#!/usr/bin/env python3
"""Syntax-level count of `sorry` / `axiom` in a Lean file, with comment stripping.
Handles nested block comments /- -/ and line comments -- and string literals."""
import re, sys

def strip_comments(src: str):
    """Return list of (lineno, cleaned_line) with comments removed.
    Nested block comments supported. Char literals and string literals protected."""
    out = []
    i = 0
    n = len(src)
    line = 1
    depth = 0            # block comment nesting depth
    in_line_comment = False
    in_str = False       # "..."
    in_char = False      # '...'
    in_raw = False       # r"..."
    buf = []
    def flush():
        nonlocal buf
        s = ''.join(buf)
        if s.strip():
            out.append((line, s))
        buf = []
    while i < n:
        c = src[i]
        if c == '\n':
            if depth == 0 and not in_line_comment:
                flush()
            else:
                buf.append(' ')
            in_line_comment = False
            line += 1
            i += 1
            continue
        if in_line_comment:
            i += 1
            continue
        if depth > 0:
            if src.startswith('/-', i):
                depth += 1
                i += 2
                continue
            if src.startswith('-/', i):
                depth -= 1
                i += 2
                continue
            buf.append(' ' if c != '\n' else c)
            i += 1
            continue
        # depth == 0, not in line comment
        if in_str:
            if c == '"':
                in_str = False
            buf.append(c)
            i += 1
            continue
        if in_char:
            if c == "'":
                in_char = False
            buf.append(c)
            i += 1
            continue
        if src.startswith('--', i):
            in_line_comment = True
            i += 2
            continue
        if src.startswith('/-', i):
            depth = 1
            i += 2
            continue
        if c == '"':
            in_str = True
            buf.append(c)
            i += 1
            continue
        if c == "'":
            # char literal or identifier-prime; only treat as char if it closes soon
            m = re.match(r"'(\\.|[^\\'])'", src[i:])
            if m:
                buf.append(m.group(0))
                i += len(m.group(0))
                continue
        buf.append(c)
        i += 1
    flush()
    return out

def main(path):
    src = open(path, encoding='utf-8').read()
    lines = strip_comments(src)
    sorry = []
    axioms = []
    for lineno, s in lines:
        # token `sorry` not preceded by identifier char
        for m in re.finditer(r'(?<![A-Za-z0-9_\'.])sorry(?![A-Za-z0-9_\'!?])', s):
            sorry.append((lineno, s.strip()))
        # `axiom` at a declaration position (start of decl, possibly after modifiers)
        for m in re.finditer(r'(?<![A-Za-z0-9_\'.])axiom(?![A-Za-z0-9_\'])', s):
            axioms.append((lineno, s.strip()))
    print(f"FILE: {path}")
    print(f"clean (comment-stripped, non-blank) lines: {len(lines)}")
    print(f"REAL sorry occurrences: {len(sorry)}")
    for ln, s in sorry:
        print(f"  sorry   L{ln}: {s[:150]}")
    print(f"REAL `axiom` keyword occurrences: {len(axioms)}")
    for ln, s in axioms:
        print(f"  axiom   L{ln}: {s[:150]}")
    # also count admit / native_decide / set_option maxHeartbeats abuse
    for kw in ('admit', 'native_decide', 'sorryAx'):
        c = sum(1 for _, s in lines if re.search(r'(?<![A-Za-z0-9_\'.])' + kw + r'(?![A-Za-z0-9_\'])', s))
        print(f"REAL {kw}: {c}")

if __name__ == '__main__':
    main(sys.argv[1])