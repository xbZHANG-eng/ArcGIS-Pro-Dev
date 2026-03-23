# ArcGIS Pro デバッグガイド

## VS Code でのデバッグ設定

### 1. 基本的なデバッグ方法

#### 方法A: F5キーでの実行（推奨）
1. スクリプトを開く
2. ブレークポイントを設定（クリック行番号左側）
3. F5キーを押す
4. "ArcGIS Pro Python Console" を選択

#### 方法B: ターミナルから実行
```powershell
# ArcGIS Pro Python 環境で実行
C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe script.py
```

### 2. Python オプションの設定

[.vscode/launch.json](.vscode/launch.json)には以下の設定が含まれています：

```json
{
    "name": "ArcGIS Pro Python Console",
    "type": "python",
    "request": "launch",
    "program": "${file}",
    "console": "integratedTerminal"
}
```

### 3. よくあるエラーと対処法

#### エラー: `ModuleNotFoundError: No module named 'arcpy'`

**原因**: Pythonインタープリターが間違っている可能性

**対処法**:
1. Ctrl+Shift+P → "Python: Select Interpreter"
2. 以下パスの Python を選択：
   ```
   C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe
   ```

#### エラー: `ImportError: cannot import name 'arcpy'`

**原因**: VS Code のPython環境が正しく設定されていない

**対処法**:
1. `.vscode/settings.json` で以下を確認：
   ```json
   "python.defaultInterpreterPath": "C:\\Program Files\\ArcGIS\\Pro\\bin\\Python\\envs\\arcgispro-py3\\python.exe"
   ```
2. ターミナルを再起動

### 4. リモートデバッグ

ArcGIS Pro のメインプロセスからのデバッグの場合：

1. スクリプトの先頭に以下を追加：
```python
import debugpy
debugpy.listen(("localhost", 5678))
debugpy.wait_for_client()
```

2. Launch.json で "ArcGIS Pro - Remote Debug" を使用

### 5. ログ出力でのデバッグ

推奨: `logging` モジュールを使用

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")
```

### 6. Jupyter Notebook でのテスト

ArcGIS Pro には Jupyter Notebook 統合があります：

```python
# Notebook 内でのテスト
import arcpy
arcpy.GetInstallInfo()
```

### 7. Tips & Tricks

- **Pythonパス問題**:
  ```python
  import sys
  sys.path.insert(0, r'C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\Lib\site-packages')
  ```

- **ワークスペース設定確認**:
  ```python
  import arcpy
  print(arcpy.env.workspace)
  ```

- **拡張機能チェック**:
  ```python
  arcpy.CheckExtension("Spatial")  # "Available" が返ればOK
  ```

## 参考資料

- [ArcGIS Pro Python API Documentation](https://pro.arcgis.com/en/pro-app/latest/arcpy/)
- [VS Code Python Debugging](https://code.visualstudio.com/docs/python/debugging)
