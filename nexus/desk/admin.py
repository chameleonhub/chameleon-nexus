from django.contrib import admin
from django.db.models import Count

from nexus.desk.models import ModuleType


@admin.register(ModuleType)
class ModuleTypeAdmin(admin.ModelAdmin):
    """
    BAHIS-desk recognises module types by their numeric id (its `MenuItemTypes` enum: form=1, list=2,
    module=3, iframe=4, submitted=5, dashboard=6), and parts of this app match them by title ("List",
    "Container", "Dashboard"), so the id is shown and a new type only has an effect once BAHIS-desk
    knows its id.
    """

    list_display = ("id", "title", "module_count", "modified_at")
    list_display_links = ("id", "title")
    search_fields = ("title",)
    ordering = ("id",)
    readonly_fields = ("id", "created_at", "modified_at")
    fields = ("id", "title", "created_at", "modified_at")

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_module_count=Count("module"))

    @admin.display(description="Modules", ordering="_module_count")
    def module_count(self, obj):
        return obj._module_count

    def has_delete_permission(self, request, obj=None):
        # Module.module_type is on_delete=CASCADE: deleting a type still in use would silently delete
        # every module of that type along with it.
        if obj is not None and obj.module_set.exists():
            return False
        return super().has_delete_permission(request, obj)

    def get_actions(self, request):
        # The bulk "delete selected" action checks permission without an object, which would bypass the
        # in-use check above - unused types can still be deleted one at a time from their own page.
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions
