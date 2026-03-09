from django.db import models
from django.utils import timezone


class SiteConfig(models.Model):
    """全站設定 — Singleton 模式，僅允許一筆資料"""
    site_name = models.CharField('網站名稱', max_length=100, default='台灣兒童資訊教育協會')
    logo = models.ImageField('Logo', upload_to='site/', blank=True, null=True)
    phone = models.CharField('聯絡電話', max_length=30, blank=True)
    email = models.EmailField('聯絡 Email', blank=True)
    address = models.CharField('地址', max_length=200, blank=True)
    registration_info = models.TextField('立案資訊', blank=True)
    facebook_url = models.URLField('Facebook', blank=True)
    instagram_url = models.URLField('Instagram', blank=True)
    youtube_url = models.URLField('YouTube', blank=True)
    line_url = models.URLField('LINE', blank=True)

    class Meta:
        verbose_name = '網站設定'
        verbose_name_plural = '網站設定'

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        # Singleton: 只允許一筆
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class HeroContent(models.Model):
    """首頁 Hero 區塊"""
    title = models.CharField('主標題', max_length=100, default='用程式點亮孩子的未來')
    subtitle = models.CharField('副標題', max_length=200, default='推動兒童資訊教育，連結學校與產業資源')
    cta_primary_text = models.CharField('主要 CTA 文字', max_length=50, default='了解協會')
    cta_primary_url = models.CharField('主要 CTA 連結', max_length=200, default='/about/')
    cta_secondary_text = models.CharField('次要 CTA 文字', max_length=50, default='查看活動')
    cta_secondary_url = models.CharField('次要 CTA 連結', max_length=200, default='/events/')
    background_image = models.ImageField('背景圖片', upload_to='hero/', blank=True, null=True)
    is_active = models.BooleanField('啟用', default=True)

    class Meta:
        verbose_name = 'Hero 區塊'
        verbose_name_plural = 'Hero 區塊'

    def __str__(self):
        return self.title


class AboutContent(models.Model):
    """協會介紹內容"""
    title = models.CharField('標題', max_length=100, default='我們是誰')
    summary = models.TextField('摘要介紹')
    full_content = models.TextField('完整內容', blank=True)
    background = models.TextField('成立背景', blank=True)
    core_values = models.TextField('核心價值', blank=True)
    organization = models.TextField('組織架構', blank=True)
    image = models.ImageField('介紹圖片', upload_to='about/', blank=True, null=True)

    class Meta:
        verbose_name = '協會介紹'
        verbose_name_plural = '協會介紹'

    def __str__(self):
        return self.title


class VisionMission(models.Model):
    """願景與使命"""
    TYPE_CHOICES = [
        ('vision', '願景'),
        ('mission', '使命'),
    ]
    type = models.CharField('類型', max_length=10, choices=TYPE_CHOICES)
    title = models.CharField('標題', max_length=100)
    summary = models.TextField('摘要')
    icon = models.CharField('Icon 名稱（Material Icons）', max_length=50, blank=True)
    order = models.PositiveIntegerField('排序', default=0)

    class Meta:
        verbose_name = '願景與使命'
        verbose_name_plural = '願景與使命'
        ordering = ['order']

    def __str__(self):
        return f'{self.get_type_display()} - {self.title}'


class Service(models.Model):
    """服務項目"""
    title = models.CharField('服務名稱', max_length=100)
    summary = models.TextField('摘要說明')
    icon = models.CharField('Icon 名稱', max_length=50, blank=True)
    image = models.ImageField('服務圖片', upload_to='services/', blank=True, null=True)
    stat_number = models.CharField('統計數字', max_length=50, blank=True, help_text='例如：2,000+')
    stat_label = models.CharField('統計說明', max_length=100, blank=True, help_text='例如：已培訓教師')
    url = models.CharField('連結', max_length=200, blank=True)
    order = models.PositiveIntegerField('排序', default=0)

    class Meta:
        verbose_name = '服務項目'
        verbose_name_plural = '服務項目'
        ordering = ['order']

    def __str__(self):
        return self.title


class EventType(models.Model):
    """活動類型"""
    COLOR_CHOICES = [
        ('sun', '黃色 (Sun)'),
        ('sky', '藍色 (Sky)'),
        ('mint', '綠色 (Mint)'),
        ('coral', '珊瑚紅 (Coral)'),
        ('lavender', '薰衣草紫 (Lavender)'),
    ]
    name = models.CharField('類型名稱', max_length=50)
    color = models.CharField('標籤顏色', max_length=20, choices=COLOR_CHOICES, default='sky')

    class Meta:
        verbose_name = '活動類型'
        verbose_name_plural = '活動類型'

    def __str__(self):
        return self.name


class Event(models.Model):
    """活動"""
    STATUS_CHOICES = [
        ('upcoming', '即將舉辦'),
        ('ongoing', '進行中'),
        ('ended', '已結束'),
    ]
    title = models.CharField('活動名稱', max_length=200)
    event_type = models.ForeignKey(EventType, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='活動類型')
    status = models.CharField('狀態', max_length=20, choices=STATUS_CHOICES, default='upcoming')
    summary = models.TextField('摘要')
    content = models.TextField('詳細內容', blank=True)
    image = models.ImageField('活動圖片', upload_to='events/', blank=True, null=True)
    date_start = models.DateField('開始日期')
    date_end = models.DateField('結束日期', blank=True, null=True)
    location = models.CharField('地點', max_length=200, blank=True)
    external_url = models.URLField('外部報名連結', blank=True)
    button_text = models.CharField('按鈕文字', max_length=50, blank=True, default='立即報名')
    created_at = models.DateTimeField('建立時間', auto_now_add=True)
    updated_at = models.DateTimeField('更新時間', auto_now=True)
    is_published = models.BooleanField('已發布', default=True)

    class Meta:
        verbose_name = '活動'
        verbose_name_plural = '活動'
        ordering = ['-date_start']

    def __str__(self):
        return self.title


class News(models.Model):
    """最新消息"""
    CATEGORY_CHOICES = [
        ('announcement', '公告'),
        ('activity', '活動'),
        ('media', '媒體報導'),
        ('teacher', '師資專欄'),
        ('other', '其他'),
    ]
    title = models.CharField('標題', max_length=200)
    category = models.CharField('分類', max_length=20, choices=CATEGORY_CHOICES, default='announcement')
    summary = models.TextField('摘要')
    content = models.TextField('內容')
    image = models.ImageField('封面圖', upload_to='news/', blank=True, null=True)
    published_at = models.DateTimeField('發布時間', default=timezone.now)
    is_published = models.BooleanField('已發布', default=True)
    created_at = models.DateTimeField('建立時間', auto_now_add=True)

    class Meta:
        verbose_name = '最新消息'
        verbose_name_plural = '最新消息'
        ordering = ['-published_at']

    def __str__(self):
        return self.title


class Certificate(models.Model):
    """證書資料"""
    STATUS_CHOICES = [
        ('active', '生效中'),
        ('expired', '已過期'),
        ('revoked', '已撤銷'),
    ]
    IDENTITY_CHOICES = [
        ('individual', '個人'),
        ('enterprise', '企業培訓'),
    ]
    certificate_id = models.CharField('證書查詢碼', max_length=50, unique=True, db_index=True)
    holder_name = models.CharField('持有人姓名', max_length=100)
    identity_type = models.CharField('身份別', max_length=20, choices=IDENTITY_CHOICES, default='individual')
    certificate_name = models.CharField('證書名稱', max_length=200)
    issuer = models.CharField('核發單位', max_length=100, default='台灣兒童資訊教育協會')
    organization = models.CharField('所屬機構', max_length=200, blank=True)
    issue_date = models.DateField('發證日期')
    effective_date = models.DateField('生效日期')
    expiry_date = models.DateField('到期日期', blank=True, null=True)
    status = models.CharField('狀態', max_length=20, choices=STATUS_CHOICES, default='active')
    certificate_image = models.ImageField('證書圖片', upload_to='certificates/', blank=True, null=True)
    created_at = models.DateTimeField('建立時間', auto_now_add=True)

    class Meta:
        verbose_name = '證書'
        verbose_name_plural = '證書'

    def __str__(self):
        return f'{self.certificate_id} - {self.holder_name}'


class LionCupSignup(models.Model):
    """大獅盃 Landing Page 報名資料"""
    GRADE_CHOICES = [
        ('grade_3', '國小三年級'),
        ('grade_4', '國小四年級'),
        ('grade_5', '國小五年級'),
        ('grade_6', '國小六年級'),
    ]
    GROUP_CHOICES = [
        ('ability', '能力組'),
        ('animation', '動畫組'),
        ('game', '遊戲組'),
    ]

    parent_name = models.CharField('家長姓名', max_length=100)
    parent_phone = models.CharField('家長手機', max_length=30)
    parent_email = models.EmailField('家長信箱')
    student_name = models.CharField('孩子姓名', max_length=100)
    student_grade = models.CharField('孩子年級', max_length=20, choices=GRADE_CHOICES)
    preferred_group = models.CharField('參賽組別', max_length=20, choices=GROUP_CHOICES)
    note = models.TextField('備註', blank=True)
    source = models.CharField('來源', max_length=50, default='lion_cup_landing')
    created_at = models.DateTimeField('建立時間', auto_now_add=True)

    class Meta:
        verbose_name = '大獅盃報名'
        verbose_name_plural = '大獅盃報名'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.student_name} - {self.get_preferred_group_display()}'


class ContactMessage(models.Model):
    """聯絡表單訊息"""
    name = models.CharField('姓名', max_length=100)
    email = models.EmailField('Email')
    phone = models.CharField('電話', max_length=30, blank=True)
    subject = models.CharField('主旨', max_length=200)
    message = models.TextField('訊息內容')
    created_at = models.DateTimeField('送出時間', auto_now_add=True)
    is_read = models.BooleanField('已讀', default=False)

    class Meta:
        verbose_name = '聯絡訊息'
        verbose_name_plural = '聯絡訊息'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'
