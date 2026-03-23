"""
ArcGIS Pro フィーチャクラス操作サンプル
簡単なフィーチャクラスの読込・処理の例
"""

import arcpy
from typing import List
import sys


def list_feature_classes(workspace: str) -> List[str]:
    """
    ワークスペース内のフィーチャクラスをリスト化
    
    Args:
        workspace: ワークスペースのパス
        
    Returns:
        フィーチャクラスのリスト
    """
    try:
        arcpy.env.workspace = workspace
        feature_classes = arcpy.ListFeatureClasses()
        return feature_classes
    except Exception as e:
        print(f"Error listing feature classes: {e}")
        return []


def get_feature_count(feature_class: str) -> int:
    """
    フィーチャクラスの件数を取得
    
    Args:
        feature_class: フィーチャクラスのパス
        
    Returns:
        フィーチャ件数
    """
    try:
        result = arcpy.GetCount_management(feature_class)
        count = int(result.getOutput(0))
        return count
    except Exception as e:
        print(f"Error getting feature count: {e}")
        return 0


def main():
    """メイン処理"""
    try:
        print("=== ArcGIS Pro Feature Class Sample ===\n")
        
        # ワークスペースを設定（例）
        # 実際の環境に合わせて変更してください
        workspace = arcpy.env.workspace or "."
        
        # フィーチャクラスをリスト
        feature_classes = list_feature_classes(workspace)
        
        if feature_classes:
            print(f"Found {len(feature_classes)} feature class(es):\n")
            for fc in feature_classes:
                count = get_feature_count(fc)
                print(f"  - {fc}: {count} features")
        else:
            print("No feature classes found in current workspace.")
        
        print("\n✓ Script completed successfully!")
        
    except Exception as e:
        print(f"Error in main: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
