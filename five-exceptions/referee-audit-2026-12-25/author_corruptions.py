#!/usr/bin/env python3
"""Run adversarial inputs against ORIGINAL verifier executables in scratch.
No changes to original checkout. Each expected rejection must have nonzero exit.
"""
import gzip, pathlib, shutil, subprocess, sys, tempfile, resource
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
base=pathlib.Path(sys.argv[1]).resolve()
rows=gzip.decompress((base/"certificate/groups.cert.gz").read_bytes()).decode("ascii").splitlines()
binary=gzip.decompress((base/"audit5/case5.bin.gz").read_bytes())
i=next(j for j,r in enumerate(rows) if r.startswith("C"))
imposs=sum([1,25,1109,7326,6532,2062])
orig=rows[i]
print("First C position",i,"record",orig,"first child",rows[i+1],"impossibility root position",imposs,flush=True)
with tempfile.TemporaryDirectory() as tmpname:
    tmp=pathlib.Path(tmpname)
    checker=tmp/"verify"
    subprocess.run(["c++","-std=c++17","-O3",str(base/"certificate/verify.cpp"),"-o",str(checker)],check=True)
    for name,mutation in [
        ("unaltered",rows),
        ("unknown tag",["X"+rows[0][1:]]+rows[1:]),
        ("duplicate cycle label",["Taaaaaa"]+rows[1:]),
        ("q4 invalid payment",rows[:i]+["Cabcde"]+rows[i+1:]),
        ("deleted first C child",rows[:i+1]+rows[i+2:]),
        ("impossibility-row bogus T",rows[:imposs]+["Tabcdef"]+rows[imposs+1:]),
        ("deleted final node",rows[:-1]),
        ("trailing node",rows+["Iabc"]),
    ]:
        r=subprocess.run([str(checker)],input=("\n".join(mutation)+"\n").encode(),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if (r.returncode==0)!=(name=="unaltered"):
            raise RuntimeError(f"unexpected author text verdict {name}: {r.returncode}")
        print("TEXT",name,"exit",r.returncode,(r.stdout if r.returncode==0 else r.stderr).decode().strip().replace("\n"," | "),flush=True)
    shutil.copyfile(base/"audit5/verify.py",tmp/"verify.py")
    for name,mutation in [
        ("unaltered",binary),
        ("unknown tag",bytes([255])+binary[1:]),
        ("duplicate cycle label",bytes([3])+bytes([0])*12+binary[13:]),
        ("deleted last byte",binary[:-1]),
        ("trailing byte",binary+b"\x00"),
    ]:
        (tmp/"case5.bin.gz").write_bytes(gzip.compress(mutation))
        r=subprocess.run([sys.executable,"-ISB",str(tmp/"verify.py")],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if (r.returncode==0)!=(name=="unaltered"):
            raise RuntimeError(f"unexpected author binary verdict {name}: {r.returncode}")
        print("BINARY",name,"exit",r.returncode,(r.stdout if r.returncode==0 else r.stderr).decode().strip().replace("\n"," | ")[:200],flush=True)
print("PASS original checker negative tests")

