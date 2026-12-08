from django.urls import path
from .views import * 

app_name="user_panel_module"
urlpatterns=[

    path('',UserPanelModulePage.as_view(),name='user-panel'),
    path('edit-profile-user/',EditProfileUserView.as_view(),name='edit-profile'),
    path('change-password/',ChangePasswordView.as_view(),name='change-password'),

]







