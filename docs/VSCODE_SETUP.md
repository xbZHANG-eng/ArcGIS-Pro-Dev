# VS Code 統合セットアップガイド

## 推奨拡張機能のインストール

### 自動インストール方法

1. 以下のファイルが既に用意されています：
   - `.vscode/extensions.json`
   
2. VS Code でプロジェクトフォルダを開くと、自動的にインストール提案が表示されます

### 手動インストール方法

**Ctrl+Shift+X** で拡張機能マーケットを開き、以下を検索してインストール：

1. **Python** (Microsoft)
   - ID: `ms-python.python`
   - Python の実行、デバッグ、テストサポート

2. **Pylance** (Microsoft)
   - ID: `ms-python.vscode-pylance`
   - Python 言語サーバー、自動補完強化

3. **Jupyter** (Microsoft)
   - ID: `ms-toolsai.jupyter`
   - Jupyter Notebook サポート

4. **Python Docstring Generator**
   - ID: `njpwerner.autodocstring`
   - ドキュメント文献列自動生成

5. **Ruff** (Astral Software)
   - ID: `charliermarsh.ruff`
   - 高速な Python リンター

## Python インタープリターの設定

### VS Code で設定

1. **Ctrl+Shift+P** を押す
2. **"Python: Select Interpreter"** を入力
3. 以下のパスを選択または入力：
   ```
   C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe
   ```

### 確認方法

- 画面左下のステータスバーで Python バージョンが表示されます
- クリックするとインタープリター選択メニューが表示されます

## デバッグの開始

### デバッグ設定の確認

`.vscode/launch.json` に以下の設定が含まれています：

- **ArcGIS Pro Python Console**
  - F5 で起動
  - スクリプトをコンソール出力で実行

- **Run tests**
  - テストスイートを実行

- **ArcGIS Pro - Remote Debug**
  - リモートポートからのデバッグ接続

### デバッグの実行手順

1. スクリプトを開く（例: `scripts/sample_hello.py`）
2. 行番号左側をクリックしてブレークポイントを設定
3. **F5** キーを押す
4. **"ArcGIS Pro Python Console"** を選択
5. 実行が一時停止したブレークポイントで止まります

### VS Code デバッグ UI

画面左側の **"実行とデバッグ"** パネルで以下が可能：

- 変数の監視
- ステップ実行（F10 = ステップオーバー、F11 = ステップイン）
- コンソールでの式評価
- コール スタックの確認

## コード品質ツール

### Linting

- `pylint` が自動実行
- 問題は **"問題"** パネルに表示

### フォーマット

- **Shift+Alt+F** でファイルをフォーマット（Black 使用）
- 保存時に自動フォーマット設定済み

## テストの実行

### テストエクスプローラーから実行

1. 左サイドバーの **"テスト"** アイコンをクリック
2. テストが自動検出されます
3. **▶** ボタンで実行

### コマンドラインから実行

```powershell
pytest tests/ -v
```

## 参考リンク

- [VS Code Python Documentation](https://code.visualstudio.com/docs/python/)
- [ArcGIS Pro Python Reference](https://pro.arcgis.com/en/pro-app/latest/arcpy/)
- [Debugpy Documentation](https://debugpy.readthedocs.io/)
