from django.contrib import admin
from .models import (
    User,
    Society,
    Block,
    Flat,
    Member,
    Contact,
    Payment
)

admin.site.register(User)
admin.site.register(Society)
admin.site.register(Block)
admin.site.register(Flat)
admin.site.register(Member)
admin.site.register(Contact)
admin.site.register(Payment)