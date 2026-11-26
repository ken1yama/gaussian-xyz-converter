#!/usr/bin/env python3
"""
build_standalone.py — index.html からオフライン版（1ファイル完結版）を生成する

index.html は 3Dmol.js を CDN から読み込むため、ネットに繋がっていないと 3D 表示ができない。
このスクリプトは index.html に 3Dmol.js 本体とそのライセンス文を埋め込み、
ダブルクリックで開くだけでオフラインでも使える gaussian-xyz-converter.html を作る。

使い方（リポジトリのルートで）:
    python build_standalone.py
        → index.html の <script src="...3dmol@x.y.z..."> から版を読み取り、
          jsDelivr から 3Dmol.js と LICENSE を取得し、SRI ハッシュを照合してから埋め込む

    python build_standalone.py --lib 3Dmol-min.js --license 3Dmol-LICENSE.txt
        → 手元のファイルを使う（ネットに繋がらない環境向け。この場合も SRI ハッシュは照合する）

index.html を更新したら、このスクリプトを再実行してオフライン版も作り直すこと。
Python 3.8 以降の標準ライブラリだけで動く。

Copyright (c) 2026 Ken-ichi Yamashita — MIT License
"""
import argparse
import base64
import hashlib
import re
import sys
import urllib.request
from pathlib import Path

SCRIPT_TAG = re.compile(
    r'<script\s+src="(?P<url>https://cdn\.jsdelivr\.net/npm/3dmol@(?P<ver>[\d.]+)/build/3Dmol-min\.js)"'
    r'\s+integrity="(?P<sri>sha384-[A-Za-z0-9+/=]+)"\s+crossorigin="anonymous"></script>',
    re.S,
)


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def main() -> int:
    ap = argparse.ArgumentParser(description="Build the offline (single-file) version from index.html")
    ap.add_argument("--src", default="index.html", help="入力 HTML（既定: index.html）")
    ap.add_argument("--out", default="gaussian-xyz-converter.html", help="出力 HTML（既定: gaussian-xyz-converter.html）")
    ap.add_argument("--lib", help="手元の 3Dmol-min.js（省略時は jsDelivr から取得）")
    ap.add_argument("--license", help="手元の 3Dmol.js LICENSE（省略時は jsDelivr から取得）")
    args = ap.parse_args()

    html = Path(args.src).read_text(encoding="utf-8")
    m = SCRIPT_TAG.search(html)
    if not m:
        sys.exit("index.html に 3Dmol.js の <script src=... integrity=...> が見つかりません。")
    ver, url, sri = m["ver"], m["url"], m["sri"]

    lib = Path(args.lib).read_bytes() if args.lib else fetch(url)
    lic = (Path(args.license).read_text(encoding="utf-8") if args.license
           else fetch(f"https://cdn.jsdelivr.net/npm/3dmol@{ver}/LICENSE").decode("utf-8"))

    digest = "sha384-" + base64.b64encode(hashlib.sha384(lib).digest()).decode()
    if digest != sri:
        sys.exit(f"3Dmol.js のハッシュが index.html の integrity と一致しません。\n  期待: {sri}\n  実際: {digest}")

    code = lib.decode("utf-8")
    if "</script" in code.lower():
        sys.exit("3Dmol.js 内に '</script' が含まれており、そのままでは埋め込めません。")

    license_comment = "\n".join(" * " + line if line else " *" for line in lic.strip().splitlines())
    inline = (
        "<script>\n/*!\n"
        f" * 3Dmol.js v{ver} — bundled for offline use\n"
        f" * Source: {url}\n *\n{license_comment}\n */\n"
        f"{code}\n</script>"
    )
    out = html[:m.start()] + inline + html[m.end():]

    out, n = re.subn(r"const APP_BUILD = 'web';", "const APP_BUILD = 'standalone';", out)
    if n != 1:
        sys.exit("APP_BUILD の定義が見つかりません。")
    out = out.replace("<!-- 3Dmol.js (BSD-3-Clause)。バージョンを固定し、改ざん検知(SRI)を付けて読み込む -->",
                      "<!-- 3Dmol.js (BSD-3-Clause) を埋め込んだオフライン版。build_standalone.py で生成 -->")

    Path(args.out).write_text(out, encoding="utf-8")
    print(f"{args.out} を作成しました（3Dmol.js v{ver} 同梱, {len(out.encode('utf-8')) / 1024:.0f} KB）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
