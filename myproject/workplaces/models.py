from datetime import date

from django.core.exceptions import ValidationError
from django.db import models

from employees.models import EmployeeProfile


def validate_no_adjacent_dev_tester(instance):
    if not instance.employee:
        return

    dev_names = ["бэкенд", "фронтенд", "fullstack", "backend", "frontend"]
    tester_names = ["тестирование", "tester", "testing"]

    is_dev = instance.employee.skills.filter(name__in=dev_names).exists()
    is_tester = instance.employee.skills.filter(name__in=tester_names).exists()

    if not (is_dev or is_tester):
        return

    try:
        current_table = int(instance.desk_number)
    except ValueError:
        return

    adjacent_tables = [current_table - 1, current_table + 1]

    adjacent_dev = EmployeeProfile.objects.filter(
        workplace__desk_number__in=adjacent_tables,
        skills__name__in=dev_names,
    ).distinct().exists()

    adjacent_tester = EmployeeProfile.objects.filter(
        workplace__desk_number__in=adjacent_tables,
        skills__name__in=tester_names,
    ).distinct().exists()

    if (is_dev and adjacent_tester) or (is_tester and adjacent_dev):
        raise ValidationError(
            "Разработчики и тестировщики не могут сидеть за соседними столами."
        )


class Workplace(models.Model):
    desk_number = models.CharField(
        max_length=10,
        unique=True,
        verbose_name="Номер стола",
    )
    employee = models.OneToOneField(
        EmployeeProfile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="workplace",
        verbose_name="Сотрудник",
    )
    hire_date = models.DateField(
        default=date.today,
        verbose_name="Дата приёма на работу",
    )

    @property
    def experience_in_days(self) -> int:
        today = date.today()
        return (today - self.hire_date).days

    def clean(self):
        super().clean()
        if self.employee:
            validate_no_adjacent_dev_tester(self)

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Стол {self.desk_number}"

    class Meta:
        verbose_name = "Рабочее место"
        verbose_name_plural = "Рабочие места"
        ordering = ("desk_number",)
        permissions = [
            ("move_employee", "Can move employee between workplaces"),
        ]