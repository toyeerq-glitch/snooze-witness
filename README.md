[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/toyeerq-glitch/snooze-witness/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/toyeerq-glitch/snooze-witness/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

# Snooze Witness

> Sorry, I hit snooze. You had your arm around me, and for once I was the one who wanted five more minutes.

## Run

```sh
python3 main.py
```

The program runs offline with Python 3 and its standard library. It writes one English line to `/output/entry.txt` in UTF-8, with no trailing newline.

## Verify on Unix

Run this block from the repository root. It creates a temporary directory, runs the program twice, and prints the raw bytes and character count. The directory is removed automatically.

```sh
python3 - <<'PY'
import os
from pathlib import Path
import subprocess
import sys
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
    output = Path(tmp) / "entry.txt"

    def run():
        subprocess.run([sys.executable, "main.py"], env=env, check=True)
        return output.read_bytes()

    raw = run()
    print(repr(raw))
    text = raw.decode("utf-8")
    assert not raw.startswith(b"\xef\xbb\xbf")
    assert b"\r" not in raw and b"\n" not in raw
    assert text.splitlines() == [text] and text.strip() == text
    assert 1 <= len(text) <= 160
    output.write_bytes(b"replace me")
    assert run() == raw
    print(f"Passed: {len(text)} characters, identical bytes on both runs")
PY
```

## Preview in PowerShell

Choose a local output directory for the session.

```powershell
$env:MAKEFUN_OUTPUT_DIR = ".\preview"
python main.py
Get-Content .\preview\entry.txt -Encoding UTF8
```
