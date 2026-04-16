from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views
urlpatterns=[
  path('',views.index,name='index'),
  path('products/',views.admin,name='products'),
  path('addproduct/',views.add_product,name='addproduct'),
  path('update/<int:id>/',views.update_product,name='update'),
  path('delete/<int:id>/',views.delete_product,name='delete'),
  path('register/',views.register_user,name='register'),
  path('login/',views.login_user,name='login'),
  path('logout/',views.logout_user,name='logout'),
  path('user/',views.user_dashboard,name='user'),
]
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)