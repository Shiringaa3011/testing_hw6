# Static analysis report

| Step | Result |
|---|---|
| 01-black | passed |
| 02-flake8 | passed |
| 03-cognitive | passed |
| 04-pyrefly | passed |
| 05-vulture | passed |
| 06-bandit | passed |
| 07-pytest | passed |

## 01-black

```text
All done! ✨ 🍰 ✨
11 files would be left unchanged.
```

## 02-flake8

```text

```

## 03-cognitive

```text

```

## 04-pyrefly

```text
 INFO Checking project configured at `/home/runner/work/testing_hw6/testing_hw6/pyrefly.toml`
 INFO 0 errors
```

## 05-vulture

```text

```

## 06-bandit

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
[manager]	WARNING	Test in comment: dumps is not a test name or id, ignoring
[manager]	WARNING	Test in comment: of is not a test name or id, ignoring
[manager]	WARNING	Test in comment: own is not a test name or id, ignoring
[manager]	WARNING	Test in comment: objects is not a test name or id, ignoring
[manager]	WARNING	Test in comment: only is not a test name or id, ignoring
[manager]	WARNING	Test in comment: no is not a test name or id, ignoring
[manager]	WARNING	Test in comment: loads is not a test name or id, ignoring
[manager]	WARNING	Test in comment: used is not a test name or id, ignoring
[manager]	WARNING	Test in comment: only is not a test name or id, ignoring
[manager]	WARNING	Test in comment: by is not a test name or id, ignoring
[manager]	WARNING	Test in comment: ping is not a test name or id, ignoring
[manager]	WARNING	Test in comment: fixed is not a test name or id, ignoring
[manager]	WARNING	Test in comment: argument is not a test name or id, ignoring
[manager]	WARNING	Test in comment: list is not a test name or id, ignoring
[manager]	WARNING	Test in comment: no is not a test name or id, ignoring
[manager]	WARNING	Test in comment: shell is not a test name or id, ignoring
Run started:2026-12-13 19:33:03.523402+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 701
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

## 07-pytest

```text
.......................................................................  [100%]
71 passed in 6.16s
```
