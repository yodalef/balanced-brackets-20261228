# Balanced Brackets, Line by Line

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/yodalef/balanced-brackets-20261228/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/yodalef/balanced-brackets-20261228/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

## What this program does

This is a small Python 3.13 program that reads a single input file and,
for every line in that file, decides whether the brackets on the line
are balanced and properly nested. Three kinds of brackets are
recognised: round parentheses `()`, square brackets `[]`, and curly
braces `{}`. For each line the program writes one word to the output
file: `true` when the brackets on that line pair up correctly, and
`false` when they do not. Every answer is followed by a line feed, so
the output has exactly as many lines as the input, in the same order.

"Properly nested" means more than merely having equal numbers of
opening and closing symbols. A closing bracket must match the most
recent opening bracket that has not been closed yet. That is why a
line such as `([)]` is judged `false`: the parenthesis tries to close
while the square bracket opened inside it is still waiting for its own
partner, so the pairs cross instead of nesting. By the same token,
`([{}])` is `true`, because each closer meets the opener that is
currently on top of the pile, and the whole structure unwinds neatly
from the inside out.

## Everything else is scenery

Only the six bracket characters carry any meaning. Absolutely
everything else on a line is ignored, as if it were not there at all.
Letters, digits, spaces, and punctuation make no difference. Quotation
marks do not start strings, so a bracket sitting between quotes still
counts. A backslash does not escape the character after it. Comment
markers do not comment anything out. Angle brackets `<` and `>` are
not a fourth bracket family here; they are simply noise. Even awkward
bytes are treated as noise: a byte-order mark at the start of the
file, an embedded NUL byte, or the several bytes that make up an emoji
are all skipped without complaint.

A consequence of this rule is that a line containing no brackets at
all -- including a completely empty line -- is balanced, and the answer
for it is `true`. There is nothing left unclosed and nothing closed
out of turn, so the line passes.

## How the checking works

The classic tool for this job is a stack, and that is what the program
uses. It walks along a line byte by byte. Whenever it meets an opening
bracket, it remembers which closing bracket would be the correct
partner and pushes that expectation onto the stack. Whenever it meets
a closing bracket, it compares it against the expectation on top of
the stack: if the stack is empty, the closer has no partner and the
line fails at once; if the top expectation is a different bracket, the
pairs cross and the line also fails. When the end of the line is
reached, the line is balanced exactly when the stack is empty, meaning
every opener found its partner in the right order. A leftover opener
means something was never closed, so the answer is `false`.

Working byte by byte, rather than decoding the file as text, is a
deliberate choice. Brackets are plain ASCII, and ASCII bytes never
occur inside a multi-byte UTF-8 sequence, so scanning raw bytes finds
exactly the real brackets and nothing else. It also means the program
never has to worry about decoding errors: a stray BOM, a NUL, or any
other unusual byte is just one more ignored byte. The output is
assembled as bytes too, so the result is byte-exact -- lowercase
`true` or `false`, one per line, each terminated by a single line
feed, with no extra spaces or trailing decoration.

## Input and output conventions

The program looks in the `/input` directory, where there is exactly
one file, named after some identifier with an `.in` suffix. It writes
its answers to `/output` under the same identifier with an `.out`
suffix. Lines in the input are separated by line feeds, and the file
ends with a final line feed. That last line feed terminates the final
line rather than starting a new one, so the program is careful not to
invent an extra empty line after it. At the same time, if the file
ends with two line feeds in a row, the last line really is empty, and
it earns its own `true` in the output. Splitting the raw bytes on the
line-feed byte and dropping only the single empty piece that a
trailing line feed produces handles both cases exactly. There are no
carriage returns to worry about.

For local testing, the two directories can be overridden with the
`INPUT_DIR` and `OUTPUT_DIR` environment variables; when they are not
set, the defaults `/input` and `/output` are used. This makes it easy
to point the program at a scratch folder, feed it hand-made cases, and
compare the output byte for byte.

## Cases worth trying

A handful of examples shows the behaviour at a glance. The line
`hello (world)` is `true`. The line `([)]` is `false` because the
pairs cross. A lone `(` or a lone `)` is `false`, as is `(()`, which
leaves one opener unclosed. The line `a<b>c` is `true`, because angle
brackets do not count and there is nothing else to judge. A quoted
bracket such as `")"` is `false`, because quotes offer no shelter. An
empty line is `true`. Mixing families is fine as long as the nesting
is honest: `{[()()]}` passes, while `{[(])}` fails.

## Running it

With Python 3.13 available, place one `.in` file in `/input` and run
`python3 main.py`; the corresponding `.out` file appears in `/output`.
There are no third-party dependencies -- only the standard library --
and the program finishes in a single pass over the input, using memory
proportional to the deepest bracket nesting on a line.
