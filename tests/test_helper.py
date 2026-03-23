"""
ArcGIS ヘルパーモジュールのテスト
"""

import unittest
import sys
import os

# utils モジュールをパスに追加
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.arcgis_helper import ArcGISHelper


class TestArcGISHelper(unittest.TestCase):
    """ArcGISHelper のテストクラス"""
    
    @classmethod
    def setUpClass(cls):
        """テストの初期化"""
        cls.helper = ArcGISHelper()
    
    def test_arcgis_info(self):
        """ArcGIS情報の取得テスト"""
        info = ArcGISHelper.get_arcgis_info()
        self.assertIsInstance(info, dict)
        self.assertIn('Version', info)
    
    def test_list_feature_classes(self):
        """フィーチャクラスリストの取得テスト"""
        fcs = self.helper.list_feature_classes()
        self.assertIsInstance(fcs, list)
    
    def test_list_datasets(self):
        """データセットリストの取得テスト"""
        datasets = self.helper.list_datasets()
        self.assertIsInstance(datasets, list)


if __name__ == '__main__':
    unittest.main()
