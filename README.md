# ldmlsort

Sorts lines from a text stream using a collation rule set defined in a Unicode Locale Data Markup Language (LDML) file

If no LDML file is specified, the program sorts using the CLDR Collation Algorithm.

By default, the data is normalized before sorting.
## Usage

```
python ldmlsort.py [options] [file]
```

### Input

The sort program reads from STDIN and writes to STDOUT.

- **No `file` argument:** input is read from STDIN (original behaviour).
- **With a `file` argument:** input is read from that file instead of STDIN.

  ```
  python ldmlsort.py --ldml rules.xml < input.txt   # STDIN
  python ldmlsort.py --ldml rules.xml input.txt     # from file
  ```

  Line endings in a supplied file are preserved as-is.

### Options

| Option       | Description                                                      |
|--------------|------------------------------------------------------------------|
| `--ldml FILE`| LDML file containing the `standard` collation rules to use    |
| `--debug`    | print the collation rules (and input file name) to STDERR        |
| `--nonorm`   | do not prepend `[normalization on]` to the rules                 |
| `file`       | optional input file name (default: read from STDIN)              |

### Example
## Building an executable

Requires PyInstaller, PyICU (`icu`), and `lxml`:

```
pip install pyinstaller icu lxml
pyinstaller --clean --noconfirm ldmlsort.spec
```
```python
# Linux: pip install PyICU
# Windows: From https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyicu download the "wheel" (.whl file) to match
# the version of Python ("cp37" for Python 3.7, for example) and Windows ("amd64" for 64-bit Windows) you have.
# Then: pip install PyICU‑2.5‑cp37‑cp37m‑win_amd64.whl (but using the actual .whl file you downloaded)
````

Those instructions are from the documentation at: https://github.com/silnrsi/collation

Additional information about *icu* is available at: https://scriptsource.org/cms/scripts/page.php?item_id=entry_detail&uid=lcepuup9ga



## Change log

- **File input support:** `ldmlsort.py` now accepts an optional positional
  `file` argument. When present, the program reads and sorts that file instead
  of STDIN. The output is still written to STDOUT.
  