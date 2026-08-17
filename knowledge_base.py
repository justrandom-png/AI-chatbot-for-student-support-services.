"""
knowledge_base.py
------------------
Static knowledge base for the AI Student Support Assistant.

Each entry is a "chunk" of information the way a real RAG pipeline would
store it after splitting source documents (handbooks, circulars, FAQs)
into passages. In a production system these would come from PDFs / docs
run through a text splitter + embedding model. Here they're hand-written
so the whole app runs locally with zero API keys.
"""

KNOWLEDGE_BASE = [
    # ---------------- Academic Rules ----------------
    {
        "id": "acad-01",
        "category": "Academic Rules",
        "source": "Academic Regulations Handbook, Section 3.2",
        "content": (
            "Students must maintain a minimum CGPA of 5.0 to be promoted to the "
            "next academic year without backlog restrictions. A student carrying "
            "more than four backlog papers at the end of a semester will not be "
            "promoted and must clear the backlogs before re-registering."
        ),
    },
    {
        "id": "acad-02",
        "category": "Academic Rules",
        "source": "Academic Regulations Handbook, Section 4.1",
        "content": (
            "Re-evaluation requests for end-semester examination answer sheets "
            "must be submitted within 7 days of result declaration, along with "
            "the prescribed fee. Re-evaluation is only allowed for theory papers, "
            "not for practical or viva-voce examinations."
        ),
    },
    {
        "id": "acad-03",
        "category": "Academic Rules",
        "source": "Academic Regulations Handbook, Section 2.5",
        "content": (
            "Branch change requests are considered at the end of the first year, "
            "based on aggregate CGPA and seat availability in the target branch. "
            "A student must have zero backlogs to be eligible for a branch change."
        ),
    },

    # ---------------- Attendance ----------------
    {
        "id": "att-01",
        "category": "Attendance",
        "source": "Student Handbook, Attendance Policy",
        "content": (
            "A minimum of 75% attendance is mandatory in each subject to be "
            "eligible to sit for the end-semester examination. Students with "
            "attendance between 65% and 75% may apply for condonation with a "
            "valid medical certificate or documented reason."
        ),
    },
    {
        "id": "att-02",
        "category": "Attendance",
        "source": "Student Handbook, Attendance Policy",
        "content": (
            "Attendance shortage condonation applications must be submitted to "
            "the Head of Department within 10 working days of the shortage "
            "notice being published. Approval is not guaranteed and is decided "
            "case by case by the departmental committee."
        ),
    },
    {
        "id": "att-03",
        "category": "Attendance",
        "source": "Student Handbook, Attendance Policy",
        "content": (
            "Attendance for medical leave exceeding 3 consecutive days requires "
            "a certificate from a registered medical practitioner, submitted to "
            "the class coordinator within 3 days of rejoining classes."
        ),
    },

    # ---------------- Examinations ----------------
    {
        "id": "exam-01",
        "category": "Examinations",
        "source": "Examination Rules, Clause 5",
        "content": (
            "Students must carry their college ID card and admit card to every "
            "examination. Entry to the examination hall is not permitted more "
            "than 30 minutes after the exam has started, and no student may "
            "leave within the first hour of the exam."
        ),
    },
    {
        "id": "exam-02",
        "category": "Examinations",
        "source": "Examination Rules, Clause 9",
        "content": (
            "Use of unfair means during an examination, including possession of "
            "unauthorized material or electronic devices, results in immediate "
            "cancellation of that paper and may lead to debarment from future "
            "examinations for up to one academic year, subject to committee review."
        ),
    },
    {
        "id": "exam-03",
        "category": "Examinations",
        "source": "Examination Rules, Clause 3",
        "content": (
            "The end-semester examination typically carries 70% weightage while "
            "internal assessment (sessional tests, assignments, and attendance) "
            "carries the remaining 30%. Exact weightage can vary slightly by "
            "programme; students should confirm with the department office."
        ),
    },
    {
        "id": "exam-04",
        "category": "Examinations",
        "source": "Examination Rules, Clause 7",
        "content": (
            "Supplementary or back-paper examinations for failed subjects are "
            "generally held within 2-3 months of result declaration, allowing "
            "students to clear backlogs without losing an academic year."
        ),
    },

    # ---------------- Scholarships ----------------
    {
        "id": "sch-01",
        "category": "Scholarships",
        "source": "Financial Aid Office, Merit Scholarship Guidelines",
        "content": (
            "Merit scholarships covering up to 50% of tuition fees are awarded "
            "to students who rank in the top 5% of their branch by semester "
            "CGPA, provided they have no active backlogs and a clean disciplinary "
            "record."
        ),
    },
    {
        "id": "sch-02",
        "category": "Scholarships",
        "source": "Financial Aid Office, Government Scheme Liaison",
        "content": (
            "Students from economically weaker sections can apply for state "
            "government scholarship schemes through the National Scholarship "
            "Portal. Applications typically open in September and require an "
            "income certificate, caste certificate (if applicable), and Aadhaar-"
            "linked bank account details."
        ),
    },
    {
        "id": "sch-03",
        "category": "Scholarships",
        "source": "Financial Aid Office, Sports & Extracurricular Grants",
        "content": (
            "Sports and extracurricular excellence grants are available for "
            "students representing the college at state or national-level "
            "competitions, covering partial fee waivers upon submission of "
            "participation certificates to the Dean of Student Affairs office."
        ),
    },

    # ---------------- Student Services ----------------
    {
        "id": "svc-01",
        "category": "Student Services",
        "source": "Hostel & Campus Services Guide",
        "content": (
            "Hostel room change requests are accepted twice a semester, at the "
            "start and at the mid-semester point, through the hostel warden's "
            "office. Requests outside this window are only entertained in case "
            "of documented health or safety concerns."
        ),
    },
    {
        "id": "svc-02",
        "category": "Student Services",
        "source": "Hostel & Campus Services Guide",
        "content": (
            "The campus health centre is open from 8 AM to 8 PM on weekdays "
            "and provides free basic consultation and first aid to all "
            "registered students. Emergency cases after hours are referred to "
            "the tie-up hospital located 2 km from campus."
        ),
    },
    {
        "id": "svc-03",
        "category": "Student Services",
        "source": "Career & Counselling Cell Guide",
        "content": (
            "Free one-on-one academic and career counselling sessions are "
            "available through the Student Counselling Cell. Students can book "
            "a slot online through the student portal under 'Support Services'."
        ),
    },
    {
        "id": "svc-04",
        "category": "Student Services",
        "source": "Library Services Guide",
        "content": (
            "The central library allows students to borrow up to 4 books at a "
            "time for a period of 14 days, renewable once if no reservation "
            "exists on the title. A fine of ₹2 per day is charged for overdue "
            "returns."
        ),
    },
]
