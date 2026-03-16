"""
真实API接口测试
使用 JSONPlaceholder (https://jsonplaceholder.typicode.com) 进行验证
"""

import pytest
import allure
from testcases.base_test import BaseTestCase


@allure.epic("接口自动化测试")
@allure.feature("核心接口验证")
class TestRealAPI(BaseTestCase):
    """真实API测试类 - 继承 BaseTestCase"""
    
    # ==================== Posts 文章接口测试 ====================
    
    @allure.story("文章接口")
    @allure.title("获取所有文章")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Verify that we can retrieve all posts and the count is 100.")
    def test_get_all_posts(self, client, assertions):
        """测试获取所有文章"""
        with allure.step("Send GET request to /posts"):
            response = client.get('/posts')
        
        with allure.step("Verify status code is 200"):
            assertions.assert_status_code(response, 200)
        
        with allure.step("Verify response time"):
            assertions.assert_response_time(response, 5.0)
        
        with allure.step("Verify post count is 100"):
            data = response.json()
            assert len(data) == 100, f"期望100篇文章，实际{len(data)}篇"
        print(f"✅ 成功获取 {len(data)} 篇文章")
    
    @allure.story("文章接口")
    @allure.title("获取单篇文章")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_single_post(self, client, assertions):
        """测试获取单篇文章"""
        with allure.step("Get post with ID 1"):
            response = client.get('/posts/1')
        
        with allure.step("Verify response data"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, '$.id', 1)
            assertions.assert_json_value(response, '$.userId', 1)
            assertions.assert_in_text(response, 'title')
        print("✅ 成功获取文章详情")
    
    @allure.story("文章接口")
    @allure.title("创建新文章")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_post(self, client, assertions):
        """测试创建新文章"""
        post_data = {
            'title': '测试文章标题',
            'body': '这是测试文章的内容',
            'userId': 1
        }
        
        with allure.step("Send POST request to create post"):
            response = client.post('/posts', json=post_data)
        
        with allure.step("Verify creation success"):
            assertions.assert_status_code(response, 201)
            assertions.assert_json_value(response, '$.id', 101)
        print("✅ 成功创建新文章")
    
    @allure.story("文章接口")
    @allure.title("更新文章")
    @allure.severity(allure.severity_level.NORMAL)
    def test_update_post(self, client, assertions):
        """测试更新文章"""
        update_data = {
            'id': 1,
            'title': '更新后的标题',
            'body': '更新后的内容',
            'userId': 1
        }
        
        with allure.step("Send PUT request to update post"):
            response = client.put('/posts/1', json=update_data)
        
        with allure.step("Verify update success"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, '$.id', 1)
        print("✅ 成功更新文章")
    
    @allure.story("文章接口")
    @allure.title("删除文章")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_post(self, client, assertions):
        """测试删除文章"""
        with allure.step("Send DELETE request"):
            response = client.delete('/posts/1')
        
        with allure.step("Verify delete success"):
            assertions.assert_status_code(response, 200)
        print("✅ 成功删除文章")
    
    # ==================== Users 用户接口测试 ====================
    
    @allure.story("用户接口")
    @allure.title("获取所有用户")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_all_users(self, client, assertions):
        """测试获取所有用户"""
        with allure.step("Get all users"):
            response = client.get('/users')
        
        with allure.step("Verify user count"):
            assertions.assert_status_code(response, 200)
            data = response.json()
            assert len(data) == 10, f"期望10个用户，实际{len(data)}个"
        print(f"✅ 成功获取 {len(data)} 个用户")
    
    @allure.story("用户接口")
    @allure.title("获取单个用户")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_single_user(self, client, assertions):
        """测试获取单个用户"""
        with allure.step("Get user with ID 1"):
            response = client.get('/users/1')
        
        with allure.step("Verify user details"):
            assertions.assert_status_code(response, 200)
            assertions.assert_json_value(response, '$.id', 1)
            assertions.assert_json_value(response, '$.name', 'Leanne Graham')
            assertions.assert_json_value(response, '$.username', 'Bret')
        print("✅ 成功获取用户详情")
    
    # ==================== Comments 评论接口测试 ====================
    
    @allure.story("评论接口")
    @allure.title("获取文章评论")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_post_comments(self, client, assertions):
        """测试获取文章评论"""
        with allure.step("Get comments for post 1"):
            response = client.get('/posts/1/comments')
        
        with allure.step("Verify comment count"):
            assertions.assert_status_code(response, 200)
            data = response.json()
            assert len(data) == 5, f"期望5条评论，实际{len(data)}条"
        print(f"✅ 成功获取 {len(data)} 条评论")
    
    @allure.story("评论接口")
    @allure.title("筛选评论")
    @allure.severity(allure.severity_level.NORMAL)
    def test_filter_comments_by_post(self, client, assertions):
        """测试按文章筛选评论"""
        with allure.step("Filter comments by postId=1"):
            response = client.get('/comments', params={'postId': 1})
        
        with allure.step("Verify filtered comments"):
            assertions.assert_status_code(response, 200)
            data = response.json()
            for comment in data:
                assert comment['postId'] == 1
        print(f"✅ 成功筛选到 {len(data)} 条评论")
    
    # ==================== 参数化测试 ====================
    
    @allure.story("参数化测试")
    @allure.title("按ID获取文章")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("post_id,expected_code", [
        (1, 200),    # 存在的文章
        (50, 200),   # 存在的文章
        (100, 200),  # 最后一篇
    ])
    def test_get_post_by_id(self, client, assertions, post_id, expected_code):
        """参数化测试 - 获取不同ID的文章"""
        allure.dynamic.title(f"按ID获取文章: {post_id}")
        with allure.step(f"Get post {post_id}"):
            response = client.get(f'/posts/{post_id}')
            assertions.assert_status_code(response, expected_code)
        print(f"✅ 文章ID={post_id} 获取成功")
    
    @allure.story("参数化测试")
    @allure.title("获取用户文章")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
    def test_get_user_posts(self, client, assertions, user_id):
        """参数化测试 - 获取用户的所有文章"""
        allure.dynamic.title(f"获取用户{user_id}的文章")
        with allure.step(f"Get posts for user {user_id}"):
            response = client.get('/posts', params={'userId': user_id})
            assertions.assert_status_code(response, 200)
            data = response.json()
            for post in data:
                assert post['userId'] == user_id
        print(f"✅ 用户ID={user_id} 共有 {len(data)} 篇文章")


if __name__ == "__main__":
    pytest.main(['-v', '-s', __file__])
