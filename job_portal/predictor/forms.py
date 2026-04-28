from django import forms

CERTIFICATION_CHOICES = [
    ('none', 'None'),
    ('shell programming', 'Shell Programming'),
    ('machine learning', 'Machine Learning'),
    ('app development', 'App Development'),
    ('python', 'Python'),
    ('r programming', 'R Programming'),
    ('information security', 'Information Security'),
    ('hadoop', 'Hadoop'),
    ('distro making', 'Distro Making'),
    ('full stack', 'Full Stack'),
]

INTERESTED_SUBJECTS_CHOICES = [
    ('none', 'None'),
    ('cloud computing', 'Cloud Computing'),
    ('networks', 'Networks'),
    ('hacking', 'Hacking'),
    ('Computer Architecture', 'Computer Architecture'),
    ('programming', 'Programming'),
    ('parallel computing', 'Parallel Computing'),
    ('IOT', 'IOT'),
    ('data engineering', 'Data Engineering'),
    ('Software Engineering', 'Software Engineering'),
    ('Management', 'Management'),
]

    
class StudentDataForm(forms.Form):

    os_percentage = forms.IntegerField(label='Operating Systems (%)', min_value=0, max_value=100)
    algo_percentage = forms.IntegerField(label='Algorithms (%)', min_value=0, max_value=100)
    prog_concepts_percentage = forms.IntegerField(label='Programming Concepts (%)', min_value=0, max_value=100)
    software_eng_percentage = forms.IntegerField(label='Software Engineering (%)', min_value=0, max_value=100)
    networks_percentage = forms.IntegerField(label='Computer Networks (%)', min_value=0, max_value=100)
    architecture_percentage = forms.IntegerField(label='Computer Architecture (%)', min_value=0, max_value=100)
    math_percentage = forms.IntegerField(label='Mathematics (%)', min_value=0, max_value=100)
    communication_percentage = forms.IntegerField(label='Communication Skills (%)', min_value=0, max_value=100)
    hours_per_day = forms.FloatField(label='Hours Working Per Day', min_value=0)
    logical_quotient = forms.IntegerField(label='Logical Quotient Rating (1-10)', min_value=1, max_value=10)
    hackathons = forms.IntegerField(label='Number of Hackathons Participated', min_value=0)
    olympiads = forms.ChoiceField(label='Participated in Olympiads?', choices=[('yes', 'Yes'), ('no', 'No')])
    coding_skills = forms.IntegerField(label='Coding Skills Rating (1-10)', min_value=1, max_value=10)
    public_speaking = forms.IntegerField(label='Public Speaking Points (1-10)', min_value=1, max_value=10)
    long_hours = forms.ChoiceField(label='Can work long hours before system?', choices=[('yes', 'Yes'), ('no', 'No')])
    self_learning = forms.ChoiceField(label='Self-learning capability?', choices=[('yes', 'Yes'), ('no', 'No')])
    extra_courses = forms.IntegerField(label='Number of Extra-courses taken', min_value=0)
    certifications = forms.MultipleChoiceField(label='Certifications', choices=CERTIFICATION_CHOICES, widget=forms.CheckboxSelectMultiple)
    interested_subjects = forms.MultipleChoiceField(label='Interested Subjects', choices=INTERESTED_SUBJECTS_CHOICES, widget=forms.CheckboxSelectMultiple)
    management_or_technical = forms.ChoiceField(label='Management or Technical?', choices=[('management', 'Management'), ('technical', 'Technical')])
    hard_smart_worker = forms.ChoiceField(label='Hard worker or Smart worker?', choices=[('hard', 'Hard Worker'), ('smart', 'Smart Worker')])
    teamwork = forms.ChoiceField(label='Worked in teams ever?', choices=[('yes', 'Yes'), ('no', 'No')])