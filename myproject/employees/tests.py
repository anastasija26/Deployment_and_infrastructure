from datetime import date

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from .models import EmployeeProfile, EmployeeSkill, Skill


class MainPageTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.profile = EmployeeProfile.objects.create(
            user=self.user,
            first_name='Иван',
            last_name='Иванов',
            patronymic='Иванович',
            gender='M',
            hired_at=date(2024, 1, 15)
        )
        self.skill = Skill.objects.create(name='бэкенд')
        EmployeeSkill.objects.create(
            employee=self.profile,
            skill=self.skill,
            level=8
        )

    def test_main_page_url_exists(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_main_page_uses_correct_template(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'employees/index.html')

    def test_main_page_context_title(self):
        response = self.client.get('/')
        self.assertEqual(response.context['title'], 'Главная страница')

    def test_main_page_context_total_employees(self):
        response = self.client.get('/')
        self.assertEqual(response.context['total_employees'], 1)

    def test_main_page_context_employees(self):
        response = self.client.get('/')
        self.assertIn('employees', response.context)
        self.assertEqual(len(response.context['employees']), 1)
        self.assertEqual(response.context['employees'][0], self.profile)


class EmployeeListTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.users = []
        self.profiles = []

        for i in range(1):
            user = User.objects.create_user(
                username=f'testuser{i}',
                email=f'test{i}@example.com',
                password='testpass123'
            )
            self.users.append(user)

            profile = EmployeeProfile.objects.create(
                user=user,
                first_name=f'Иван{i}',
                last_name=f'Иванов{i}',
                patronymic=f'Иванович{i}',
                gender='M',
                hired_at=date(2024, i + 1, 15)
            )
            self.profiles.append(profile)

    def test_employee_list_url_exists(self):
        response = self.client.get('/employees/')
        self.assertEqual(response.status_code, 200)

    def test_employee_list_uses_correct_template(self):
        response = self.client.get('/employees/')
        self.assertTemplateUsed(response, 'employees/employee_list.html')

    def test_employee_list_context_title(self):
        response = self.client.get('/employees/')
        self.assertEqual(response.context['title'], 'Список сотрудников')

    def test_employee_list_context_employees(self):
        response = self.client.get('/employees/')
        self.assertIn('employees', response.context)
        self.assertEqual(len(response.context['employees']), 1)

    def test_employee_list_pagination(self):
        for i in range(12):
            user = User.objects.create_user(
                username=f'paguser{i}',
                email=f'pag{i}@example.com',
                password='testpass123'
            )
            EmployeeProfile.objects.create(
                user=user,
                first_name=f'Иван{i}',
                last_name=f'Иванов{i}',
                gender='M',
                hired_at=date(2024, i + 1, 1)
            )

        response = self.client.get('/employees/')
        self.assertEqual(len(response.context['employees']), 10)
        self.assertTrue(response.context['employees'].has_next())


class EmployeeDetailTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.profile = EmployeeProfile.objects.create(
            user=self.user,
            first_name='Иван',
            last_name='Иванов',
            patronymic='Иванович',
            gender='M',
            hired_at=date(2024, 1, 15)
        )
        self.skill = Skill.objects.create(name='бэкенд')
        EmployeeSkill.objects.create(
            employee=self.profile,
            skill=self.skill,
            level=8
        )

    def test_employee_detail_requires_login(self):
        url = reverse('employee_detail', kwargs={'pk': self.profile.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f'/login/?next={url}')

    def test_employee_detail_authenticated_access(self):
        self.client.login(username='testuser', password='testpass123')
        url = reverse('employee_detail', kwargs={'pk': self.profile.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_employee_detail_uses_correct_template(self):
        self.client.login(username='testuser', password='testpass123')
        url = reverse('employee_detail', kwargs={'pk': self.profile.pk})
        response = self.client.get(url)
        self.assertTemplateUsed(response, 'employees/employee_detail.html')

    def test_employee_detail_context_title(self):
        self.client.login(username='testuser', password='testpass123')
        url = reverse('employee_detail', kwargs={'pk': self.profile.pk})
        response = self.client.get(url)
        expected_title = f'Сотрудник {self.profile}'
        self.assertEqual(response.context['title'], expected_title)

    def test_employee_detail_context_employee(self):
        self.client.login(username='testuser', password='testpass123')
        url = reverse('employee_detail', kwargs={'pk': self.profile.pk})
        response = self.client.get(url)
        self.assertIn('employee', response.context)
        self.assertEqual(response.context['employee'], self.profile)

    def test_employee_detail_not_found(self):
        self.client.login(username='testuser', password='testpass123')
        url = reverse('employee_detail', kwargs={'pk': 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)