#!/usr/bin/env python3
import argparse
import sys, icu
parser = argparse.ArgumentParser()
parser.add_argument("--ldml", help="ldml file name")
parser.add_argument("--debug", help="debug mode", action='store_true')
parser.add_argument("--nonorm", help="do not normalize input unless specified in ldml", action='store_true')
parser.add_argument("file", nargs='?', help="input file name (default: read from STDIN)")
args = parser.parse_args()
if args.debug and args.ldml: print(args.ldml, file=sys.stderr)
stringnorm = '' if args.nonorm else '[normalization on]\n'
from lxml import etree
coll = ""
if args.ldml:
    ldmltree = etree.parse(args.ldml)
    collxpath = "/ldml/collations/collation[@type=\"standard\"]/cr/text()"
    coll = ldmltree.xpath(collxpath)
stringcoll = stringnorm+"".join(coll)
if args.debug: print(stringcoll, file=sys.stderr)
def line_eol(line):
    if line.endswith('\r\n'): return '\r\n'
    if line.endswith('\n'): return '\n'
    if line.endswith('\r'): return '\r'
    return None

# Read raw bytes so every line ending survives unchanged
if args.file:
    with open(args.file, 'rb') as f:
        data = f.read()
else:
    data = sys.stdin.buffer.read()
lines = data.decode('utf-8').splitlines(keepends=True)

# If the last line has no line ending, give it the one from the
# second-to-last line so it sorts and reads as a proper line.
if lines and line_eol(lines[-1]) is None:
    eol = line_eol(lines[-2]) if len(lines) >= 2 else '\n'
    lines[-1] += (eol if eol is not None else '\n')

rbc = icu.RuleBasedCollator(stringcoll)
lines = sorted(lines, key=rbc.getSortKey)
sys.stdout.buffer.write(''.join(lines).encode('utf-8'))


