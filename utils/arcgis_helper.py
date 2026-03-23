"""
ArcGIS ヘルパーモジュール
共通的なArcGIS操作をまとめたユーティリティ
"""

import arcpy
import os
from typing import Optional, List, Dict, Any
import logging

# ロギング設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ArcGISHelper:
    """ArcGIS操作のヘルパークラス"""
    
    def __init__(self, workspace: Optional[str] = None):
        """
        初期化
        
        Args:
            workspace: ワークスペースのパス
        """
        if workspace:
            arcpy.env.workspace = workspace
        self.workspace = arcpy.env.workspace
        logger.info(f"Workspace set to: {self.workspace}")
    
    @staticmethod
    def get_arcgis_info() -> Dict[str, Any]:
        """ArcGIS Pro のインストール情報を取得"""
        try:
            return arcpy.GetInstallInfo()
        except Exception as e:
            logger.error(f"Error getting ArcGIS info: {e}")
            return {}
    
    @staticmethod
    def enable_extension(extension_name: str) -> bool:
        """
        拡張機能を有効化
        
        Args:
            extension_name: 拡張機能名 (e.g., "Spatial", "3D", "Network")
            
        Returns:
            成功時True
        """
        try:
            arcpy.CheckExtension(extension_name)
            arcpy.AddMessage(f"Extension '{extension_name}' enabled")
            return True
        except Exception as e:
            logger.error(f"Error enabling extension '{extension_name}': {e}")
            return False
    
    def list_datasets(self) -> List[str]:
        """ワークスペース内のデータセットをリスト化"""
        try:
            datasets = arcpy.ListDatasets("*", "All")
            return list(datasets) if datasets else []
        except Exception as e:
            logger.error(f"Error listing datasets: {e}")
            return []
    
    def list_feature_classes(self) -> List[str]:
        """ワークスペース内のフィーチャクラスをリスト化"""
        try:
            feature_classes = arcpy.ListFeatureClasses()
            return list(feature_classes) if feature_classes else []
        except Exception as e:
            logger.error(f"Error listing feature classes: {e}")
            return []
    
    def get_feature_count(self, feature_class: str) -> int:
        """フィーチャの件数を取得"""
        try:
            result = arcpy.GetCount_management(feature_class)
            return int(result.getOutput(0))
        except Exception as e:
            logger.error(f"Error getting feature count: {e}")
            return 0
    
    def describe(self, data_source: str) -> Optional[arcpy.Describe]:
        """データソースの情報を取得"""
        try:
            return arcpy.Describe(data_source)
        except Exception as e:
            logger.error(f"Error describing '{data_source}': {e}")
            return None
    
    @staticmethod
    def list_fields(feature_class: str) -> List[str]:
        """フィーチャクラスのフィールド名をリスト化"""
        try:
            fields = arcpy.ListFields(feature_class)
            return [field.name for field in fields]
        except Exception as e:
            logger.error(f"Error listing fields: {e}")
            return []
    
    @staticmethod
    def check_spatial_reference(feature_class: str) -> Optional[str]:
        """空間参照情報を取得"""
        try:
            desc = arcpy.Describe(feature_class)
            return desc.spatialReference.name if hasattr(desc, 'spatialReference') else None
        except Exception as e:
            logger.error(f"Error checking spatial reference: {e}")
            return None


def print_arcgis_info():
    """ArcGIS情報を表示"""
    info = ArcGISHelper.get_arcgis_info()
    print("\n=== ArcGIS Installation Info ===")
    for key, value in info.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    # テスト実行
    print_arcgis_info()
    helper = ArcGISHelper()
    print(f"\nFeature Classes: {helper.list_feature_classes()}")
