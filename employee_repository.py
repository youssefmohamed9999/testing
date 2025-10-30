import requests

class EmployeeRepository:
    def __init__(self, base_url):
        self.base_url = base_url
    
    def get_employees(self):
        response = requests.get(f"{self.base_url}/employees")
        
        if response.status_code == 200:
            employees = response.json()
            # Sort employees by ID
            sorted_employees = sorted(employees, key=lambda x: x['id'])
            return sorted_employees
        else:
            raise Exception(f"API request failed with status code: {response.status_code}")