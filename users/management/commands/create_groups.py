from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission

class Command(BaseCommand):
    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Users')
        codename = ['add_client', 'view_client', 'change_client', 'delete_client',
                    'add_message', 'view_message', 'change_message','delete_message',
                    'add_mailing', 'view_mailing', 'change_mailing', 'delete_mailing',
                    'can_view_statistics']
        permissions = Permission.objects.filter(codename__in=codename)
        group.permissions.set(permissions)
        self.stdout.write(self.style.SUCCESS('Группа Users успешно создана'))

        group, created = Group.objects.get_or_create(name='Managers')
        codename = ['view_client', 'view_message', 'view_mailing','view_customuser', 'can_disable_mailing', 'can_block_user']
        permissions = Permission.objects.filter(codename__in=codename)
        group.permissions.set(permissions)
        self.stdout.write(self.style.SUCCESS('Группа Managers успешно создана'))