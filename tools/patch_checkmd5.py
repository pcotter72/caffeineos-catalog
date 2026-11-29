"""patch_checkmd5.py - 29.11.2026 (run once): the CheckMD5 key of CaffeineOSDT 5.6.3 in the builder and in sources.txt.
CheckMD5=yes in a sources.txt entry -> the builder writes CheckMD5=<md5 of the Check file in the archive> into the catalog.
CaffeineOSDT 5.6.3+ then offers the catalog's build when the installed file has the same version text but is another file;
older versions ignore the line.  First entry: AmiPart (two builds, both "$VER: AmiPart 0.99 (22.11.2026) RC1")."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
p = os.path.join(R, 'tools', 'build_catalog.py'); s = open(p, encoding='utf-8').read()
a = """        out.append('DateCounts=yes')
    out.append(f"SourceHash={p['_hash']}")
"""
b = """        out.append('DateCounts=yes')
    if p.get('CheckMD5', '').lower() == 'yes':
        # the MD5 of the Check file as it is in the archive: CaffeineOSDT 5.6.3+ compares the installed
        # file with it when the version text is the same (see sources.txt)
        out.append(f'CheckMD5={hashlib.md5(check_bytes).hexdigest()}')
    out.append(f"SourceHash={p['_hash']}")
"""
assert s.count(a) == 1 and 'CheckMD5' not in s
open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))
p = os.path.join(R, 'sources.txt'); s = open(p, encoding='utf-8').read()
a = """#                          date counts only when both sides carry a git id (Build=).
"""
b = """#                          date counts only when both sides carry a git id (Build=).
#   CheckMD5=yes           the catalog also gets the MD5 of the Check file. CaffeineOSDT 5.6.3+
#                          offers the catalog's build ("UPDATE (other build)") when the installed
#                          file has the same version number and date but is another file; older
#                          versions ignore the line. Only for programs whose author ships new
#                          builds under an unchanged $VER: another file is not proof of a newer one.
"""
assert s.count(a) == 1 and 'CheckMD5' not in s
s = s.replace(a, b)
a = """Asset=AmiPart-*.lha
ReadmeFile=FEATURES.txt
"""
assert s.count(a) == 1
s = s.replace(a, a + "CheckMD5=yes\n")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('builder and sources.txt patched')
