from django.contrib import messages
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from .forms import RegisterForm,NewsForm
from .models import NewsAnalysis
from .gemini_service import analyze_with_gemini,GeminiAnalysisError
def home(request): return render(request,"detector/home.html")
def register(request):
    if request.user.is_authenticated: return redirect("dashboard")
    form=RegisterForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        user=form.save(); login(request,user); return redirect("dashboard")
    return render(request,"detector/form.html",{"form":form,"heading":"Create your account","button":"Register","other":"Already registered?","other_url":"/login/","other_label":"Sign in"})
def user_login(request):
    if request.user.is_authenticated: return redirect("dashboard")
    form=AuthenticationForm(request,data=request.POST or None)
    if request.method=="POST" and form.is_valid(): login(request,form.get_user()); return redirect("dashboard")
    return render(request,"detector/form.html",{"form":form,"heading":"Welcome back","button":"Sign in","other":"New here?","other_url":"/register/","other_label":"Create an account"})
@require_POST
def user_logout(request): logout(request); return redirect("home")
@login_required
def dashboard(request):
    qs=NewsAnalysis.objects.filter(user=request.user)
    return render(request,"detector/dashboard.html",{"analyses":qs[:6],"total":qs.count(),"credible":qs.filter(verdict="likely_credible").count(),"misleading":qs.filter(verdict="likely_misleading").count()})
@login_required
def analyze_news(request):
    form=NewsForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        d=form.cleaned_data
        try:
            result=analyze_with_gemini(d["headline"],d["article_text"],d["source_url"])
            obj=NewsAnalysis.objects.create(user=request.user,headline=d["headline"],article_text=d["article_text"],source_url=d["source_url"],**result)
            return redirect("result",pk=obj.pk)
        except GeminiAnalysisError as e: messages.error(request,str(e))
    return render(request,"detector/analyze.html",{"form":form})
@login_required
def history(request): return render(request,"detector/history.html",{"analyses":NewsAnalysis.objects.filter(user=request.user)})
@login_required
def result_detail(request,pk): return render(request,"detector/result.html",{"record":get_object_or_404(NewsAnalysis,pk=pk,user=request.user)})
