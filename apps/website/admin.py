from django.contrib import admin
from .models import (
    SiteConfig, HeroContent, AboutContent, VisionMission,
    Service, EventType, Event, News, Certificate, LionCupSignup, ContactMessage
)

@admin.register(EventType)
class EventTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'color')


@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'phone', 'email')

    def has_add_permission(self, request):
        # Singleton：只允許一筆
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroContent)
class HeroContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)


@admin.register(AboutContent)
class AboutContentAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(VisionMission)
class VisionMissionAdmin(admin.ModelAdmin):
    list_display = ('type', 'title', 'order')
    list_editable = ('order',)
    list_filter = ('type',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'stat_number', 'stat_label', 'order')
    list_editable = ('order',)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_type', 'status', 'date_start', 'is_published')
    list_filter = ('event_type', 'status', 'is_published')
    search_fields = ('title',)
    list_editable = ('status', 'is_published')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_at', 'is_published')
    list_filter = ('category', 'is_published')
    search_fields = ('title',)
    list_editable = ('is_published',)


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('certificate_id', 'holder_name', 'certificate_name', 'status', 'issue_date')
    list_filter = ('status', 'identity_type')
    search_fields = ('certificate_id', 'holder_name', 'certificate_name')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'email', 'created_at', 'is_read')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject')
    list_editable = ('is_read',)
    readonly_fields = ('name', 'email', 'phone', 'subject', 'message', 'created_at')

    def has_add_permission(self, request):
        return False


@admin.register(LionCupSignup)
class LionCupSignupAdmin(admin.ModelAdmin):
    list_display = (
        'student_name', 'student_grade', 'preferred_group',
        'parent_name', 'parent_phone', 'created_at'
    )
    list_filter = ('student_grade', 'preferred_group', 'source')
    search_fields = ('student_name', 'parent_name', 'parent_phone', 'parent_email')
    readonly_fields = (
        'parent_name', 'parent_phone', 'parent_email', 'student_name',
        'student_grade', 'preferred_group', 'note', 'source', 'created_at'
    )

    def has_add_permission(self, request):
        return False
