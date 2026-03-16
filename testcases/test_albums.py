"""
相册接口测试模块
测试 JSONPlaceholder 的 /albums 端点
"""

import pytest
import allure
from testcases.base_test import BaseTestCase

@allure.epic("接口自动化测试")
@allure.feature("相册接口")
class TestAlbums(BaseTestCase):
    """相册接口测试类 - 继承 BaseTestCase"""
    @allure.story("获取所有相册")
    @allure.title("验证相册总数")
    def test_get_all_albums(self, client, assertions):
        response = client.get('/albums')
        assertions.assert_status_code(response, 200)
        assertions.assert_json_length(response, '$', 100)

    @allure.story("获取相册详情")
    @allure.title("获取相册详情")
    @pytest.mark.parametrize("album_id", [1, 10, 100])
    def test_get_album_detail(self, client, assertions, album_id):
        allure.dynamic.title(f"获取相册{album_id}")
        response = client.get(f'/albums/{album_id}')
        assertions.assert_status_code(response, 200)
        assertions.assert_json_value(response, '$.id', album_id)

    @allure.story("相册照片")
    @allure.title("获取相册照片")
    @pytest.mark.parametrize("album_id", [1, 2, 5])
    def test_get_album_photos(self, client, assertions, album_id):
        allure.dynamic.title(f"获取相册{album_id}的照片")
        response = client.get(f'/albums/{album_id}/photos')
        assertions.assert_status_code(response, 200)
        assertions.assert_json_length(response, '$', 50) # Each album has 50 photos

    @allure.story("用户相册")
    @allure.title("验证用户相册数量")
    def test_user_albums(self, client, assertions):
        # User 1 should have 10 albums
        response = client.get('/albums', params={'userId': 1})
        assertions.assert_status_code(response, 200)
        assertions.assert_json_length(response, '$', 10)
