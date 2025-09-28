from django.contrib import admin

from plans.models import Plan, PlanDocFile, PlanDocLink, PlanDocImage


class PlanDocFileInline(admin.TabularInline):
    model = PlanDocFile
    extra = 1


class PlanDocImageInline(admin.TabularInline):
    model = PlanDocImage
    extra = 1


class PlanDocLinkInline(admin.TabularInline):
    model = PlanDocLink
    extra = 1


class PlanAdmin(admin.ModelAdmin):
    inlines = [PlanDocFileInline, PlanDocImageInline, PlanDocLinkInline]

    list_display = ("title", "user", "department", "is_done", "is_delete")
    search_fields = ("title", "user", "department")
    list_filter = ("is_done", "department", "user")

    fieldsets = (
        (
            None, {
                'fields': (
                    "title",
                    "description",
                    "user",
                    "department"
                )
            },
        ),
        (
            "Detail", {
                "fields": (
                    "start_date",
                    "end_date",
                    "priority",
                    "parent_task",
                    "is_done"
                )
            },
        ),
        (
            "Policy", {
                "fields": (
                    "is_active",
                    "is_delete",
                )
            }
        )
    )

    def get_queryset(self, request):
        return Plan.all_plans.all()


admin.site.register(Plan, PlanAdmin)
admin.site.register(PlanDocFile)
admin.site.register(PlanDocImage)
admin.site.register(PlanDocLink)
