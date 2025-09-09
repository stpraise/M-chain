from django.contrib import admin
from .models import Farmer, CaneDelivery, SmartContractRecord

admin.site.register(Farmer)
admin.site.register(CaneDelivery)
admin.site.register(SmartContractRecord)
