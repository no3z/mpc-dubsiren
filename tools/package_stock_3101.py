import hashlib, json, pathlib, sys, zipfile, xml.etree.ElementTree as ET
source=pathlib.Path(sys.argv[1])
output=pathlib.Path(sys.argv[2])
if hashlib.sha256(source.read_bytes()).hexdigest() != "bf12f387e66481c076e5cea5d89de94703c6692f27bfc4589c0f8e3d0da84059":
    raise SystemExit("Source ZIP does not match the published 2.1.0 SHA-256.")
with zipfile.ZipFile(source) as original:
    m=json.loads(original.read("Dub-Force-Siren-2.1.0/mpc-plugin.json"))
    folder=m["skin"]; prefix="Dub-Force-Siren-2.1.0/"+m["folder"]+"/"
    payload={i.filename[len(prefix):]:original.read(i) for i in original.infolist() if i.filename.startswith(prefix) and not i.is_dir()}
    assert len(payload)==42 and m["arch"]=="armv7" and m["id"]=="dub-force-siren" and m["so"] in payload
    x=ET.fromstring(payload["plugin-meta.xml"]).attrib
    assert (x["uid"], x["manufacturer"], x["name"])==(m["uid"],m["manufacturer"],m["name"])
    pj={"name":m["name"],"manufacturer":m["manufacturer"],"version":m["version"],"format":"vst2","kind":m["kind"],"uid":"0x%08x"%int(m["uid"],16),"category":x["category"],"numInputs":int(x["numInputs"]),"numOutputs":int(x["numOutputs"]),"file32":m["so"],"description":m["about"],"license":m["license"],"url":"https://github.com/"+m["source_repo"]}
    assert pj["numOutputs"]==2 and isinstance(pj["numInputs"], int)
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as stock:
        for name,data in sorted({**payload,"plugin.json":(json.dumps(pj,indent=2)+"\n").encode()}.items()):
            assert not pathlib.PurePosixPath(name).is_absolute() and ".." not in pathlib.PurePosixPath(name).parts
            info=zipfile.ZipInfo(folder+"/"+name,date_time=(2026,12,15,0,0,0))
            info.create_system=3;info.external_attr=0o100644<<16
            stock.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(output) as stock:
        assert stock.testzip() is None
        assert set(stock.namelist())=={folder+"/"+name for name in set(payload)|{"plugin.json"}}
        assert all(stock.read(folder+"/"+name)==value for name,value in payload.items())
        assert json.loads(stock.read(folder+"/plugin.json"))==pj
        assert stock.read(folder+"/"+pj["file32"])[:6]==b"\x7fELF\x01\x01"
        assert int.from_bytes(stock.read(folder+"/"+pj["file32"])[18:20],"little")==40
print("Verified 42 unchanged assets, valid 32-bit ARM ELF, and matching SDK manifest.")
