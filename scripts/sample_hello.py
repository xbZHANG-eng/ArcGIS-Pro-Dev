"""
ArcGIS Pro Python Sample Script
簡単なサンプルスクリプット
"""

import arcpy
import sys


def main():
    """メイン処理"""
    try:
        # ArcGIS Pro バージョン情報
        print(f"ArcGIS Version: {arcpy.GetInstallInfo()['Version']}")
        
        # 利用可能なライセンスを確認
        print(f"Available Extensions: {arcpy.CheckExtension('Spatial')}")
        
        # 簡単なジオプロセッシング処理の例
        print("\n--- Sample Processing ---")
        
        # 現在のワークスペース
        workspace = arcpy.env.workspace
        print(f"Current Workspace: {workspace}")
        
        print("\n✓ Script executed successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
