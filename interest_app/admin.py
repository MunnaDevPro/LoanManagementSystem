from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum
from datetime import date
from .models import main_settings, interest_rate, member_management, collection_system

DARK_MODE = True

class ModernAdminMixin:
    class Media:
        css = {
            'all': (
                'admin/css/modern_admin_dark.css' if DARK_MODE else 'admin/css/modern_admin.css',
            )
        }


@admin.register(main_settings)
class MainSettingsAdmin(ModernAdminMixin, admin.ModelAdmin):
    list_display = ('settings_title', 'members_display', 'outstanding_display', 
                    'collection_display', 'today_collection_display', 'cash_display')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Overview Statistics', {
            'fields': ('total_members', 'total_outstanding_loan'),
            'classes': ('modern-fieldset',),
            'description': 'General statistics overview'
        }),
        ('Collection Information', {
            'fields': ('total_collection', 'today_collection', 'today_cash_in_hand'),
            'classes': ('modern-fieldset',)
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse', 'modern-fieldset',)
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one settings instance
        return not main_settings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Prevent deletion of settings
        return False
    
    def settings_title(self, obj):
        return format_html(
            '<div style="display: flex; align-items: center;">'
            '<div style="width: 44px; height: 44px; border-radius: 12px; '
            'background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%); '
            'display: flex; align-items: center; justify-content: center; '
            'color: white; font-weight: 700; margin-right: 14px; '
            'box-shadow: 0 2px 8px rgba(139, 92, 246, 0.3); font-size: 16px;">⚙️</div>'
            '<div><strong style="color: #1f2937; font-size: 15px;">System Settings</strong></div></div>'
        )
    settings_title.short_description = 'Configuration'
    
    def members_display(self, obj):
        return format_html(
            '<span style="background: #eff6ff; color: #1e40af; '
            'padding: 8px 18px; border-radius: 10px; font-weight: 700; '
            'border: 1.5px solid #bfdbfe; font-size: 14px;">{}</span>',
            obj.total_members
        )
    members_display.short_description = 'Total Members'
    
    def outstanding_display(self, obj):
        return format_html(
            '<span style="color: #ef4444; font-weight: 600; font-size: 14px;">৳ {:,.2f}</span>',
            obj.total_outstanding_loan
        )
    outstanding_display.short_description = 'Outstanding Loan'
    
    def collection_display(self, obj):
        return format_html(
            '<span style="color: #10b981; font-weight: 600; font-size: 14px;">৳ {:,.2f}</span>',
            obj.total_collection
        )
    collection_display.short_description = 'Total Collection'
    
    def today_collection_display(self, obj):
        return format_html(
            '<span style="background: #f0fdf4; color: #166534; '
            'padding: 6px 14px; border-radius: 10px; font-weight: 600; '
            'border: 1.5px solid #86efac; font-size: 13px;">৳ {:,.2f}</span>',
            obj.today_collection
        )
    today_collection_display.short_description = 'Today Collection'
    
    def cash_display(self, obj):
        return format_html(
            '<span style="background: #fef3c7; color: #92400e; '
            'padding: 6px 14px; border-radius: 10px; font-weight: 600; '
            'border: 1.5px solid #fcd34d; font-size: 13px;">৳ {:,.2f}</span>',
            obj.today_cash_in_hand
        )
    cash_display.short_description = 'Cash in Hand'


@admin.register(interest_rate)
class InterestRateAdmin(ModernAdminMixin, admin.ModelAdmin):
    list_display = ('rate_display', 'description_preview', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('description',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Rate Information', {
            'fields': ('rate', 'description'),
            'classes': ('modern-fieldset',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse', 'modern-fieldset',)
        }),
    )
    
    def rate_display(self, obj):
        return format_html(
            '<span style="background: #eff6ff; color: #1e40af; '
            'padding: 8px 18px; border-radius: 10px; font-weight: 700; '
            'border: 1.5px solid #bfdbfe; font-size: 14px;">'
            '{}%</span>',
            obj.rate
        )
    rate_display.short_description = 'Interest Rate'
    
    def description_preview(self, obj):
        if obj.description:
            preview = obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
            return format_html('<span style="color: #666;">{}</span>', preview)
        return '-'
    description_preview.short_description = 'Description'


@admin.register(member_management)
class MemberManagementAdmin(ModernAdminMixin, admin.ModelAdmin):
    list_display = ('member_profile', 'phone', 'national_id_display', 'loan_amount_display', 
                    'loan_type_badge', 'duration_display', 'status_badge', 'loan_progress')
    list_filter = ('is_active', 'loan_type', 'loan_submit_duration_type', 'loan_start_date', 
                   'interest_rate', 'created_at')
    search_fields = ('name', 'phone', 'national_id', 'address')
    readonly_fields = ('created_at', 'updated_at', 'loan_summary_display', 'payment_progress_bar')
    date_hierarchy = 'loan_start_date'
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'phone', 'address', 'photo', 'national_id'),
            'classes': ('modern-fieldset',),
            'description': 'Member personal details'
        }),
        ('Nominee Information', {
            'fields': ('nominie_name', 'nominie_relation', 'nominie_phone', 'nominie_national_id'),
            'classes': ('modern-fieldset', 'collapse'),
            'description': 'Nominee details for the member'
        }),
        ('Loan Configuration', {
            'fields': ('interest_rate', 'loan_type', 'loan_amount', 'loan_submit_duration_type', 
                      'loan_start_date', 'loan_end_date'),
            'classes': ('modern-fieldset',)
        }),
        ('Installment Details', {
            'fields': ('monthly_installment', 'weekly_installment'),
            'classes': ('modern-fieldset',)
        }),
        ('Loan Tracking', {
            'fields': ('total_loan', 'paid_loan', 'due_loan', 'total_paid', 'total_due', 
                      'loan_summary_display', 'payment_progress_bar'),
            'classes': ('modern-fieldset',)
        }),
        ('Status & Notifications', {
            'fields': ('is_active', 'load_submit_day_message', 'loan_status'),
            'classes': ('modern-fieldset',)
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse', 'modern-fieldset',)
        }),
    )
    
    def member_profile(self, obj):
        initial = obj.name[0].upper() if obj.name else '?'
        return format_html(
            '<div style="display: flex; align-items: center;">'
            '<div style="width: 44px; height: 44px; border-radius: 12px; '
            'background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%); '
            'display: flex; align-items: center; justify-content: center; '
            'color: white; font-weight: 700; margin-right: 14px; '
            'box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3); font-size: 16px;">{}</div>'
            '<div><strong style="color: #1f2937; font-size: 15px;">{}</strong></div></div>',
            initial, obj.name
        )
    member_profile.short_description = 'Member'
    
    def national_id_display(self, obj):
        if obj.national_id:
            return format_html(
                '<span style="font-family: monospace; color: #64748b; '
                'background: #f8fafc; padding: 4px 10px; border-radius: 6px; '
                'font-size: 12px; border: 1px solid #e2e8f0;">{}</span>',
                obj.national_id
            )
        return format_html('<span style="color: #cbd5e1;">Not provided</span>')
    national_id_display.short_description = 'National ID'
    
    def loan_amount_display(self, obj):
        return format_html(
            '<span style="color: #10b981; font-weight: 700; font-size: 15px;">৳ {:,.2f}</span>',
            obj.loan_amount
        )
    loan_amount_display.short_description = 'Loan Amount'
    
    def loan_type_badge(self, obj):
        if obj.loan_type == 'monthly':
            bg_color = '#eff6ff'
            text_color = '#1e40af'
            border_color = '#93c5fd'
            label = 'Monthly'
        elif obj.loan_type == 'weekly':
            bg_color = '#f0fdf4'
            text_color = '#166534'
            border_color = '#86efac'
            label = 'Weekly'
        else:
            bg_color = '#f8fafc'
            text_color = '#64748b'
            border_color = '#e2e8f0'
            label = 'Not Set'
        
        return format_html(
            '<span style="background: {}; color: {}; padding: 6px 14px; '
            'border-radius: 10px; font-size: 12px; font-weight: 700; '
            'border: 1.5px solid {}; text-transform: uppercase; '
            'letter-spacing: 0.05em;">{}</span>',
            bg_color, text_color, border_color, label
        )
    loan_type_badge.short_description = 'Loan Type'
    
    def duration_display(self, obj):
        if obj.loan_submit_duration_type:
            duration_map = {3: '3 Months', 6: '6 Months', 12: '1 Year'}
            duration_text = duration_map.get(int(obj.loan_submit_duration_type), 
                                            f'{obj.loan_submit_duration_type} Months')
            return format_html(
                '<span style="background: #f8fafc; padding: 6px 14px; '
                'border-radius: 10px; color: #475569; font-weight: 600; '
                'border: 1.5px solid #e2e8f0; font-size: 13px;">{}</span>',
                duration_text
            )
        return '-'
    duration_display.short_description = 'Duration'
    
    def status_badge(self, obj):
        if obj.is_active:
            status = 'Active'
            bg_color = '#f0fdf4'
            text_color = '#166534'
            border_color = '#86efac'
        else:
            status = 'Inactive'
            bg_color = '#fef2f2'
            text_color = '#991b1b'
            border_color = '#fca5a5'
        
        return format_html(
            '<span style="background: {}; color: {}; padding: 6px 14px; '
            'border-radius: 10px; font-size: 12px; font-weight: 700; '
            'border: 1.5px solid {}; text-transform: uppercase; '
            'letter-spacing: 0.05em;">{}</span>',
            bg_color, text_color, border_color, status
        )
    status_badge.short_description = 'Status'
    
    def loan_progress(self, obj):
        if obj.total_loan > 0:
            percentage = (obj.paid_loan / obj.total_loan) * 100
            return format_html(
                '<div style="width: 120px;">'
                '<div style="background: #e2e8f0; height: 8px; border-radius: 10px; overflow: hidden;">'
                '<div style="background: linear-gradient(90deg, #10b981 0%, #059669 100%); '
                'width: {}%; height: 100%; transition: width 0.3s;"></div></div>'
                '<span style="font-size: 11px; color: #64748b; margin-top: 4px; display: block;">'
                '{}/{} paid</span></div>',
                percentage, obj.paid_loan, obj.total_loan
            )
        return '-'
    loan_progress.short_description = 'Progress'
    
    def loan_summary_display(self, obj):
        return format_html(
            '<div style="background: #f8fafc; padding: 20px; border-radius: 12px; '
            'border: 2px solid #e2e8f0;">'
            '<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">'
            '<div><strong style="color: #64748b; font-size: 12px;">Total Paid:</strong><br>'
            '<span style="color: #10b981; font-size: 18px; font-weight: 700;">৳ {:,.2f}</span></div>'
            '<div><strong style="color: #64748b; font-size: 12px;">Total Due:</strong><br>'
            '<span style="color: #ef4444; font-size: 18px; font-weight: 700;">৳ {:,.2f}</span></div>'
            '<div><strong style="color: #64748b; font-size: 12px;">Paid Installments:</strong><br>'
            '<span style="color: #3b82f6; font-size: 18px; font-weight: 700;">{}</span></div>'
            '<div><strong style="color: #64748b; font-size: 12px;">Due Installments:</strong><br>'
            '<span style="color: #f59e0b; font-size: 18px; font-weight: 700;">{}</span></div>'
            '</div></div>',
            obj.total_paid, obj.total_due, obj.paid_loan, obj.due_loan
        )
    loan_summary_display.short_description = 'Loan Summary'
    
    def payment_progress_bar(self, obj):
        if obj.total_loan > 0:
            percentage = (obj.paid_loan / obj.total_loan) * 100
            return format_html(
                '<div style="width: 100%; max-width: 500px;">'
                '<div style="display: flex; justify-content: space-between; margin-bottom: 8px;">'
                '<span style="font-size: 13px; color: #64748b;">Payment Progress</span>'
                '<span style="font-size: 13px; font-weight: 700; color: #1f2937;">{:.1f}%</span></div>'
                '<div style="background: #e2e8f0; height: 24px; border-radius: 12px; overflow: hidden;">'
                '<div style="background: linear-gradient(90deg, #10b981 0%, #059669 100%); '
                'width: {}%; height: 100%; transition: width 0.3s; '
                'display: flex; align-items: center; justify-content: center; color: white; '
                'font-size: 11px; font-weight: 600;">{}/{}</div></div></div>',
                percentage, percentage, obj.paid_loan, obj.total_loan
            )
        return format_html('<span style="color: #94a3b8;">No installments yet</span>')
    payment_progress_bar.short_description = 'Payment Progress'


@admin.register(collection_system)
class CollectionSystemAdmin(ModernAdminMixin, admin.ModelAdmin):
    list_display = ('collection_id', 'member_info', 'amount_display', 'date_display', 
                    'payment_status', 'created_at')
    list_filter = ('payment_date', 'created_at', 'member')
    search_fields = ('member__name', 'member__phone', 'member__national_id')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'payment_date'
    autocomplete_fields = ['member']
    
    fieldsets = (
        ('Collection Information', {
            'fields': ('member', 'amount_paid', 'payment_date'),
            'classes': ('modern-fieldset',),
            'description': 'Record payment collection details'
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse', 'modern-fieldset',)
        }),
    )
    
    def collection_id(self, obj):
        return format_html(
            '<span style="font-family: monospace; color: #6366f1; '
            'background: #eef2ff; padding: 6px 12px; border-radius: 8px; '
            'font-size: 12px; font-weight: 600; border: 1.5px solid #c7d2fe;">#{}</span>',
            obj.id
        )
    collection_id.short_description = 'ID'
    
    def member_info(self, obj):
        initial = obj.member.name[0].upper() if obj.member.name else '?'
        return format_html(
            '<div style="display: flex; align-items: center;">'
            '<div style="width: 36px; height: 36px; border-radius: 10px; '
            'background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%); '
            'display: flex; align-items: center; justify-content: center; '
            'color: white; font-weight: 700; margin-right: 12px; '
            'box-shadow: 0 2px 8px rgba(6, 182, 212, 0.3); font-size: 14px;">{}</div>'
            '<div><strong style="color: #1f2937; font-size: 14px;">{}</strong><br>'
            '<span style="color: #64748b; font-size: 12px;">{}</span></div></div>',
            initial, obj.member.name, obj.member.phone
        )
    member_info.short_description = 'Member'
    
    def amount_display(self, obj):
        return format_html(
            '<span style="color: #10b981; font-weight: 700; font-size: 15px;">৳ {:,.2f}</span>',
            obj.amount_paid
        )
    amount_display.short_description = 'Amount Paid'
    
    def date_display(self, obj):
        return format_html(
            '<span style="background: #f8fafc; padding: 6px 12px; '
            'border-radius: 8px; color: #475569; font-weight: 600; '
            'border: 1.5px solid #e2e8f0; font-size: 13px;">{}</span>',
            obj.payment_date.strftime('%d %b, %Y')
        )
    date_display.short_description = 'Payment Date'
    
    def payment_status(self, obj):
        today = date.today()
        if obj.payment_date > today:
            status = 'Scheduled'
            bg_color = '#fffbeb'
            text_color = '#92400e'
            border_color = '#fcd34d'
        elif obj.payment_date == today:
            status = 'Today'
            bg_color = '#eff6ff'
            text_color = '#1e40af'
            border_color = '#93c5fd'
        else:
            status = 'Completed'
            bg_color = '#f0fdf4'
            text_color = '#166534'
            border_color = '#86efac'
        
        return format_html(
            '<span style="background: {}; color: {}; padding: 6px 12px; '
            'border-radius: 8px; font-size: 11px; font-weight: 700; '
            'border: 1.5px solid {}; text-transform: uppercase; '
            'letter-spacing: 0.05em;">{}</span>',
            bg_color, text_color, border_color, status
        )
    payment_status.short_description = 'Status'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('member')


# Customize Admin Site Headers
admin.site.site_header = format_html(
    '<span style="color: #3b82f6; font-weight: 700;">Loan Management System</span>'
)
admin.site.site_title = 'LMS Admin'
admin.site.index_title = 'Welcome to Loan Management System'