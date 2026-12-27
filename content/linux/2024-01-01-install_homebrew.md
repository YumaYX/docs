---
title: "Homebrewのインストール"
taxonomies:
  allposts:
    - all
---

LinuxでHomebrewを利用する手順を示す。

## 前提

- 更新やパッケージ操作は `linuxbrew` ユーザーで行う。
- 既存パッケージの利用は全ユーザーで可能だが、インストールや更新は `linuxbrew` ユーザーに限定する。
- `linuxbrew` 配下にroot所有のファイルが混在すると共有利用で問題が発生するため、書き込みは `linuxbrew` ユーザーで行う。

## インストール

rootで実行する。

```sh
# 必要パッケージ
sudo dnf -y group install 'Development Tools'
sudo dnf -y install procps-ng curl file

# Homebrew インストール
sudo su - linuxbrew -c '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'

# 共有用パーミッション設定
sudo chmod 757    /home/linuxbrew
sudo chmod 757 -R /home/linuxbrew/.linuxbrew

# linuxbrew ユーザーのプロファイル設定
cat <<'EOF' >> /home/linuxbrew/.bashrc
test -d ~/.linuxbrew && eval "$(~/.linuxbrew/bin/brew shellenv)"
EOF

chown linuxbrew:linuxbrew /home/linuxbrew/.bashrc
```

## 一般ユーザーのプロファイル設定

一般ユーザーで実行する。

```sh
cat <<'EOF' >> ~/.bashrc
test -d /home/linuxbrew/.linuxbrew && eval "$(/home/linuxbrew/.linuxbrew/bin/brew shellenv)"
EOF

source ~/.bashrc
```
