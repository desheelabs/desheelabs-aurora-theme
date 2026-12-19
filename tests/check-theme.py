"""Static source, schema, and representative color contrast checks."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
css=(root/"theme.css").read_text()
manifest=json.loads((root/"manifest.json").read_text())
assert manifest["name"]=="DesheeLabs Aurora"
assert "theme" not in manifest["name"].lower()
assert "obsidian" not in manifest["name"].lower()
assert re.fullmatch(r"\d+\.\d+\.\d+",manifest["version"])
assert json.loads((root/"versions.json").read_text())[manifest["version"]]==manifest["minAppVersion"]
assert not re.search(r"@import|url\s*\(",css,re.I),"External CSS resource"
assert css.count("{")==css.count("}"),"Unbalanced blocks"

def luminance(color):
    c=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    c=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]
    return sum(v*w for v,w in zip(c,[.2126,.7152,.0722]))
def contrast(a,b):
    lo,hi=sorted((luminance(a),luminance(b)))
    return (hi+.05)/(lo+.05)
pairs=[("text-normal","background-primary"),("text-muted","background-primary"),
       ("h1-color","background-primary"),("h2-color","background-primary"),
       ("h3-color","background-primary"),("text-on-accent","interactive-accent"),
       ("code-normal","code-background"),("code-comment","code-background"),
       ("nav-item-color-active","nav-item-background-active")]
for mode in ["dark","light"]:
    block=re.search(r"\.theme-"+mode+r"\s*\{(.*?)\}",css,re.S).group(1)
    props=dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})\s*;",block))
    for a,b in pairs:
        value=contrast(props[a],props[b])
        print(f"{mode:5} {a:24} / {b:26} = {value:.2f}:1")
        assert value>=4.5,(mode,a,b,value)
print("PASS: manifest, local assets, CSS structure, 18 representative contrast checks.")
