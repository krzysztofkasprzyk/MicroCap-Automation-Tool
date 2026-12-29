# Micro-Cap · Circuit File Editor

The [CirOpener function](CirFileOpener.py) edits text in UTF-8 Micro-Cap circuit files. It looks for the first page of section 0 in the text area, then inserts or replaces a block and writes the result to a selected directory.

**Technology stack** · Python 3, standard library, UTF-8 file handling, Micro-Cap CIR format

## How it works

For example, add a review note to a circuit without retyping the original text. The handler locates the text-area marker, formats the new lines using the circuit file syntax and saves the edited file under a chosen name.

## Use the file handler

Run this example from the repository root with a copy of a compatible circuit file. Replace the sample text with a suitable circuit comment.

```python
from CirFileOpener import CirOpener

saved = CirOpener("", "* Review copy", "sample.cir", "output",
                  keep_original_name=False, suffix="_review")
print(saved)
```

Check `output/sample_review.cir` against the input before opening it in Micro-Cap.

## Scope

The file handler uses the Python standard library. The [desktop entry point](main.py) imports a missing `gui` module. The [plotting experiment](experiments/) is separate from the editor.
