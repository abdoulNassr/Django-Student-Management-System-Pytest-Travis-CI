
from django.test import TestCase
from django.urls import reverse
from django.core.exceptions import ValidationError

from rest_framework.test import APITestCase
from rest_framework import status

from .models import Student
from .forms import StudentForm


class StudentModelTests(TestCase):
    """Tests for the Student model and its validators."""

    def setUp(self):
        self.student_data = {
            "name": "John Doe",
            "age": 22,
            "address": "123 Main Street",
            "grade": "A",
            "major": "Computer Science",
        }

    def test_create_student(self):
        student = Student.objects.create(**self.student_data)

        self.assertEqual(student.name, "John Doe")
        self.assertEqual(student.age, 22)
        self.assertEqual(student.grade, "A")
        self.assertIsNotNone(student.unique_id)

    def test_student_string_representation(self):
        student = Student.objects.create(**self.student_data)

        self.assertEqual(str(student), "John Doe")

    def test_student_unique_id_is_unique(self):
        student1 = Student.objects.create(**self.student_data)

        student2 = Student.objects.create(
            name="Jane Doe",
            age=21,
            address="456 Main Street",
        )

        self.assertNotEqual(student1.unique_id, student2.unique_id)

    def test_valid_student_data(self):
        student = Student(**self.student_data)

        student.full_clean()

    def test_invalid_student_name(self):
        student = Student(
            name="John123",
            age=22,
            address="123 Main Street",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()

    def test_invalid_student_age_below_zero(self):
        student = Student(
            name="John Doe",
            age=-1,
            address="123 Main Street",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()

    def test_invalid_student_age_above_100(self):
        student = Student(
            name="John Doe",
            age=101,
            address="123 Main Street",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()

    def test_valid_age_boundaries(self):
        for age in [0, 100]:
            student = Student(
                name="John Doe",
                age=age,
                address="123 Main Street",
            )

            student.full_clean()

    def test_invalid_student_address(self):
        student = Student(
            name="John Doe",
            age=22,
            address="123 Main Street @",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()

    def test_invalid_student_major(self):
        student = Student(
            name="John Doe",
            age=22,
            address="123 Main Street",
            major="Computer123",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()

    def test_invalid_student_grade(self):
        student = Student(
            name="John Doe",
            age=22,
            address="123 Main Street",
            grade="X",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()


class StudentFormTests(TestCase):
    """Tests for the StudentForm."""

    def setUp(self):
        self.valid_data = {
            "name": "Alice Smith",
            "age": 20,
            "address": "456 Main Street",
            "grade": "B",
            "major": "Mathematics",
        }

    def test_valid_student_form(self):
        form = StudentForm(data=self.valid_data)

        self.assertTrue(form.is_valid())

    def test_invalid_student_form_name(self):
        data = self.valid_data.copy()
        data["name"] = "Alice123"

        form = StudentForm(data=data)

        self.assertFalse(form.is_valid())

    def test_invalid_student_form_age(self):
        data = self.valid_data.copy()
        data["age"] = 150

        form = StudentForm(data=data)

        self.assertFalse(form.is_valid())

    def test_invalid_student_form_major(self):
        data = self.valid_data.copy()
        data["major"] = "Math123"

        form = StudentForm(data=data)

        self.assertFalse(form.is_valid())

    def test_optional_fields_can_be_empty(self):
        data = self.valid_data.copy()
        data["grade"] = ""
        data["major"] = ""

        form = StudentForm(data=data)

        self.assertTrue(form.is_valid())


class StudentViewsTests(TestCase):
    """Tests for the Django student management views."""

    def setUp(self):
        self.student = Student.objects.create(
            name="John Doe",
            age=22,
            address="123 Main Street",
            grade="A",
            major="Computer Science",
        )

    def test_home_page_redirects_to_student_form(self):
        response = self.client.get(reverse("home"))

        self.assertRedirects(
            response,
            reverse("student_form"),
        )

    def test_student_list_page(self):
        response = self.client.get(
            reverse("student_list_view")
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "student/student_list.html",
        )
        self.assertContains(response, "John Doe")

    def test_student_creation_page(self):
        response = self.client.get(
            reverse("student_form")
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "student/student_form.html",
        )

    def test_create_student(self):
        data = {
            "name": "Jane Smith",
            "age": 21,
            "address": "456 Main Street",
            "grade": "B",
            "major": "Mathematics",
        }

        response = self.client.post(
            reverse("student_form"),
            data,
        )

        self.assertRedirects(
            response,
            reverse("student_list_view"),
        )

        self.assertTrue(
            Student.objects.filter(name="Jane Smith").exists()
        )

    def test_update_student(self):
        data = {
            "name": "John Updated",
            "age": 23,
            "address": "789 Main Street",
            "grade": "B",
            "major": "Physics",
        }

        response = self.client.post(
            reverse(
                "student_update",
                kwargs={"pk": self.student.pk},
            ),
            data,
        )

        self.assertRedirects(
            response,
            reverse("student_list_view"),
        )

        self.student.refresh_from_db()

        self.assertEqual(self.student.name, "John Updated")
        self.assertEqual(self.student.age, 23)

    def test_delete_confirmation_page(self):
        response = self.client.get(
            reverse(
                "student_delete",
                kwargs={"pk": self.student.pk},
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "student/delete_student.html",
        )

    def test_delete_student(self):
        response = self.client.post(
            reverse(
                "student_delete",
                kwargs={"pk": self.student.pk},
            )
        )

        self.assertRedirects(
            response,
            reverse("student_list_view"),
        )

        self.assertFalse(
            Student.objects.filter(pk=self.student.pk).exists()
        )

    def test_update_nonexistent_student_returns_404(self):
        response = self.client.get(
            reverse("student_update", kwargs={"pk": 99999})
        )

        self.assertEqual(response.status_code, 404)

    def test_delete_nonexistent_student_returns_404(self):
        response = self.client.get(
            reverse("student_delete", kwargs={"pk": 99999})
        )

        self.assertEqual(response.status_code, 404)


class StudentAPITests(APITestCase):
    """Tests for the Django REST Framework Student API."""

    def setUp(self):
        self.student = Student.objects.create(
            name="John Doe",
            age=22,
            address="123 Main Street",
            grade="A",
            major="Computer Science",
        )

        self.list_url = reverse("student-list")

    def test_api_list_students(self):
        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_api_retrieve_student(self):
        url = reverse(
            "student-detail",
            kwargs={"pk": self.student.pk},
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "John Doe")

    def test_api_create_student(self):
        data = {
            "name": "Jane Smith",
            "age": 21,
            "address": "456 Main Street",
            "grade": "B",
            "major": "Mathematics",
        }

        response = self.client.post(
            self.list_url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.assertTrue(
            Student.objects.filter(name="Jane Smith").exists()
        )

    def test_api_update_student(self):
        url = reverse(
            "student-detail",
            kwargs={"pk": self.student.pk},
        )

        data = {
            "name": "John Updated",
            "age": 23,
            "address": "789 Main Street",
            "grade": "B",
            "major": "Physics",
        }

        response = self.client.put(
            url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.student.refresh_from_db()

        self.assertEqual(self.student.name, "John Updated")

    def test_api_delete_student(self):
        url = reverse(
            "student-detail",
            kwargs={"pk": self.student.pk},
        )

        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        self.assertFalse(
            Student.objects.filter(pk=self.student.pk).exists()
        )

