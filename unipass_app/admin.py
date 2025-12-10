from django.contrib import admin
from django.utils.html import format_html

from .models import OfficeLocation, CommunitySection, SocialMediaLink, ContactDetails, AssessmentSubmission, VisaSuccessStory, SuccessStory, SiteHeader, ConsultationRequest


from .models import (
    StudyDestination,
    Country_page_hero_section,
    Country_page_hero_image,
    why_choose_us_question_hero_section,
    why_choose_us_answer_hero_section,
    top_programms_question,
    top_programms_answer,
    popular_university,
    FAQItem,
)


class CountryPageHeroImageInline(admin.TabularInline):
    model = Country_page_hero_image
    extra = 1
    fields = ['hero_image', 'link_url', 'caption', 'is_primary']
    verbose_name = "Image"
    verbose_name_plural = "Hero Images"


class CountryPageHeroSectionInline(admin.StackedInline):
    model = Country_page_hero_section
    can_delete = False
    verbose_name = "Hero Section Content"
    verbose_name_plural = "Hero Section Content"
    max_num = 1
    prepopulated_fields = {'slug': ('title',)}
    fields = ['title', 'slug', 'description']


class WhyChooseUsAnswerInline(admin.TabularInline):
    model = why_choose_us_answer_hero_section
    extra = 1
    fields = ['answer', 'order']


class WhyChooseUsQuestionAdmin(admin.ModelAdmin):
    list_display = ['question', 'destination', 'order']
    list_filter = ['destination']
    search_fields = ['question']
    inlines = [WhyChooseUsAnswerInline]


class WhyChooseUsQuestionInline(admin.StackedInline):
    model = why_choose_us_question_hero_section
    extra = 1
    fields = ['question', 'order']
    inlines = [WhyChooseUsAnswerInline]


class TopProgrammsAnswerInline(admin.TabularInline):
    model = top_programms_answer
    extra = 1
    fields = ['title', 'description', 'link_url', 'order']


class TopProgrammsQuestionAdmin(admin.ModelAdmin):
    list_display = ['question', 'destination', 'order']
    list_filter = ['destination']
    search_fields = ['question']
    inlines = [TopProgrammsAnswerInline]


class TopProgrammsQuestionInline(admin.StackedInline):
    model = top_programms_question
    extra = 1
    fields = ['question', 'order']
    inlines = [TopProgrammsAnswerInline]


class PopularUniversityInline(admin.TabularInline):
    model = popular_university
    extra = 1
    fields = ['university_logo', 'university_name', 'link_url', 'order']


@admin.register(StudyDestination)
class StudyDestinationAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'is_published']
    list_filter = ['is_published']
    search_fields = ['title','slug']
    inlines = [
        CountryPageHeroSectionInline,
        CountryPageHeroImageInline,
        WhyChooseUsQuestionInline,
        TopProgrammsQuestionInline,
        PopularUniversityInline,
    ]
    prepopulated_fields = {'slug': ('title',)}

@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ['question_text', 'is_published', 'order']
    list_filter = ['is_published']
    search_fields = ['question_text', 'answer_text']
    list_editable = ['is_published', 'order']


admin.site.register(why_choose_us_question_hero_section, WhyChooseUsQuestionAdmin)
admin.site.register(top_programms_question, TopProgrammsQuestionAdmin)


admin.site.register(Country_page_hero_section)
admin.site.register(Country_page_hero_image)
admin.site.register(why_choose_us_answer_hero_section)
admin.site.register(top_programms_answer)
admin.site.register(popular_university)


@admin.register(VisaSuccessStory)
class VisaSuccessStoryAdmin(admin.ModelAdmin):

    list_display = (
        'student_name', 
        'university_name', 
        'visa_status', 
        'flag_display', 
        'application_date', 
        'visa_approval_date',
    )
    
    list_filter = ('visa_status', 'badge_color',)
    search_fields = ('student_name', 'university_name', 'course_name', 'testimonial_quote',)
    

    fieldsets = (
        ('Student Identity & Status', {
            'fields': ('student_name', 'flag_emoji', 'visa_status', 'badge_color'),
            'description': 'Student name, country flag, and visa outcome status.',
        }),
        ('Academic Details', {
            'fields': ('university_name', 'course_name', 'course_duration'),
        }),
        ('Timeline & Media Content', {
            'fields': ('application_date', 'visa_approval_date', 'image', 'testimonial_quote'),
            'description': 'Processing dates and the carousel image/quote.',
        }),
    )

    def flag_display(self, obj):
        return obj.flag_emoji
    
    flag_display.short_description = 'Flag'
    flag_display.allow_tags = True




@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = (
        'name', 
        'university_name', 
        'course_name', 
        'origin_city', 
        'is_published', 
        'created_at'
    )
    
    list_filter = (
        'is_published', 
        'university_name', 
        'origin_country'
    )
    
    search_fields = (
        'name', 
        'university_name', 
        'course_name', 
        'origin_city'
    )
    
    readonly_fields = (
        'created_at',
    )
    
    fieldsets = (
        (None, {
            'fields': (
                'name', 
                'image', 
                'is_published'
            )
        }),
        ('Origin Details', {
            'fields': (
                'origin_city', 
                'origin_country'
            )
        }),
        ('Academic Details', {
            'fields': (
                'university_name', 
                'course_name', 
            )
        }),
    )




@admin.register(SiteHeader)
class SiteHeaderAdmin(admin.ModelAdmin):
    list_display = (
        'title', 
        'location', 
        'email', 
        'phone', 
        'logo', 
    )
    
    search_fields = (
        'title', 
        'location', 
        'email', 
        'phone'
    )
    
    fields = (
        'title', 
        'logo', 
        'location', 
        'email', 
        'phone',
    )




@admin.register(AssessmentSubmission)
class AssessmentSubmissionAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'provider_email',
        'provider_phone',
        'education_level',
        'preferred_country',
        'submission_date'
    )

    list_filter = (
        'education_level',
        'preferred_country',
        'submission_date'
    )

    search_fields = (
        'provider_first_name',
        'provider_last_name',
        'provider_email',
        'provider_phone',
        'preferred_course'
    )

    fieldsets = (
        ('I. Personal Information', {
            'fields': (
                ('provider_first_name', 'provider_last_name'),
                ('provider_title', 'provider_age'),
                ('provider_email', 'provider_phone'),
            ),
        }),
        ('II. Education and Preferences', {
            'fields': (
                ('education_level', 'cgpa'),
                ('preferred_country', 'preferred_course'),
                'additional_info',
            ),
        }),
        ('Submission Details', {
            'fields': ('submission_date',),
            'classes': ('collapse',), 
        })
    )
    
    readonly_fields = ('submission_date',)
    
    def full_name(self, obj):
        return f"{obj.provider_first_name} {obj.provider_last_name}"
    full_name.short_description = 'Name'




@admin.register(ConsultationRequest)
class ConsultationRequestAdmin(admin.ModelAdmin):
    list_display = (
        'full_name', 
        'email', 
        'phone_number', 
        'preferred_country', 
        'intake_year', 
        'status', 
        'requested_at'
    )
    
    list_display_links = ('full_name', 'email')
    
    search_fields = ('full_name', 'email', 'phone_number', 'additional_info')
    
    list_filter = (
        'status', 
        'preferred_country', 
        'study_level', 
        'intake_year', 
        'requested_at'
    )
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone_number')
        }),
        ('Study Preferences', {
            'fields': ('preferred_country', 'study_level', 'intake_year')
        }),
        ('Request Details', {
            'fields': ('additional_info', 'status', 'requested_at')
        }),
    )
    
    readonly_fields = ('requested_at',)


@admin.register(ContactDetails)
class ContactDetailsAdmin(admin.ModelAdmin):
    list_display = (
        'email_address', 
        'phone_number', 
        'office_name', 
        'live_chat_availability'
    )
    
    fieldsets = (
        ('Header Information', {
            'fields': ('header_title', 'header_description'),
        }),
        ('Email Contact', {
            'fields': ('email_address', 'email_tagline'),
        }),
        ('Phone Contact', {
            'fields': ('phone_number', 'phone_tagline'),
        }),
        ('Office Location', {
            'fields': ('office_name', 'office_address'),
        }),
        ('Other Details', {
            'fields': ('live_chat_availability',),
        }),
    )



@admin.register(CommunitySection)
class CommunitySectionAdmin(admin.ModelAdmin):
    list_display = ('title',)
    fields = ('title', 'subtext', 'follow_text', 'image')

@admin.register(SocialMediaLink)
class SocialMediaLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url', 'is_active', 'order')
    list_filter = ('is_active', 'platform')
    list_editable = ('is_active', 'order')
    ordering = ('order',)



@admin.register(OfficeLocation)
class OfficeLocationAdmin(admin.ModelAdmin):
    list_display = ('office_address', 'map_iframe_url')
    
    fields = ('office_address', 'map_iframe_url')
    
    list_display_links = ('map_iframe_url',)