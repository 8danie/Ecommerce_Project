from django.db import migrations
from django.core.management.sql import emit_post_migrate_signal

def create_groups(apps, schema_migration):
    emit_post_migrate_signal(verbosity=1, interactive=False, db="default")

    User = apps.get_model("Ecommerce", "User")
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")

    add_product = Permission.objects.get(codename="add_product")
    change_product = Permission.objects.get(codename="change_product")
    delete_product = Permission.objects.get(codename="delete_product")
    view_product = Permission.objects.get(codename="view_product")

    seller_permissions = [
        add_product,
        change_product,
        delete_product,
        view_product,
    ]

    customer_permissions = [
        view_product,
    ]

    sellers = Group(name="sellers")
    sellers.save()
    sellers.permissions.set(seller_permissions)

    customers = Group(name="customers")
    customers.save()
    customers.permissions.set(customer_permissions)
    
    admin = Group(name="admin")
    admin.save()
    
    permissions = Permission.objects.all()
    for permission in permissions:
	     admin.permissions.add(permission)

    for user in User.objects.all():
        if user.role == "CR":
            customers.user_set.add(user)
        if user.role == "SR":
            sellers.user_set.add(user)
        else:
           admin.user_set.add(user)


class Migration(migrations.Migration):

    dependencies = [
        ("Ecommerce", "0006_alter_category_departement"),
    ]

    operations = [
        migrations.RunPython(create_groups),
    ]