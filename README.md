# Log Analyzer

## Architecture

[![log-analyzer architecture diagram](https://gitdiagram.com/mohamed-ashfak/log-analyzer/diagram.png)](https://gitdiagram.com/mohamed-ashfak/log-analyzer)

Small Python script I made while learning Linux troubleshooting.
When something breaks, first thing is checking logs. Reading a full
log file line by line is slow, so this counts how many ERROR,
WARNING and INFO lines are there. Quick idea if the problem is big
or small.

This is my personal learning project, not production work.

## How to run

```bash
python3 log_analyzer.py sample.log
```

Output:

```
Total lines : 8
ERROR       : 2
WARNING     : 2
INFO        : 3
DEBUG       : 1
```

Use your own file:

```bash
python3 log_analyzer.py /var/log/app.log
```

## Tests

```bash
python3 -m unittest discover tests -v
```

## What I learned

- Opening files safely with `with open(...)`
- `argparse` for command line arguments, like real CLI tools
- WARN and WARNING mean same thing, so I count them together
- Handling file-not-found instead of crashing with big error

## Limitations

It only searches words. If a line says "no ERROR found", it will
still count as error. For now it is enough for practice. Next I
want to add top repeated error messages.
