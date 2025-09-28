from django_jalali.db import models as jmodels

from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
from django.db.models import Q, F, CheckConstraint
from django.shortcuts import reverse

from access_control.models import Department
from plans.manager import PlanManager


User = get_user_model()


class PlanPriority(models.TextChoices):
    CRITICAL = "CR", _("critical")
    HIGH = "HI", _("high")
    MEDIUM = "ME", _("medium")
    LOW = "LO", _("low")
    OPTIONAL = "OP", _("optional")


class Plan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='plans')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, null=True, blank=True, related_name='plans')

    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)

    start_date = jmodels.jDateTimeField(null=True, blank=True)
    end_date = jmodels.jDateTimeField(null=True, blank=True)
    priority = models.CharField(max_length=2, choices=PlanPriority.choices, default=PlanPriority.LOW)

    is_active = models.BooleanField(default=True)
    is_done = models.BooleanField(default=False)
    parent_task = models.ForeignKey("self", null=True, blank=True, on_delete=models.CASCADE)

    is_delete = models.BooleanField(default=False)

    objects = PlanManager()
    all_plans = models.Manager()

    class Meta:
        constraints = [
            CheckConstraint(
                check=(
                        (Q(user__isnull=False) & Q(department__isnull=True)) |
                        (Q(user__isnull=True) & Q(department__isnull=False))
                ),
                name="only_one_of_user_or_Department",
            ),
            CheckConstraint(
                check=(
                        Q(start_date__isnull=True, end_date__isnull=True) |
                        Q(start_date__isnull=False, end_date__isnull=False)
                ),
                name="start_and_end_date_together"
            ),
            CheckConstraint(
                check=Q(end_date__gt=F("start_date")),
                name="end_date_greater_than_start_date"
            )

        ]

    def clean(self):
        # check only user or department set
        if self.user and self.department:
            raise ValidationError("only one of 'user' or 'department' can be set.")

        # check own of the user and department set
        if not self.user and not self.department:
            raise ValidationError("either 'user' or 'department' must be set.")

        # check start_date and end_date must set together
        if (self.start_date and not self.end_date) or (self.end_date and not self.start_date):
            raise ValidationError("Both 'start_date' or 'end_date' must be set together.")

        # check end_date greater than start_date
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError("'start_date' must be before 'end_date'")

    def get_absolute_url(self):
        return reverse("plans:detail", args=[str(self.id)])

    def __str__(self):
        return f"{self.user if self.user else self.department} - {self.title} - {self.priority}"


def plan_doc_images_directory_path(instance, filename):
    return f'plan/doc/images/{instance.pk}-{filename}'


def plan_doc_fires_directory_path(instance, filename):
    return f'plan/doc/files/{instance.pk}-{filename}'


# ------------------------------------ Doc ------------------------------------#

class PlanDocAbstract(models.Model):
    plan_doc = models.ForeignKey(Plan, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)

    class Meta:
        abstract = True


class PlanDocImage(PlanDocAbstract):
    image = models.ImageField(upload_to=plan_doc_images_directory_path)

    def __str__(self):
        return f"{self.title} - {self.image.name}"


class PlanDocFile(PlanDocAbstract):
    file = models.FileField(upload_to=plan_doc_fires_directory_path)

    def __str__(self):
        return f"{self.title} - {self.file.name}"


class PlanDocLink(PlanDocAbstract):
    link = models.URLField()

    def __str__(self):
        return f"{self.title} - {self.link}"
