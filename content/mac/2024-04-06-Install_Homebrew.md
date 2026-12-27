---
title: "Install_Homebrew"
taxonomies:
  allposts:
    - all
---


# Apple Silicon Mac への Homebrew インストール

## Xcode Command Line Tools

```sh
xcode-select --install
```

## Homebrew のインストール

```sh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

## PATH の設定

インストール完了時に表示される案内に従い、シェルのプロファイルへ `brew shellenv` を追加する。

```sh
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

## 動作確認

```sh
brew doctor
```
