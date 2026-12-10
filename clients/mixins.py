class OwnerMixin:
    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.groups.filter(name='Managers').exists() or self.request.user.is_superuser:
            return queryset
        return queryset.filter(owner=self.request.user)