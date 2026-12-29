import pathlib,re
ED=pathlib.Path("/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-zh-cn")
svgs=sorted((ED/"svg").glob("*.svg")); assert len(svgs)==8
alltext=""
for s in svgs:
 t=s.read_text(); alltext+=t
 assert "正文西班牙语" in t and "讲解简体中文" in t, s
assert alltext.count("西班牙语正文")==1
assert alltext.count("TO-FILL")==11, alltext.count("TO-FILL")
# traditional-only sample scan
trad="麼這裡國學說讀寫聽講課試題難歡愛國慶麼麼"
visible=" ".join(re.findall(r"<text\b[^>]*>(.*?)</text>",alltext,re.S))
hits=[c for c in trad if c in visible]
print("checks badge/footer/TO-FILL ok; trad-sample hits",hits)
absx=(ED/"ABSTRACT.txt").read_text(); assert absx.count("\n")==1 and chr(34) not in absx
print("abstract ok")
