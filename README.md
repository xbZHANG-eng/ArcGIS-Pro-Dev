# ArcGIS Pro 開発・デバッグ環境

このプロジェクトはArcGIS Proを使用したスクリプト開発とデバッグのための統合開発環境です。

## 環境構成

- **ArcGIS Pro**: 3.x系
- **Python**: 3.9+ (ArcGIS Pro付属)
- **エディタ**: Visual Studio Code
- **デバッグツール**: debugpy, ptvsd

## ディレクトリ構造

```
ArcGIS-Pro-Dev/
├── scripts/          # メインスクリプト
├── tests/           # テストスクリプト
├── utils/           # ユーティリティモジュール
├── .vscode/         # VSCode設定
├── docs/            # ドキュメント
├── requirements.txt # 依存パッケージ
└── README.md        # このファイル
```

## セットアップ手順

1. **ArcGIS Pro Pythonコンソール環境の確認**
   ```
   C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\
   ```

2. **VS Codeでフォルダを開く**
   - File > Open Folder > `ArcGIS-Pro-Dev`

3. **Python環境を設定**
   - VS Code: Ctrl+Shift+P > "Python: Select Interpreter"
   - ArcGIS Pro付属のPythonを選択

4. **デバッグの開始**
   - scripts/ 内でスクリプトを開発
   - F5キーでデバッグ開始

## 主要機能

- ✅ ArcGIS APIの自動補完
- ✅ デバッグポイント設定
- ✅ Pythonリンター統合
- ✅ サンプルスクリプット

## トラブルシューティング

**ArcGISモジュールが見つからない**
- ArcGIS Pro Pythonコンソールから実行してみる
- スクリプトの最初に以下を追加：
  ```python
  import sys
  sys.path.insert(0, r'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\Lib\site-packages')
  ```

## リファレンス

- [ArcGIS Pro Python API](https://pro.arcgis.com/en/pro-app/latest/arcpy/main/home.html)
- [arcpy Documentation](https://pro.arcgis.com/en/pro-app/latest/arcpy/)
