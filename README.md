# hand_sppiner

![Python](https://img.shields.io/badge/python-3.14.2-blue)

Docker/Compose で `src/spinner_thread.py` を実行して、CLI に結果を表示するサンプルです。

## 前提

- Docker Desktop（Windows）
- `docker compose` が使えること

## 使い方（推奨: リポジトリ直下）

```powershell
# ビルドして実行（終了したらcomposeも止まる）
docker compose up --build --abort-on-container-exit

# 1回だけ実行して後片付け
docker compose run --rm spinner

# ネットワーク等の片付け（必要なら）
docker compose down
```

## 使い方（docker/ から実行したい場合）

```powershell
cd docker

docker compose up --build --abort-on-container-exit
```

## メモ

- スピナー表示はTTYがある方が綺麗なので、Compose 側で `tty: true` / `stdin_open: true` を有効にしています。
- `./src` をコンテナの `/app/src` に read-only マウントしているため、ホスト側の `src/spinner_thread.py` を編集すると次回実行に反映されます。
- Compose の `container_name` を固定しているため、同じサービスを複数起動（スケール）する用途には向きません。
