from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.urls import reverse
from .models import (
    SiteConfig, HeroContent, AboutContent, VisionMission,
    Service, Event, News, Certificate
)
from .forms import ContactForm, CertificateSearchForm, LionCupSignupForm


def _get_site_config():
    """取得全站設定（共用 context）"""
    return SiteConfig.load()


def index(request):
    """首頁"""
    site = _get_site_config()
    hero = HeroContent.objects.filter(is_active=True).first()
    about = AboutContent.objects.first()
    visions = VisionMission.objects.all()
    services = Service.objects.all()
    events = Event.objects.filter(is_published=True)[:5]
    news = News.objects.filter(is_published=True)[:5]

    context = {
        'site': site,
        'hero': hero,
        'about': about,
        'visions': visions,
        'services': services,
        'events': events,
        'news_list': news,
    }
    return render(request, 'website/index.html', context)


def about(request):
    """關於協會"""
    site = _get_site_config()
    about_content = AboutContent.objects.first()
    visions = VisionMission.objects.all()

    context = {
        'site': site,
        'about': about_content,
        'visions': visions,
    }
    return render(request, 'website/about.html', context)


def events(request):
    """活動列表"""
    site = _get_site_config()
    event_list = Event.objects.filter(is_published=True)

    # 支援類型篩選
    event_type = request.GET.get('type')
    if event_type:
        type_map = {
            'lion_cup': '大獅盃',
            'training': '師資培訓',
            'seminar': '教學研討會',
            'other': '其他',
        }
        if event_type.isdigit():
            event_list = event_list.filter(event_type_id=int(event_type))
        else:
            event_type_name = type_map.get(event_type, event_type)
            event_list = event_list.filter(event_type__name=event_type_name)

    context = {
        'site': site,
        'events': event_list,
    }
    return render(request, 'website/events.html', context)


def event_detail(request, pk):
    """活動詳細頁"""
    site = _get_site_config()
    event = get_object_or_404(Event, pk=pk, is_published=True)

    context = {
        'site': site,
        'event': event,
    }
    return render(request, 'website/event_detail.html', context)


def lion_cup_landing(request):
    """大獅盃 Landing Page"""
    site = _get_site_config()
    form = LionCupSignupForm()

    if request.method == 'POST':
        form = LionCupSignupForm(request.POST)
        if form.is_valid():
            signup = form.save(commit=False)
            signup.source = 'lion_cup_landing'
            signup.save()
            messages.success(request, '報名已送出，我們將盡快與您聯繫。')
            return redirect(f"{reverse('website:lion_cup_landing')}#signup-form")
        messages.error(request, '表單資料有誤，請確認後再送出。')

    context = {
        'site': site,
        'form': form,
    }
    return render(request, 'website/lion_cup_landing.html', context)


def news_list(request):
    """最新消息列表"""
    site = _get_site_config()
    news = News.objects.filter(is_published=True)

    # 支援分類篩選
    category = request.GET.get('category')
    if category:
        category_map = {
            'announcement': '公告',
            'activity': '活動',
            'media': '媒體報導',
            'teacher': '師資專欄',
            'other': '其他',
        }
        if category in category_map:
            news = news.filter(category=category)
        else:
            for key, label in category_map.items():
                if category == label:
                    news = news.filter(category=key)
                    break

    context = {
        'site': site,
        'news_list': news,
    }
    return render(request, 'website/news_list.html', context)


def news_detail(request, pk):
    """新聞詳細頁"""
    site = _get_site_config()
    news = get_object_or_404(News, pk=pk, is_published=True)

    context = {
        'site': site,
        'news': news,
    }
    return render(request, 'website/news_detail.html', context)


def certificate_verify(request):
    """證書查詢"""
    site = _get_site_config()
    form = CertificateSearchForm()
    certificate = None
    searched = False

    if request.method == 'GET' and 'certificate_id' in request.GET:
        form = CertificateSearchForm(request.GET)
        searched = True
        if form.is_valid():
            cert_id = form.cleaned_data['certificate_id'].strip()
            try:
                certificate = Certificate.objects.get(certificate_id=cert_id)
            except Certificate.DoesNotExist:
                certificate = None

    context = {
        'site': site,
        'form': form,
        'certificate': certificate,
        'searched': searched,
    }
    return render(request, 'website/certificate.html', context)


def contact(request):
    """聯絡我們"""
    site = _get_site_config()
    form = ContactForm()
    success = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '感謝您的來信，我們會盡快回覆！')
            success = True
            form = ContactForm()  # 清空表單

    context = {
        'site': site,
        'form': form,
        'success': success,
    }
    return render(request, 'website/contact.html', context)
