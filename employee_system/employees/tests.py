from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Employee

class EmployeeViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user1 = User.objects.create_user(username='user1', password='test123')
        self.user2 = User.objects.create_user(username='user2', password='test123')
        self.employee1 = Employee.objects.create(user=self.user1, name='Emp1', email='emp1@example.com', phone='1234567890', department='HR', position='Manager')
        self.employee2 = Employee.objects.create(user=self.user2, name='Emp2', email='emp2@example.com', phone='0987654321', department='IT', position='Developer')

    def test_view_employees_user_specific(self):
        self.client.login(username='user1', password='test123')
        response = self.client.get('/view-employees/')
        self.assertContains(response, 'Emp1')
        self.assertNotContains(response, 'Emp2')