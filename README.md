# work-v11: شغل نسخة 11 من «ورثة الشهب» (غير منشور)

هذا الفرع للعمل فقط. `main` هو مصدر تحديثات الموبايل و`gh-pages` نسخة الويب: لا يُلمسان قبل أن يكتمل كل شيء. الإصدار المنشور 10.1 (1032).

**ابدأ من هنا:** اقرأ `work/NOTES-REMAKE.md` (القرارات، ما تمّ، ما بقي) ثم شغّل:

    git clone -b work-v11 --single-branch https://github.com/m0559226019-ai/heirs-updates work-v11
    cd work-v11 && python3 restore.py        # يجمع الأجزاء، يفحص كل ملف، ويضعها في /home/claude و/tmp

## Layout (every path below /home/claude unless noted)
- `work/v10` the game itself as it stands for 11.0. `work/bake/shape.py` draws the map -> `v10/m/land.bin`. `work/rock/rock.py` the cliff picture (reads `work/v10_small`, only its 8 files are kept).
- `work/t` tests: `wide1.py` photos of the land, `climb.py`, `fight.py kirin,fenix,draco`, `start9.py`, `kin2.py`, `phx2.py`, `drg2.py`. Set `GDIR=/home/claude/work/v10`.
- `gen` picture -> sculpt -> game: `cut*.py` -> `run.py` -> `mesh.py` -> `col_*.py` -> `paint*.py`/`join_drg.py` -> `port*.py` -> `titan/toast.py NAME`.
- `titan` older creatures and armour, `titan/out` finished files. `new9` people. `tc` ASTC packer.
- `release` -> /tmp/rel*.py, upd.py, own_shipped.txt, and /tmp/lod (run `npm i` there).

## Not in this branch, on purpose
- **Signing keys** `update.key`, `key.jks`, `update.pub`. `upd.py` expects `/home/claude/apk/update.key` and `update.pub`. The owner has them in Heirs-backup.zip. Never commit them: this repository is public.
- APK build scripts (`build.py`, `build_app.py`): they hold the keystore password. Also in Heirs-backup.zip. Not needed for an ordinary update.
- AI models, free to download again:
  - Hunyuan3D-2mini-turbo: huggingface `tencent/Hunyuan3D-2mini`, `hunyuan3d-dit-v2-mini-turbo/model.fp16.safetensors` -> `gen/w/dit/m.safetensors` (3.8 GB, sha256 bdbcef30dd0149a281e17d5b5b1fdad1122c904e098a42f3100e04e03c247bc4)
  - its code: `git clone https://github.com/Tencent-Hunyuan/Hunyuan3D-2 gen/hy` at f8db63096c8282cb27354314d896feba5ba6ff8a
  - drawing model (optional): `Lykon/dreamshaper-8-lcm`, `DreamShaper8_LCM.safetensors` + its json/txt files -> `gen/w/sd`
- Python environments and node_modules. `gen/venv`: torch 2.16.0 (cpu), torchvision 0.29.2, transformers 4.53.3, diffusers 0.34.0, accelerate 1.16.0, einops, omegaconf, safetensors, scikit-image, trimesh; **without** `kernels`.
  System: `pip install --break-system-packages numpy scipy opencv-python-headless trimesh embreex numba xatlas fast_simplification astc-encoder-py etcpak playwright rembg onnxruntime scikit-image bpy`
- Sculpting needs about 6 GB of memory: add a 6 GB swap file first.

## Release (only when everything is finished)
See "Release" in the notes and `release/rel10.py`: copy v10 to r110, change the folder and `1032,'10.1'` to `1033,'11.0'`, set the version in `index.html`, clone `main` to `/home/claude/heirs-updates` and `gh-pages` to `/tmp/web_x/web`, `own_shipped.txt` in `/tmp/heirsbk_woEv/keys/`.
