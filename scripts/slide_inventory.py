#!/usr/bin/env python3
"""Read static slide text locally. Flag differences for human review."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from itertools import zip_longest
from xml.etree import ElementTree as ET
import posixpath
import re
from zipfile import ZipFile, BadZipFile


class Sections(HTMLParser):
    """Read top-level section elements, including inactive slides."""
    def __init__(self, group):
        super().__init__()
        self.group = group
        self.slides = []
        self.originals = []
        self.depth = self.skip = 0
        self.void = set('area base br col embed hr img input link meta param source track wbr'.split())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = set(attrs.get('class', '').split())
        if tag == 'section':
            if not self.depth:
                self.keep = not self.group or self.group in classes
                self.original = not self.group and 'original' in classes
                self.text = []
                self.skip = 0
            self.depth += 1
            return
        if not self.depth or tag in self.void:
            return
        if self.skip or tag in ('script','style','template','aside','notes','defs','desc','title') or \
                classes & {'notes','speaker-notes','presenter-notes','hide','hidden'} or 'hidden' in attrs:
            self.skip += 1

    def handle_endtag(self, tag):
        if not self.depth:
            return
        if tag == 'section':
            self.depth -= 1
            if not self.depth and self.keep:
                target = self.originals if self.original else self.slides
                target.append(' '.join(self.text))
        elif tag not in self.void and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if self.depth and not self.skip and data.strip():
            self.text.append(data.strip())


def powerpoint(path):
    with ZipFile(path) as z:
        manifest = ET.fromstring(z.read('ppt/presentation.xml'))
        rels = ET.fromstring(z.read('ppt/_rels/presentation.xml.rels'))
        files = {r.get('Id'): r.get('Target') for r in rels if r.get('TargetMode') != 'External'}
        slides = []
        for ref in manifest.findall('./{*}sldIdLst/{*}sldId'):
            key = next(k for k in ref.attrib if k.endswith('}id'))
            target = files[ref.get(key)]
            member = posixpath.normpath(posixpath.join('ppt',target)).lstrip('/')
            root = ET.fromstring(z.read(member))
            slides.append(' '.join(''.join(t.text or '' for t in p.iterfind('.//{*}t'))
                                    for p in root.iterfind('.//{*}p')))
        return slides


def read(path, group):
    if path.suffix.lower() == '.pptx':
        slides = powerpoint(path)
    elif path.suffix.lower() in ('.html','.htm'):
        parser = Sections(group)
        parser.feed(path.read_text(encoding='utf-8-sig'))
        parser.close()
        slides = parser.slides or parser.originals
    else:
        raise ValueError('Expected .pptx, .htm or .html')
    if not slides or not any(s.strip() for s in slides):
        raise ValueError(f'No static slide text in {path.name}. Inspect the rendered deck instead.')
    return slides


def words(text):
    return len(re.findall(r"\w+(?:[.,’'-]\w+)*",text))


def numbers(text):
    return Counter(re.findall(r'(?<!\w)[+−-]?\$?\d+(?:[,.]\d+)*(?:%|×)?(?!\w)',text))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('deck', type=Path)
    cli.add_argument('revision', type=Path, nargs='?')
    cli.add_argument('--html-class',help='Match top-level sections with this class in either HTML input')
    args = cli.parse_args()
    try:
        a = read(args.deck,args.html_class)
        b = read(args.revision,args.html_class) if args.revision else None
    except (OSError, ValueError, BadZipFile, ET.ParseError, KeyError, StopIteration) as exc:
        cli.error(f'Cannot read deck. {exc}')
    for path,slides in [(args.deck,a),(args.revision,b)]:
        if slides is not None:
            print(f'{path.name}  {len(slides)} slides, ~{sum(map(words,slides))} words')
    print('Approximate only. Static text can include alternate builds and omit graphics, native charts or runtime labels.')
    if b is None:
        for i,t in enumerate(a,1):
            print(f'{i:>3}  {words(t):>4} words')
        return
    print('Compared by position. Check slide order, units, rounding, page labels and values moved to notes.')
    if len(a)!=len(b):
        print('Slide counts differ. Realign the slides before interpreting changes.')
    for i,(old,new) in enumerate(zip_longest(a,b),1):
        if old is None or new is None:
            print(f'{i:>3}  Unpaired slide')
            continue
        left,right = numbers(old),numbers(new)
        diff = []
        for label,delta in [('removed',left-right),('added',right-left)]:
            if delta:
                diff.append(label+' '+', '.join(delta.elements()))
        print(f'{i:>3}  {words(old):>4} → {words(new):>4} words   ' + ' | '.join(diff))


if __name__ == '__main__':
    main()
