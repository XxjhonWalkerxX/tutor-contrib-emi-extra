from tutor import hooks

@hooks.Filters.ENV_TEMPLATE_VARIABLES.add()
def _vars(context):
    context["EMI_EXTRA_SECRET"] = "{{ EMI_EXTRA_SECRET }}"
    return context

hooks.Filters.ENV_PATCHES.add_items([
    ("openedx-common-settings",
"""
# === EMI EXTRA BEGIN ===
INSTALLED_APPS += ["openedx_emi_extra"]

import os
EMI_EXTRA_SECRET = os.environ.get("EMI_EXTRA_SECRET", "")

from django.urls import include, path
try:
    LMS_ROOT_URLCONF
except NameError:
    pass
else:
    LMS_ROOT_URLCONF.urlpatterns += [
        path("emi/api/", include("openedx_emi_extra.urls")),
    ]
# === EMI EXTRA END ===
"""),
])
