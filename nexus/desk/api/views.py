from rest_framework import viewsets

from nexus.desk.api.serializers import ModuleSerializer, ModuleTypeSerializer, WorkflowSerializer
from nexus.desk.models import ModuleType, Workflow
from nexus.desk.utils import get_modules_for_user
from nexus.permissions.permissions import IsSuperUserOrReadOnly


class ModuleTypeViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows ModuleTypes to be viewed or edited.
    """

    queryset = ModuleType.objects.all().order_by("id")
    serializer_class = ModuleTypeSerializer
    permission_classes = [IsSuperUserOrReadOnly]


class ModuleViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Modules to be viewed or edited.
    """

    serializer_class = ModuleSerializer
    permission_classes = [IsSuperUserOrReadOnly]

    def get_queryset(self):
        return get_modules_for_user(self.request)


class WorkflowViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Workflows to be viewed or edited.
    """

    queryset = Workflow.objects.all().order_by("id")
    serializer_class = WorkflowSerializer
    permission_classes = [IsSuperUserOrReadOnly]
