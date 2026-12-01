"""patch_components.py - one-time (01.12.2026, CaffeineOSDT 5.7.0):
 - build_catalog.py passes Requires= through (the CaffeineOS builds a component is for; CaffeineOSDT 5.7.0+)
 - sources.txt: the CaffeineOSDT entry also installs its six catalogs (LOCALE:Catalogs/<language>/), docs for
   Requires= and ISO-8859-1
 - sources-components.txt (new): the CaffeineOS components = components.txt (CaffeineOSDT 5.7.0's CaffeineOS tab)
 - the workflow builds both files
Do NOT push the sources.txt part before the release caffeineosdt-5.7.0 exists: the 5.6.5 archive has no Catalogs/."""
p = 'tools/build_catalog.py'
s = open(p, encoding='ascii').read()
a = "    if p.get('AllowScript', '').lower() == 'yes':\n        out.append('AllowScript=yes')\n"
assert s.count(a) == 1
s = s.replace(a, a + "    if p.get('Requires'):           # CaffeineOS builds (ENV:CaffeineOSVER) a component is for (CaffeineOSDT 5.7.0+)\n"
                     "        out.append(f\"Requires={p['Requires']}\")\n")
open(p, 'w', encoding='ascii', newline='\n').write(s)

CATS = [('deutsch', 'deutsch'), ('polski', 'polski'), ('italiano', 'italiano'), ('espanol', 'espa\xf1ol'),
        ('portugues', 'portugu\xeas'), ('francais', 'fran\xe7ais')]
cat_lines = ''.join('File=Catalogs/%s/CaffeineOSDT.catalog > LOCALE:Catalogs/%s/CaffeineOSDT.catalog\n' % (a_, d_)
                    for a_, d_ in CATS)

p = 'sources.txt'
s = open(p, encoding='latin-1').read()
a = 'File=CaffeineOSDT.readme > SYS:System/CaffeineOSDT.readme\n'
assert s.count(a) == 1
s = s.replace(a, a + cat_lines)
a = '#   AllowScript=yes '
assert s.count(a) == 1
s = s.replace(a, '#   Requires=b1,b2*         CaffeineOS builds (ENV:CaffeineOSVER) the entry is for, a trailing * = every\n'
                 '#                          build starting so; other builds show "not for this CaffeineOS build"\n'
                 '#                          (CaffeineOSDT 5.7.0+; meant for sources-components.txt)\n' + a)
a = '# One [Program:Name] section per program.'
assert s.count(a) == 1
s = s.replace(a, '# The file is ISO-8859-1 (Amiga drawer names such as LOCALE:Catalogs/espa\xf1ol/).\n#\n' + a)
open(p, 'w', encoding='latin-1', newline='\n').write(s)

comp = ('# sources-components.txt - the CaffeineOS components: CaffeineOS\'s own programs, shown on the\n'
        '# CaffeineOS tab of CaffeineOSDT 5.7.0+ (Show: Components). Same format as sources.txt (see\n'
        '# there); tools/build_catalog.py turns it into components.txt. CaffeineOSDT 5.6.x and older read\n'
        '# only catalog.txt, so CaffeineOSDT\'s own entry stays in sources.txt too.\n'
        '# The file is ISO-8859-1 (Amiga drawer names such as LOCALE:Catalogs/espa\xf1ol/).\n\n'
        '[Program:CaffeineOSDT]\n'
        'Category=System\n'
        'Description=CaffeineOSDT, the CaffeineOS Download Tool (this program); a new version is used from its next start\n'
        'GitHub=pcotter72/caffeineos-catalog\n'
        'Tag=caffeineosdt-*\n'
        'Asset=CaffeineOSDT-*.lha\n'
        'ReadmeFile=WhatsNew.txt\n'
        'Archive=lha\n'
        'File=CaffeineOSDT > SYS:System/CaffeineOSDT\n'
        'File=CaffeineOSDT.readme > SYS:System/CaffeineOSDT.readme\n' + cat_lines +
        'Check=SYS:System/CaffeineOSDT\n')
open('sources-components.txt', 'w', encoding='latin-1', newline='\n').write(comp)

p = '.github/workflows/update-catalog.yml'
s = open(p, encoding='ascii').read()
pairs = [("      - sources.txt\n", "      - sources.txt\n      - sources-components.txt\n"),
         ("        run: python3 -I tools/build_catalog.py sources.txt catalog.txt\n",
          "        run: python3 -I tools/build_catalog.py sources.txt catalog.txt\n\n"
          "      - name: Build components.txt (CaffeineOSDT 5.7.0+, CaffeineOS tab)\n"
          "        env:\n"
          "          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}\n"
          "        run: python3 -I tools/build_catalog.py sources-components.txt components.txt\n"),
         ("      - name: Commit catalog.txt if it changed\n", "      - name: Commit catalog.txt and components.txt if they changed\n"),
         ("          git add catalog.txt\n", "          git add catalog.txt\n          if [ -f components.txt ]; then git add components.txt; fi\n"),
         ('            git commit -m "Update catalog.txt"\n', '            git commit -m "Update catalog.txt / components.txt"\n')]
for a_, b_ in pairs:
    assert s.count(a_) == 1, a_
    s = s.replace(a_, b_)
open(p, 'w', encoding='ascii', newline='\n').write(s)
print('patched builder, sources.txt, sources-components.txt, workflow')
