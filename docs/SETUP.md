# セットアップガイド

## 前提条件

- Windows 10/11
- ArcGIS Pro 3.x がインストール済み
- Visual Studio Code インストール済み

## ステップ1: ArcGIS Pro Python 環境の確認

### Python のパスを確認
```powershell
# PowerShell で実行
dir 'C:\Program Files\ArcGIS\Pro\bin\Python\envs\'
```

デフォルトパス:
```
C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe
```

### インストール済みパッケージ確認
```powershell
& 'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe' -m pip list
```

## ステップ2: VS Code 拡張機能のインストール

推奨する拡張機能：

1. **Python** (Microsoft)
   - ms-python.python

2. **Pylance** (Microsoft)
   - ms-python.vscode-pylance

3. **Python Docstring Generator**
   - njpwerner.autodocstring

4. **Jupyter** (Microsoft)
   - ms-toolsai.jupyter

インストール方法:
```
Ctrl+Shift+X で拡張機能マーケットから検索してインストール
```

## ステップ3: Python インタープリターの設定

### VS Code での設定

1. `Ctrl+Shift+P` を押す
2. "Python: Select Interpreter" を入力
3. 以下を選択（またはパスを入力）：
   ```
   C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe
   ```

### 確認
ターミナルで以下を実行：
```powershell
python --version
python -c "import arcpy; print(arcpy.GetInstallInfo()['Version'])"
```

## ステップ4: 依存パッケージのインストール

### ArcGIS Pro Python コンソールから実行

```powershell
# PowerShell で実行
& 'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe' -m pip install --upgrade pip

# debugpy のインストール（デバッグ用）
& 'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe' -m pip install debugpy

# その他ユーティリティ
& 'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe' -m pip install pylint black flake8
```

## ステップ5: 最初のスクリプト実行

1. VS Code でフォルダを開く: `ArcGIS-Pro-Dev`
2. `scripts/sample_hello.py` を開く
3. F5 キーを押す
4. "ArcGIS Pro Python Console" を選択

期待される出力:
```
ArcGIS Version: 3.x.x
Available Extensions: Available
Current Workspace: .
✓ Script executed successfully!
```

## トラブルシューティング

### 問題1: "arcpy モジュールが見つからない"

**解決方法**:
```powershell
# パスを直接指定して実行
& 'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe' scripts/sample_hello.py
```

### 問題2: VS Code で Python パスが認識されない

**解決方法**:
1. `.vscode/settings.json` を確認
2. パスをコピペして確認：
   ```json
   "python.defaultInterpreterPath": "C:\\Program Files\\ArcGIS\\Pro\\bin\\Python\\envs\\arcgispro-py3\\python.exe"
   ```

### 問題3: "Permission denied" エラー

**解決方法**:
1. VS Code を管理者として実行
2. またはターミナルで実行：
   ```powershell
   python script.py
   ```

## 推奨ワークフロー

1. スクリプトを作成 → `scripts/` ディレクトリに保存
2. テストを作成 → `tests/` ディレクトリに保存
3. ユーティリティ関数 → `utils/` ディレクトリに作成
4. F5 で実行またはアルツ+シフト+F5 でテスト実行

## 次のステップ

- [DEBUG_GUIDE.md](DEBUG_GUIDE.md) - デバッグ方法の詳細
- シンプルなスクリプトから始めて、段階的に複雑な処理に進む
- オンラインドキュメント: https://pro.arcgis.com/arcpy
