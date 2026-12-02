# Chrome AI Sidebar

The brain of a Chrome AI sidebar. It summarizes the selection by keeping the sentences that overlap your question.

People look this up as `chrome extension chatgpt github` when they want source code they can run, read, and change.

## Features

- The selection and the question are required.
- Only overlapping sentences are kept.
- The summary preserves sentence order.
- A selection with no overlap returns a clear miss.

## Quick start

```bash
python chrome_ai_sidebar.py
python test_chrome_ai_sidebar.py
```

## Example

```python
from chrome_ai_sidebar import summarize
print(summarize("Refunds take five days. Shipping is free.", "How long are refunds?"))
```

## How it fits together

The extension sends the selected text and the question to summarize(). Show that string in the sidebar.

## Limits

This file is the summarizer. The extension manifest can call it from a local worker.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
