from django.contrib import admin
from django.urls import path
from detector import views
urlpatterns = [path("admin/",admin.site.urls),path("",views.home,name="home"),path("register/",views.register,name="register"),path("login/",views.user_login,name="login"),path("logout/",views.user_logout,name="logout"),path("dashboard/",views.dashboard,name="dashboard"),path("analyze/",views.analyze_news,name="analyze"),path("history/",views.history,name="history"),path("result/<int:pk>/",views.result_detail,name="result")]
