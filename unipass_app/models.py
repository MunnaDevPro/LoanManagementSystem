from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import URLValidator
from django.db import models
from django.utils.text import slugify
from ckeditor.fields import RichTextField

class StudyDestination(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name="Destination Title",
    )
    slug = models.SlugField(
        max_length=100,
        blank=True,
        null=True,
        unique=True,
        db_index=True,
        verbose_name="Slug (for URL)",
    )
    image = models.ImageField(
        blank=True,
        null=True,
        upload_to='destination_images/',
        verbose_name="Background Image",
    )
    logo = models.TextField(
        blank=True, null=True,

    )
    link_url = models.URLField(
        max_length=200,
        blank=True,
        null=True,
        verbose_name="Link URL (Optional)",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True, 
        verbose_name="Publish Card"
    )

    class Meta:
        verbose_name = "Study Destination Card"
        verbose_name_plural = "Study Destination Cards"
        ordering = ['-id']

        indexes = [
            models.Index(fields=['title'], name='title_index'),
        ]


    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

            original_slug = self.slug
            counter = 1
            while StudyDestination.objects.filter(slug=self.slug).exists():
                self.slug = f'{original_slug}-{counter}'
                counter += 1
                
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title




class Country_page_hero_section(models.Model):

    destination = models.OneToOneField(
        StudyDestination, 
        on_delete=models.CASCADE, 
        primary_key=True,
        related_name='hero_section',
        verbose_name="Study Destination",
    )
    
    title = models.CharField(
        max_length=100,
        verbose_name="Hero Title", )
    
    slug = models.SlugField(
        max_length=100,
        blank=True,
        null=True,
        unique=True,
        db_index=True,
        verbose_name="Slug (for URL)",
    )
    
    description = models.TextField()
    

    class Meta:
        verbose_name = "Country Page Hero Section"
        verbose_name_plural = "Country Page Hero Sections"

        indexes = [
            models.Index(fields=['destination', 'title'], name='cphs_destination_rln_index'),
        ]
    
    def __str__(self):
        try:
            return f"Hero Section for {self.destination.title}"
        except StudyDestination.DoesNotExist:
            return f"Hero Section (No Destination Linked)"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            
            original_slug = self.slug
            counter = 1
            queryset = Country_page_hero_section.objects.all()
            if self.pk:
                queryset = queryset.exclude(pk=self.pk)
            
            while queryset.filter(slug=self.slug).exists():
                self.slug = f'{original_slug}-{counter}'
                counter += 1
                
        super().save(*args, **kwargs)


class Country_page_hero_image(models.Model):
    destination = models.ForeignKey(
        StudyDestination, 
        on_delete=models.CASCADE, 
        related_name='hero_images',
        verbose_name="Study Destination"
    )
    
    hero_image = models.ImageField(
        blank=True,
        null=True,
        upload_to='country_hero_images/',
        verbose_name="Hero Image File"
    )

    link_url = models.URLField(
        max_length=200,
        blank=True,
        null=True,
        verbose_name="Link URL (Optional)",
    )
    
    caption = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Image Caption (Optional)"
    )
    
    is_primary = models.BooleanField(
        default=False,
        verbose_name="Set as Primary Hero Image"
    )

    class Meta:
        verbose_name = "Country Page Hero Image"
        verbose_name_plural = "Country Page Hero Images"
        ordering = ['-is_primary', 'id'] 

        indexes = [
            models.Index(fields=['destination'], name='cphi_destination_rln_index'),
        ]

    def __str__(self):
        return f"Image for {self.destination.title} ({'Primary' if self.is_primary else 'Secondary'})"


class why_choose_us_question_hero_section(models.Model):
    destination = models.ForeignKey(
        StudyDestination, 
        on_delete=models.CASCADE, 
        related_name='why_choose_us_questions',
        verbose_name="Study Destination"
    )
    
    question = models.CharField(
        max_length=255,
        verbose_name="Question Title"
    )

    answer = RichTextField(
        blank=True, null=True,
        verbose_name="Answser"
    )
    
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Display Order"
    )

    class Meta:
        verbose_name = "Why Choose Us Question"
        verbose_name_plural = "Why Choose Us Questions"
        ordering = ['order', 'question'] 

        indexes = [
            models.Index(fields=['destination'], name='wcuqhs_destination_rln_index'),
        ]

    def __str__(self):
        return f"{self.destination.title} - Question: {self.question[:50]}"


class top_programms_question(models.Model):
    destination = models.ForeignKey(
        StudyDestination, 
        on_delete=models.CASCADE, 
        related_name='top_program_questions',
        verbose_name="Study Destination"
    )
    
    question = models.CharField(
        max_length=255,
        verbose_name="Top Program Category"
    )

    description = RichTextField(
        blank=True, null=True,
        verbose_name="Program Details"

    )
    
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Display Order"
    )

    class Meta:
        verbose_name = "Top Program Question"
        verbose_name_plural = "Top Program Questions"
        ordering = ['order', 'question'] 

        indexes = [
            models.Index(fields=['destination'], name='tpq_destination_rln_index'),
        ]

    def __str__(self):
        return f"{self.destination.title} - Program Q: {self.question[:50]}"



class popular_university(models.Model):
    destination = models.ForeignKey(
        StudyDestination,  
        on_delete=models.CASCADE, 
        related_name='popular_universities',
        verbose_name="Study Destination"
    )
    
    university_logo = models.ImageField(
        blank=True,
        null=True,
        upload_to='university_logos/',
        verbose_name="University Logo"
    )

    university_logo_url = models.URLField(
        blank=True,
        null=True,
        verbose_name="University Logo URL"
    )
    
    university_name = models.CharField(
        max_length=255,
        verbose_name="University Name"
    )
    
    link_url = models.URLField(
        max_length=500,
        blank=True,
        null=True,
        verbose_name="External Link URL Redirect to university website"
    )
    
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Display Order"
    )

    class Meta:
        verbose_name = "Popular University"
        verbose_name_plural = "Popular Universities"
        ordering = ['order', 'university_name'] 

        indexes = [
            models.Index(fields=['destination'], name='pu_destination_rln_index'),
        ]

    def __str__(self):
        return f"{self.university_name} in {self.destination.title}"


class FAQItem(models.Model):

    question_text = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="Question"
    )
    answer_text = models.TextField(
        verbose_name="Answer"
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        verbose_name="Publish"
    )
    order = models.IntegerField(
        default=0,
        verbose_name="Display Order",
        help_text="Lower number appears first."
    )

    class Meta:
        verbose_name = "FAQ Item"
        verbose_name_plural = "FAQ Items"
        ordering = ['order', 'question_text']

        indexes = [
            models.Index(fields=['question_text'], name='question_text_index'),
        ]

    def __str__(self):
        return self.question_text


class VisaSuccessStory(models.Model):
    STATUS_CHOICES = [
        ('APPROVED', 'VISA APPROVED'),
        ('PROCESSING', 'PR PROCESSING'),
    ]
    
    BADGE_COLORS = [
        ('green', 'Green (Approved)'),
        ('yellow', 'Yellow (Processing)'),
        ('blue', 'Blue (Other/PR)'),
    ]

    student_name = models.CharField("Student Name & Origin", max_length=100)
    visa_status = models.CharField("Visa Status", max_length=50, choices=STATUS_CHOICES, default='APPROVED')
    flag_emoji = models.CharField("Country Flag Emoji", max_length=10) 
    
    university_name = models.CharField("University Name", max_length=200)
    course_name = models.CharField("Course Name", max_length=200)
    course_duration = models.CharField("Course Duration", max_length=50) 
    
    application_date = models.CharField("Application Date", max_length=50) 
    visa_approval_date = models.CharField("Visa Approval/Latest Date", max_length=50) 
    
    image = models.ImageField("Success Story Image", upload_to='visa_story_images/')
    testimonial_quote = models.TextField("Testimonial Quote", max_length=300)
    badge_color = models.CharField("Badge Color", max_length=10, choices=BADGE_COLORS, default='green')


    class Meta:
        verbose_name = "Visa Success Story"
        verbose_name_plural = "Visa Success Stories"
        ordering = ['-id']

        indexes = [
            models.Index(fields=['image'], name='vs_image_index'),
        ]

    def __str__(self):
        return f"{self.student_name} ({self.university_name})"
    

class SuccessStory(models.Model):
 
    name = models.CharField(
        max_length=100,
        verbose_name="Student Name"
    )
    origin_city = models.CharField(
        max_length=50,
        verbose_name="City of Origin"
    )
    origin_country = models.CharField(
        max_length=50,
        default="Bangladesh",
        verbose_name="Country of Origin"
    )

    university_name = models.CharField(
        max_length=150,
        verbose_name="University/Institution Name"
    )
    course_name = models.CharField(
        max_length=150,
        verbose_name="Course Name"
    )
    



    image = models.ImageField(
        upload_to='success_stories_images/',
        verbose_name="Profile Picture"
    )
    
    is_published = models.BooleanField(
        default=True, 
        verbose_name="Published on Website"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Success Story"
        verbose_name_plural = "Success Stories"
        ordering = ['-created_at']


        indexes = [
            models.Index(fields=['image'], name='ss_image_index'),
        ]

    def __str__(self):
        return f"{self.name} - {self.university_name}"


class SiteHeader(models.Model):

    title = models.CharField(
        max_length=100,
        default="Unipass Immigration",
        verbose_name="Organization Name/Title"
    )
    location = models.CharField(
        max_length=100,
        default="Dhaka, Bangladesh",
        verbose_name="Location Text"
    )
    email = models.EmailField(
        max_length=100,
        default="contact.unipass@gmail.com",
        verbose_name="Contact Email"
    )
    phone = models.CharField(
        max_length=20,
        default="+01886-858272",
        verbose_name="Contact Phone"
    )

    logo = models.ImageField(
        upload_to='site_media/',
        verbose_name="Organization Logo",
        help_text="Upload the logo image (e.g., unipass-logo.png)."
    )
    

    class Meta:
        verbose_name = "Site Header & Contact Details (Singleton)"
        verbose_name_plural = "Site Header & Contact Details (Singleton)"

    def __str__(self):
        return f"Site Header Configuration for {self.title}"


class AssessmentSubmission(models.Model):
    EDUCATION_LEVEL_CHOICES = [
        ('secondary', 'Secondary School'),
        ('higher_secondary', 'Higher Secondary'),
        ('bachelor', "Bachelor's Degree"),
        ('masters', "Master's Degree"),
    ]

    COUNTRY_CHOICES = [
        ('usa', 'USA'),
        ('uk', 'UK'),
        ('canada', 'Canada'),
        ('australia', 'Australia'),
        ('germany', 'Germany'),
        ('sweden', 'Sweden'),
        ('new_zealand', 'New Zealand'),
        ('malaysia', 'Malaysia'),
    ]

    # Personal Information
    provider_first_name = models.CharField(max_length=100, verbose_name="First Name")
    provider_last_name = models.CharField(max_length=100, verbose_name="Last Name")
    provider_title = models.CharField(max_length=100, verbose_name="Designation")
    provider_email = models.EmailField(verbose_name="Email")
    provider_phone = models.CharField(max_length=20, verbose_name="Phone Number")
    provider_age = models.IntegerField(verbose_name="Age") 

    # Educatioin section
    education_level = models.CharField(
        max_length=50,
        choices=EDUCATION_LEVEL_CHOICES,
        verbose_name="Education Level"
    )

    cgpa = models.CharField(max_length=10, blank=True, null=True, verbose_name="CGPA/GPA")
    preferred_country = models.CharField(
        max_length=50,
        choices=COUNTRY_CHOICES,
        verbose_name="Preferred Country"
    )
    preferred_course = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Preferred Course/Subject"
    )
    additional_info = models.TextField(
        blank=True,
        null=True,
        verbose_name="Additional Information"
    )

    submission_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Assessment Submission"
        verbose_name_plural = "Assessment Submissions"
        ordering = ['-submission_date']

    def __str__(self):
        return f"Assessment for {self.provider_first_name} {self.provider_last_name} ({self.provider_email})"


class ConsultationRequest(models.Model):
    COUNTRY_CHOICES = [
        ('usa', 'United States'),
        ('uk', 'United Kingdom'),
        ('canada', 'Canada'),
        ('australia', 'Australia'),
        ('germany', 'Germany'),
        ('france', 'France'),
        ('netherlands', ' Netherlands'),
        ('malaysia', 'Malaysia'),
        ('other', ' Other'),
    ]

    STUDY_LEVEL_CHOICES = [
        ('bachelor', "Bachelor's Degree"),
        ('master', "Master's Degree"),
        ('phd', 'PhD'),
        ('diploma', 'Diploma'),
        ('language', 'Language Course'),
    ]

    full_name = models.CharField(max_length=255, verbose_name="Full Name")
    email = models.EmailField(max_length=255, verbose_name="Email Address")
    phone_number = models.CharField(max_length=20, verbose_name="Phone Number")
    
    preferred_country = models.CharField(
        max_length=50,
        choices=COUNTRY_CHOICES,
        verbose_name="Preferred Study Destination"
    )
    
    study_level = models.CharField(
        max_length=50,
        choices=STUDY_LEVEL_CHOICES,
        verbose_name="Study Level"
    )
    
    intake_year = models.IntegerField(
        verbose_name="Preferred Intake Year"
    )

    additional_info = models.TextField(
        blank=True,
        null=True,
        verbose_name="Additional Information"
    )

    requested_at = models.DateTimeField(auto_now_add=True, verbose_name="Requested At")
    
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('closed', 'Closed'),
    ]
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name="Status"
    )

    class Meta:
        verbose_name = "Consultation Request"
        verbose_name_plural = "Consultation Requests"
        ordering = ['-requested_at']

    def __str__(self):
        return f"Request from {self.full_name} ({self.email})"
    

class ContactDetails(models.Model):

    header_title = models.CharField(
        max_length=100,
        default="Contact & Support",
        help_text="The main title for the contact section"
    )
    header_description = models.TextField(
        max_length=500,
        default="Interested in becoming a partner, or learning more about study abroad? We're here to help. Our expert support team can help answer all of your questions.",
    )

    email_address = models.EmailField(
        max_length=254,
        default="unipass@gmail.com",
        help_text="The primary email address for support."
    )
    email_tagline = models.CharField(
        max_length=100,
        default="Please email us with your inquiries",
        help_text="The small descriptive text under the email address."
    )

    phone_number = models.CharField(
        max_length=20,
        default="01886-858272",
        help_text="The primary phone number for support."
    )
    phone_tagline = models.CharField(
        max_length=100,
        default="Call us with your inquiries",
        help_text="The small descriptive text under the phone number."
    )

    office_name = models.CharField(
        max_length=100,
        default="Dhaka Office",
        help_text="The name of the office location (e.g., Dhaka Office)."
    )
    office_address = models.TextField(
        max_length=200,
        default="Good Luck Center, 151/7 (5th Floor)\nPanthapath Signal, Green Rd\nDhaka, Bangladesh",
        help_text="The full physical address of the office. Use new lines for line breaks."
    )

    live_chat_availability = models.CharField(
        max_length=50,
        default="Available 24/7",
        help_text="The live chat availability status (e.g., Available 24/7)."
    )
    
    class Meta:
        verbose_name = "Contact Detail"
        verbose_name_plural = "Contact Details"

    def __str__(self):
        return f"Global Contact Details: {self.email_address}"
    

class CommunitySection(models.Model):
    title = models.CharField(
        max_length=100,
        default="Join Our Community",
        help_text="The main heading for the section."
    )
    subtext = models.TextField(
        help_text="The descriptive text beneath the title."
    )
    follow_text = models.CharField(
        max_length=100,
        default="Follow us on your preferred platforms!",
        help_text="Text displayed above the social media icons."
    )
    image = models.ImageField(
        upload_to='community_images/',
        blank=True,
        null=True,
        help_text="Optional: Image displayed next to the text."
    )

    class Meta:
        verbose_name = "Community Section Content"
        verbose_name_plural = "Community Section Content"

    def __str__(self):
        return self.title


class SocialMediaLink(models.Model):
    PLATFORM_CHOICES = [
        ('linkedin', 'LinkedIn'),
        ('youtube', 'YouTube'),
        ('instagram', 'Instagram'),
        ('tiktok', 'TikTok'),
        ('facebook', 'Facebook'),
    ]

    platform = models.CharField(
        max_length=50,
        choices=PLATFORM_CHOICES,
        unique=True,
        help_text="The social media platform (used for icon display, etc.)."
    )
    url = models.URLField(
        max_length=255,
        validators=[URLValidator()],
        help_text="The full URL to your profile on this platform."
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Uncheck to temporarily hide this link from the site."
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        help_text="Use a number to control the order of display (lower numbers first)."
    )

    class Meta:
        ordering = ['order', 'platform']
        verbose_name = "Social Media Link"
        verbose_name_plural = "Social Media Links"

    def __str__(self):
        return f"{self.get_platform_display()} Link"


class OfficeLocation(models.Model):

    map_iframe_url = models.URLField(
        max_length=500,
        verbose_name="Google Maps Iframe URL",
        blank=True, null=True
    )
    
    office_address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Office Address (for reference)",
    )
    
    class Meta:
        verbose_name = "Office Map Location"
        verbose_name_plural = "Office Map Location (Single Entry)"

    def __str__(self):
        return f"Office Map Configuration"



class WhatsappContact(models.Model):
    unipass_phone_number = models.CharField(
        max_length=20,
        verbose_name="Official WhatsApp Number (with country code)",
        help_text="Enter the number in international format,"
    )

    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    class Meta:
        verbose_name = "WhatsApp Contact Setting"
        verbose_name_plural = "WhatsApp Contact Settings"

    def __str__(self):
        return self.unipass_phone_number



class Footer_data(models.Model):
    address = models.CharField(max_length=500)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    year = models.CharField(max_length=10, blank=True, null=True)
    company_name = models.CharField(max_length=100, blank=True, null=True)
    company_name_url = models.CharField(max_length=100, blank=True, null=True)



    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "footer Contact Setting"
        verbose_name_plural = "footer Contact Settings"

    def __str__(self):
        return f"{self.email} {self.phone}"
    


class ratting_star(models.Model):
    student_helped = models.CharField(max_length=100)
    global_program = models.CharField(max_length=100)
    institution_global = models.CharField(max_length=100)
    nationalities = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)

    class Meta:
        verbose_name = "unipass overrall ratting"
        verbose_name_plural = "unipass overall rattings"

    def __str__(self):
        return f"unipass overall"
    


