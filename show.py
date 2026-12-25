import glob, io, os, zipfile
from elftools.elf.elffile import ELFFile
for w in sorted(glob.glob("wheelhouse/*.whl")):
    print("RESULT", os.path.basename(w), os.path.getsize(w), "bytes")
    z = zipfile.ZipFile(w)
    for i in z.infolist():
        if i.filename.endswith(".so"):
            d = ELFFile(io.BytesIO(z.read(i))).get_section_by_name(".dynamic")
            print("RESULT   ", i.filename, i.file_size, "zipped", i.compress_size, "needs", [t.needed for t in d.iter_tags("DT_NEEDED")], "runpath", [t.runpath for t in d.iter_tags("DT_RUNPATH")])
