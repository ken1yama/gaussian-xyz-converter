# Gaussian16 → XYZ Converter & Viewer

A browser tool that extracts coordinates from Gaussian 16 input/output files, converts them to XYZ, and lets you view and edit the structure in 3D. Everything runs in your browser — files are never uploaded.

Gaussian 16 のインプット/アウトプットファイルから座標を取り出して XYZ 形式に変換し、3D で表示・編集できるブラウザツールです。処理はすべてブラウザ内で行われ、ファイルが外部に送信されることはありません。

**[▶ Use online / オンラインで使う](https://ken1yama.github.io/gaussian-xyz-converter/)**　|　**[⬇ Download offline version / オフライン版をダウンロード](https://github.com/ken1yama/gaussian-xyz-converter/releases/latest/download/gaussian-xyz-converter.html)**

---

## 日本語

### 使い方は2通り

| | オンライン版 | オフライン版 |
|---|---|---|
| 使い方 | 上のリンクを開くだけ | `gaussian-xyz-converter.html` をダウンロードし、ダブルクリックで開く |
| ネット接続 | 必要 | **不要**（3D表示ライブラリも同梱） |
| インストール | 不要 | 不要 |
| 機能 | 同じ | 同じ |

オフライン版は 1 ファイルで完結しているので、ネットワークに繋がらない計算機や、学内の共有フォルダに置いて使うこともできます。

### 主な機能

- **インプット（.gjf / .com）** から座標を抽出（Link1、凍結コード、Fragment 指定、ONIOM の層指定に対応。Z-matrix は非対応）
- **アウトプット（.out / .log）** から最後の構造（構造最適化なら最終構造）を抽出。Link1 で連結された計算は最後のジョブを使用。未収束・エラー終了などは警告を表示
- **XYZ（.xyz）** の表示・編集。複数フレーム（構造最適化の軌跡や配座探索の結果など）は最初のフレームを表示し、フレームを選んで切り替え可能
- Gaussian のタイトル行を XYZ のコメント行に記載
- 3D 表示（回転・ズーム、原子ラベルの表示切り替え・大きさ・色、PNG 保存）。画面幅に合わせて広がり、高さはドラッグで調整可能
- 原子をクリックすると XYZ の該当行をハイライト、座標行にカーソルを置くと 3D 上で該当原子を強調
- XYZ を直接編集して 3D に反映（原子数は自動計算）、元に戻す
- ゴースト原子（Bq、NICS のプローブ点など）を出力に含めるか選択可能
- GaussView 5 など .xyz を開けないソフト向けに **GJF 形式でも保存可能**（ルート行・電荷・多重度は仮の値）
- 日本語 / English 切り替え

### 動作環境

Chrome、Edge、Firefox、Safari などの最近のブラウザ。

---

## English

### Two ways to use it

| | Online | Offline |
|---|---|---|
| How | Just open the link above | Download `gaussian-xyz-converter.html` and double-click it |
| Internet | Required | **Not required** (the 3D library is bundled) |
| Installation | None | None |
| Features | Same | Same |

The offline version is a single self-contained file, so it also works on machines without internet access or from a shared folder.

### Features

- Extract coordinates from **input files (.gjf / .com)** — supports Link1, freeze codes, Fragment specifiers and ONIOM layers (Z-matrix input is not supported)
- Extract the last structure (the final geometry for optimizations) from **output files (.out / .log)**; for Link1 jobs the last job is used; warnings for unconverged optimizations, error terminations, etc.
- View and edit **XYZ files (.xyz)**; for multi-frame files (optimization trajectories, conformer ensembles) the first frame is shown and you can switch frames
- The Gaussian title line is written to the XYZ comment line
- 3D view (rotate/zoom, atom labels with adjustable size and color, PNG export); scales with the window, height adjustable by dragging
- Click an atom to highlight its XYZ line; put the cursor on a coordinate line to highlight the atom in 3D
- Edit the XYZ text and apply it to the 3D view (atom count updated automatically), with revert
- Optionally include ghost atoms (Bq, e.g. NICS probe points) in the output
- **Save as GJF** for software that cannot open .xyz, such as GaussView 5 (route line, charge and multiplicity are placeholders)
- Japanese / English interface

### Requirements

Any recent browser (Chrome, Edge, Firefox, Safari).

---

## For maintainers / 更新手順

`index.html` is the source. After editing it, regenerate the offline version:

`index.html` が元のファイルです。編集したら、次のコマンドでオフライン版を作り直してください。

```
python build_standalone.py
```

This downloads 3Dmol.js (the version pinned in `index.html`), checks its integrity hash, and writes `gaussian-xyz-converter.html`. Attach that file to a GitHub Release so the download link above always points to the latest version. When releasing, update `APP_VERSION`, `APP_DATE` and the changelog comment at the top of `index.html`.

3Dmol.js（`index.html` で固定しているバージョン）を取得してハッシュを照合し、`gaussian-xyz-converter.html` を出力します。このファイルを GitHub の Release に添付すると、上のダウンロードリンクが常に最新版を指します。リリース時は `index.html` の `APP_VERSION`、`APP_DATE` と先頭コメントの更新履歴も更新してください。

## Credits / 謝辞

3D rendering uses [3Dmol.js](https://3dmol.csb.pitt.edu/) (BSD 3-Clause License):
Rego, N.; Koes, D. 3Dmol.js: molecular visualization with WebGL. *Bioinformatics* **2015**, *31*, 1322–1324.

Gaussian is a registered trademark of Gaussian, Inc. This tool is not affiliated with Gaussian, Inc.
Gaussian は Gaussian, Inc. の登録商標です。本ツールは Gaussian, Inc. とは関係ありません。

## License

[MIT](LICENSE) © 2026 Ken-ichi Yamashita
