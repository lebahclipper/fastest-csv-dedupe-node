import os
from pathlib import Path

ENTRY = """import{readFileSync,writeFileSync}from'node:fs';
const id=process.argv[2];
const lines=readFileSync(`/input/${id}.in`,'utf8').split(/\\r?\\n/);
// Drop the final newline, plus one trailing empty line if present.
if(lines.at(-1)==='')lines.pop();
if(lines.at(-1)==='')lines.pop();
const[head,...rows]=lines;
const seen=new Set(),out=head===undefined?[]:[head];
for(const r of rows)if(!seen.has(r)){seen.add(r);out.push(r)}
writeFileSync(`/output/${id}.out`,out.length?out.join('\\n')+'\\n':'');
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
