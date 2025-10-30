import unittest
from unittest.mock import patch
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):
    
    def setUp(self):
        """إعداد بيئة الاختبار قبل كل test"""
        self.repo = EmployeeRepository("https://api.example.com")
    
    @patch('employee_repository.requests.get')
    def test_get_employees_success(self, mock_get):
        """اختبار الحصول على الموظفين بنجاح (status code 200)"""
        
        # Mock البيانات المتوقعة من API
        mock_employees = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        
        # إعداد mock object
        mock_response = mock_get.return_value
        mock_response.status_code = 200
        mock_response.json.return_value = mock_employees
        
        # استدعاء الدالة المختبرة
        result = self.repo.get_employees()
        
        # التحقق من النتائج
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]['id'], 1)  # أول عنصر بعد الترتيب
        self.assertEqual(result[0]['name'], 'Bob')
        
        # التأكد من أن requests.get تم استدعاؤها
        mock_get.assert_called_once_with("https://api.example.com/employees")
    
    @patch('employee_repository.requests.get')
    def test_get_employees_sorted_correctly(self, mock_get):
        """اختبار أن الموظفين مرتبطين حسب ID بشكل صحيح"""
        
        mock_employees = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        
        mock_response = mock_get.return_value
        mock_response.status_code = 200
        mock_response.json.return_value = mock_employees
        
        result = self.repo.get_employees()
        
        # التحقق من الترتيب الصحيح
        expected_order = [1, 2, 3]
        actual_order = [emp['id'] for emp in result]
        
        self.assertEqual(actual_order, expected_order)
        self.assertEqual(result[0]['name'], 'Bob')     # id: 1
        self.assertEqual(result[1]['name'], 'Charlie') # id: 2  
        self.assertEqual(result[2]['name'], 'Alice')   # id: 3
    
    @patch('employee_repository.requests.get')
    def test_get_employees_error_handling(self, mock_get):
        """اختبار معالجة الأخطاء عند فشل الطلب"""
        
        mock_response = mock_get.return_value
        mock_response.status_code = 404
        mock_response.json.return_value = {"error": "Not found"}
        
        # التحقق من أن الاستثناء يتم رفعه
        with self.assertRaises(Exception) as context:
            self.repo.get_employees()
        
        self.assertIn("API request failed with status code: 404", str(context.exception))

if __name__ == '__main__':
    unittest.main()