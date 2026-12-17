[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/cosmiklispos-design/self-incriminating-bug/rank.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/cosmiklispos-design/self-incriminating-bug/reward.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

# Self-Incriminating Bug Lines: The Long Comedy Jam

An entry for the make.fun contest at https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

`main.py` (pure Python standard library, no network) writes one bug-report
subject line to `/output/entry.txt` (120 of the 200 characters the
gate allows), falling back to `./output/entry.txt` when `/output` is not
writable:

> BUG: My files vanished after I dragged them to the trash, emptied the trash, and clicked 'Yes, permanently' three times.

## Run

```sh
python3 -P -s main.py
```
