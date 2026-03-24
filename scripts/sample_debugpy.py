"""
ArcGIS Pro Debugpy リモートデバッグサンプル
VS Code から接続可能なリモートデバッグの例
"""

import debugpy
import arcpy
import sys

# デバッグポートを監視開始
# VS Code から localhost:5678 で接続可能
debugpy.listen(("localhost", 5678))
print("Debugger listening on port 5678. Waiting for connection...")

# デバッガからの接続を待つ（本番環境では削除）
# debugpy.wait_for_client()

def launch_arcgis_pro():
    """ArcGIS Pro を起動してプロジェクトを開く"""
    try:
        print("\n>>> ArcGIS Pro を起動します...")
        
        # ArcGIS Pro アプリケーション取得
        aprx = arcpy.mp.ArcGISProject(r"C:\Users\003821\Documents\ArcGIS\Projects\マイ プロジェクト11\マイ プロジェクト11.aprx")
        print(f"✓ アクティブなプロジェクト: {aprx.filePath}")
        
        # デバッグ中にUI操作可能
        print("✓ ArcGIS Pro が起動しました。デバッガで操作継続可能です。")
        
        return aprx
    except Exception as e:
        print(f"⚠ ArcGIS Pro起動エラー: {e}")
        return None


def get_layer_names(aprx):
    """プロジェクト内の全レイヤー名を取得して表示"""
    try:
        print("\n>>> レイヤー名を取得します...")
        
        # プロジェクト内の全マップを取得
        maps = aprx.listMaps()
        print(f"✓ プロジェクト内のマップ数: {len(maps)}")
        
        layer_count = 0
        
        for map_obj in maps:
            print(f"\n📍 マップ: {map_obj.name}")
            
            # マップ内の全レイヤーを取得
            layers = map_obj.listLayers()
            print(f"   レイヤー数: {len(layers)}")
            
            for layer in layers:
                layer_count += 1

                # 基本判定
                layer_type = "不明"
                if layer.isFeatureLayer:
                    layer_type = "フィーチャレイヤー"
                elif layer.isRasterLayer:
                    layer_type = "ラスターレイヤー"
                elif layer.isGroupLayer:
                    layer_type = "グループレイヤー"
                elif getattr(layer, 'isCADLayer', False):
                    layer_type = "CADレイヤー"
                elif getattr(layer, 'isTINLayer', False):
                    layer_type = "TINレイヤー"
                elif getattr(layer, 'isTerrainLayer', False):
                    layer_type = "地形レイヤー"
                elif getattr(layer, 'isUtilityNetworkLayer', False):
                    layer_type = "ユーティリティネットワークレイヤー"
                elif getattr(layer, 'isSubtypeGroupLayer', False):
                    layer_type = "サブタイプグループレイヤー"
                elif getattr(layer, 'isServiceLayer', False):
                    layer_type = "サービスレイヤー"

                # 未判定の場合はクラス名も表示
                if layer_type == "不明":
                    layer_type = f"不明 (クラス: {type(layer).__name__})"

                print(f"   {layer_count:2d}. {layer.name} ({layer_type})")

                # グループレイヤーの場合はサブレイヤーも表示
                if layer.isGroupLayer:
                    sub_layers = layer.listLayers()
                    for i, sub_layer in enumerate(sub_layers, 1):
                        sub_type = "不明"
                        if sub_layer.isFeatureLayer:
                            sub_type = "フィーチャ"
                        elif sub_layer.isRasterLayer:
                            sub_type = "ラスター"
                        elif getattr(sub_layer, 'isCADLayer', False):
                            sub_type = "CAD"
                        elif getattr(sub_layer, 'isTINLayer', False):
                            sub_type = "TIN"

                        if sub_type == "不明":
                            sub_type = f"不明 (クラス: {type(sub_layer).__name__})"

                        print(f"       └─ {sub_layer.name} ({sub_type})")
        
        print(f"\n✓ 合計レイヤー数: {layer_count}")
        return layer_count
        
    except Exception as e:
        print(f"⚠ レイヤー取得エラー: {e}")
        return 0


def main():
    """メイン処理"""
    try:
        print("\n=== ArcGIS Pro Remote Debug Sample ===\n")
        
        # ArcGIS情報
        info = arcpy.GetInstallInfo()
        print(f"✓ ArcGIS Version: {info['Version']}")
        print(f"✓ Python Version: {sys.version}")
        
        # ブレークポイント #1
        print("\n[ブレークポイント] ここで F10 / F11 でステップ実行可能")
        x = 10
        y = 20
        result = x + y
        print(f"✓ Calculation: {x} + {y} = {result}")
        
        # ブレークポイント #2: ArcGIS Pro 起動前
        print("\n[デバッグポイント] 次の行で ArcGIS Pro を起動します")
        aprx = launch_arcgis_pro()  # ← ここにブレークポイント設定可能
        
        # レイヤー名を取得
        if aprx:
            get_layer_names(aprx)
        
        print("\n✓ Script executed successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
