from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.db import connection
from .models import Student

class StudentTest(TestCase):

    def test_student_table_exists(self):

        table_name = Student._meta.db_table

        tables = connection.introspection.table_names()

        self.assertIn(table_name, tables)