from django.shortcuts import render, get_object_or_404


STUDENTS = [
    {
        "id": 1,
        "student_id": "2026-001",
        "first_name": "John Michael",
        "middle_name": "Reyes",
        "last_name": "Santos",
        "suffix": "",
        "birth_date": "January 15, 2009",
        "age": 17,
        "gender": "Male",
        "civil_status": "Single",
        "nationality": "Filipino",
        "religion": "Roman Catholic",

        "email": "john.santos@email.com",
        "contact_number": "0917 123 4567",
        "address": "Biñan, Laguna, Philippines",

        "guardian_name": "Roberto Santos",
        "guardian_relationship": "Father",
        "guardian_contact": "0918 123 4567",

        "previous_school": "Biñan Integrated National High School",
        "previous_school_address": "Biñan, Laguna",
        "last_grade_completed": "Grade 10",
        "school_year": "2025-2026",

        "grade_level": "Grade 11",
        "strand": "STEM",
        "section": "STEM - A",
        "enrollment_status": "Enrolled",
        "date_registered": "November 10, 2026",
    },

    {
        "id": 2,
        "student_id": "2026-002",
        "first_name": "Angela Marie",
        "middle_name": "Garcia",
        "last_name": "Cruz",
        "suffix": "",
        "birth_date": "March 20, 2008",
        "age": 18,
        "gender": "Female",
        "civil_status": "Single",
        "nationality": "Filipino",
        "religion": "Roman Catholic",

        "email": "angela.cruz@email.com",
        "contact_number": "0919 234 5678",
        "address": "Santa Rosa, Laguna, Philippines",

        "guardian_name": "Maria Cruz",
        "guardian_relationship": "Mother",
        "guardian_contact": "0920 234 5678",

        "previous_school": "Santa Rosa National High School",
        "previous_school_address": "Santa Rosa, Laguna",
        "last_grade_completed": "Grade 11",
        "school_year": "2025-2026",

        "grade_level": "Grade 12",
        "strand": "ABM",
        "section": "ABM - A",
        "enrollment_status": "Enrolled",
        "date_registered": "November 12, 2026",
    },

    {
        "id": 3,
        "student_id": "2026-003",
        "first_name": "Mark Anthony",
        "middle_name": "Lopez",
        "last_name": "Reyes",
        "suffix": "",
        "birth_date": "June 08, 2009",
        "age": 17,
        "gender": "Male",
        "civil_status": "Single",
        "nationality": "Filipino",
        "religion": "Christian",

        "email": "mark.reyes@email.com",
        "contact_number": "0921 345 6789",
        "address": "Cabuyao, Laguna, Philippines",

        "guardian_name": "Pedro Reyes",
        "guardian_relationship": "Father",
        "guardian_contact": "0922 345 6789",

        "previous_school": "Cabuyao National High School",
        "previous_school_address": "Cabuyao, Laguna",
        "last_grade_completed": "Grade 10",
        "school_year": "2025-2026",

        "grade_level": "Grade 11",
        "strand": "HUMSS",
        "section": "HUMSS - B",
        "enrollment_status": "Pending",
        "date_registered": "November 15, 2026",
    },

    {
        "id": 4,
        "student_id": "2026-004",
        "first_name": "Sophia",
        "middle_name": "Marie",
        "last_name": "Garcia",
        "suffix": "",
        "birth_date": "September 12, 2008",
        "age": 18,
        "gender": "Female",
        "civil_status": "Single",
        "nationality": "Filipino",
        "religion": "Roman Catholic",

        "email": "sophia.garcia@email.com",
        "contact_number": "0923 456 7890",
        "address": "Carmona, Cavite, Philippines",

        "guardian_name": "Antonio Garcia",
        "guardian_relationship": "Father",
        "guardian_contact": "0924 456 7890",

        "previous_school": "Carmona National High School",
        "previous_school_address": "Carmona, Cavite",
        "last_grade_completed": "Grade 11",
        "school_year": "2025-2026",

        "grade_level": "Grade 12",
        "strand": "STEM",
        "section": "STEM - B",
        "enrollment_status": "Enrolled",
        "date_registered": "November 18, 2026",
    },
]


def student_list(request):

    selected_id = request.GET.get('student')

    selected_student = None

    if selected_id:
        selected_student = next(
            (student for student in STUDENTS
             if str(student['id']) == selected_id),
            None
        )

        if selected_student is None:
            from django.http import Http404
            raise Http404("Student not found")

    context = {
        'students': STUDENTS,
        'selected_student': selected_student,
    }

    return render(
        request,
        'student_profile/student_profile.html',
        context
    )
