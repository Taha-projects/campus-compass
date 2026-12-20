from pathlib import Path
import fitz

OUT = Path(__file__).resolve().parents[1] / "sample_docs" / "College_Handbook_2026.pdf"
W, H = 595, 842
LEFT, RIGHT, TOP, BOTTOM = 48, 48, 48, 48
TEAL = (0.06, 0.42, 0.40)
SLATE = (0.08, 0.12, 0.18)
MUTED = (0.31, 0.36, 0.42)


def new_page(doc, number, title, subtitle):
    page = doc.new_page(width=W, height=H)
    page.draw_rect(fitz.Rect(0, 0, W, 9), color=TEAL, fill=TEAL)
    page.insert_text((LEFT, 34), "MUMBAI INSTITUTIONAL HANDBOOK 2026", fontsize=8, fontname="helv", color=MUTED)
    page.insert_textbox(fitz.Rect(LEFT, 53, W-RIGHT, 102), title, fontsize=22, fontname="hebo", color=SLATE, lineheight=1.08)
    page.insert_textbox(fitz.Rect(LEFT, 105, W-RIGHT, 132), subtitle, fontsize=9.5, fontname="helv", color=MUTED)
    page.draw_line((LEFT, 142), (W-RIGHT, 142), color=(0.82,0.85,0.88), width=0.8)
    page.draw_line((LEFT, H-32), (W-RIGHT, H-32), color=(0.82,0.85,0.88), width=0.7)
    page.insert_text((LEFT, H-18), "Academic guidance | Verify current notices with the college office", fontsize=7.5, fontname="helv", color=MUTED)
    page.insert_text((W-RIGHT-22, H-18), f"{number} / 6", fontsize=7.5, fontname="helv", color=TEAL)
    return page, 160


def section(page, y, heading, body, size=9.4, gap=9):
    page.insert_text((LEFT, y+12), heading, fontsize=12, fontname="hebo", color=TEAL)
    y += 22
    rect = fitz.Rect(LEFT, y, W-RIGHT, H-44)
    remaining = page.insert_textbox(rect, body, fontsize=size, fontname="helv", color=SLATE, lineheight=1.22, align=0)
    if remaining < 0:
        raise ValueError(f"Content overflow in section {heading}: {remaining:.1f} points")
    used = rect.height - remaining
    return y + used + gap


def program_page(doc, n, title, fee, options, semesters):
    page, y = new_page(doc, n, title, "Undergraduate programme | 2026-27 academic handbook")
    y = section(page, y, "Annual fee schedule", fee, size=9.1)
    y = section(page, y, "Major and minor options", options, size=9.1)
    for semester, subjects in semesters:
        body = "\n".join(f"- {subject}" for subject in subjects)
        y = section(page, y, semester, body, size=8.8, gap=2)


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open()
    page, y = new_page(doc, 1, "Academic Structure & NEP 2020 Degree Framework", "University of Mumbai pattern | Programme duration, course components and assessment")
    y = section(page, y, "Programme duration and exit options", "1 Year (2 Semesters, 44 Credits): Undergraduate Certificate\n2 Years (4 Semesters, 88 Credits): Undergraduate Diploma\n3 Years (6 Semesters, 132 Credits): Bachelor's Degree (B.Sc.IT, B.Com, BMS, B.A. Psychology)\n4 Years (8 Semesters, 176 Credits): Bachelor's Degree with Honours / Research", size=10)
    y = section(page, y, "Course component breakdown per semester", "Major Core (DSC) provides discipline-specific foundations. Minor Subject (DSM) provides a complementary area of study. Open Elective (OE) allows cross-disciplinary choice. Vocational & Skill Enhancement Courses (VSC/SEC) develop applied and employable skills. Ability Enhancement Courses (AEC) include English or a Modern Indian Language. Value Education Courses (VEC) support civic, ethical and environmental learning. Field Project / Internship (FP/OJT) provides supervised practical experience.", size=9.4)
    section(page, y, "Attendance and passing criteria", "Minimum attendance required: 75%. Minimum passing marks: 40%. Assessment is based on 60 marks External examination and 40 marks Internal Continuous Assessment. Students should verify programme-specific examination circulars and accommodations with the college office.", size=9.5)

    program_page(doc, 2, "B.Sc. Information Technology (BSc.IT)", "Annual tuition INR 32,000 + Lab & Computer Usage INR 6,500 + Library & Exam INR 3,500 = Total INR 42,000/year (INR 21,000 per semester).", "Major in Information Technology; Minor options in Data Science, Cloud Computing, or Mathematics.", [
        ("Semester 1", ["Programming Principles with C", "Digital Logic & Design", "Discrete Mathematics", "Database Management Systems (DBMS)", "Technical Communication (AEC)", "Web Designing Basics (SEC)"]),
        ("Semester 2", ["Object-Oriented Programming with C++", "Microprocessor Architecture", "Numerical & Statistical Methods", "Computer Networks", "Environmental Studies (VEC)", "Python Programming Lab (VSC)"]),
        ("Semester 3", ["Data Structures & Algorithms", "Operating Systems", "Java Programming", "Applied Mathematics", "Minor: Intro to Data Analytics", "Android App Development (SEC)"]),
        ("Semester 4", ["Software Engineering", "Computer Graphics & Animation", "Core Web Technologies (React/Node)", "Cyber Security Fundamentals", "Minor: Cloud Fundamentals", "Linux Administration (VSC)"]),
        ("Semester 5", ["Artificial Intelligence", "Enterprise Java / Spring", "Network Security", "Internet of Things (IoT)", "Minor: Machine Learning Basics", "Major Project Phase I"]),
        ("Semester 6", ["Cloud Computing & DevOps", "Data Warehousing & Mining", "Ethical Hacking", "Geographic Information Systems (GIS)", "Minor: Big Data Analytics", "Major Project Phase II & Internship"]),
    ])

    program_page(doc, 3, "Bachelor of Commerce (B.Com)", "Annual tuition INR 14,500 + Library & Welfare INR 2,500 + Exam INR 2,000 = Total INR 19,000/year (INR 9,500 per semester).", "Major in Accountancy & Finance or Business Management; Minor options in Economics, Banking & Insurance, or Digital Marketing.", [
        ("Semester 1", ["Financial Accounting I", "Business Economics I", "Commerce & Business Environment", "Business Mathematics & Statistics", "Business Communication (AEC)", "Tally & Accounting Software (SEC)"]),
        ("Semester 2", ["Financial Accounting II", "Macro Economics", "Principles of Management", "Commercial Law", "Foundation Course / Indian Constitution (VEC)", "Excel for Finance (VSC)"]),
        ("Semester 3", ["Corporate Accounting", "Cost Accounting I", "Business Law & Company Act", "Indian Financial System", "Minor: Banking Operations", "E-Commerce & Digital Payments (SEC)"]),
        ("Semester 4", ["Auditing & Assurance", "Cost Accounting II", "Direct Taxation (Income Tax)", "Quantitative Techniques", "Minor: Capital Markets", "GST Compliance Lab (VSC)"]),
        ("Semester 5", ["Advanced Financial Accounting", "Indirect Taxation (GST)", "Financial Management", "International Business", "Minor: Portfolio Management", "Field Project"]),
        ("Semester 6", ["Management Accounting", "Corporate Finance", "Strategic Management", "Research Methodology in Commerce", "Minor: FinTech & Personal Finance", "Internship / Project Viva"]),
    ])

    program_page(doc, 4, "Bachelor of Management Studies (BMS)", "Annual tuition INR 28,000 + Management Case-Study & Workshop INR 5,000 + Library & Exam INR 3,000 = Total INR 36,000/year (INR 18,000 per semester).", "Major in Marketing, Finance, or Human Resource Management (HRM); Minor in Business Analytics or Entrepreneurship.", [
        ("Semester 1", ["Principles of Management", "Introduction to Financial Accounts", "Business Law", "Business Statistics", "Business Communication (AEC)", "Spreadsheet Modelling (SEC)"]),
        ("Semester 2", ["Organizational Behaviour", "Industrial Law", "Principles of Marketing", "Business Environment", "Ethics & Governance (VEC)", "Negotiation & Pitching Skills (VSC)"]),
        ("Semester 3", ["Cost & Management Accounting", "Consumer Behaviour", "Human Resource Management", "Information Technology in Business", "Minor: Intro to Business Analytics", "Digital Marketing Tools (SEC)"]),
        ("Semester 4", ["Financial Management", "Production & Total Quality Management", "Market Research", "Entrepreneurship Management", "Minor: Startup Valuation", "ERP Systems Lab (VSC)"]),
        ("Semester 5", ["Logistics & Supply Chain Management", "Corporate Communication & PR", "Elective Major (Brand Management / Investment Analysis / Talent Acquisition)", "Strategic Cost Management", "Minor: Operations Analytics", "Summer Internship Report"]),
        ("Semester 6", ["Strategic Management", "International Marketing & Trade", "Operations Research", "Elective Major (Retail Management / International Finance / Organizational Development)", "Minor: Project Management", "Capstone Business Plan"]),
    ])

    program_page(doc, 5, "B.A. Psychology", "Annual tuition INR 18,000 + Psychology Testing & Counselling Lab INR 4,500 + Library & Exam INR 2,500 = Total INR 25,000/year (INR 12,500 per semester).", "Major in Psychology; Minor options in Sociology, English Literature, or Human Resource Development.", [
        ("Semester 1", ["Foundations of Psychology I", "Biopsychology", "Social Psychology I", "Minor: Introduction to Sociology", "Academic Writing (AEC)", "Stress Management Workshop (SEC)"]),
        ("Semester 2", ["Foundations of Psychology II", "Cognitive Processes", "Social Psychology II", "Minor: Indian Society & Culture", "Human Rights & Gender Studies (VEC)", "Psychological First Aid (VSC)"]),
        ("Semester 3", ["Developmental Psychology (Childhood & Adolescence)", "Abnormal Psychology I", "Experimental Psychology & Lab", "Minor: Media & Society", "Interviewing & Listening Skills (SEC)"]),
        ("Semester 4", ["Adult Development & Aging", "Abnormal Psychology II", "Psychological Testing & Assessment Lab", "Minor: Organizational Behaviour", "SPSS & Behavioral Data Lab (VSC)"]),
        ("Semester 5", ["Counselling Psychology", "Industrial & Organizational Psychology", "Research Methodology & Statistics", "Positive Psychology", "Minor: Criminology & Forensic Studies", "Practicum / Case Study I"]),
        ("Semester 6", ["Clinical Psychology & Psychotherapy", "Health & Community Psychology", "Cross-Cultural Psychology", "Neuropsychology", "Minor: Rehabilitation Studies", "Field Internship & Dissertation"]),
    ])

    page, y = new_page(doc, 6, "Fee Deadlines & Student Service Procedures", "Financial aid, certificates, hostel admission and semester examination registration")
    y = section(page, y, "General fee deadlines", "Installment 1 is due July 15. Installment 2 is due December 15. Late fee: INR 100 per day. Keep the payment receipt for fee-related applications and examination clearance.", size=9.2)
    y = section(page, y, "Institutional Fee Waiver & EBC Concession", "Institutional concession: 50% tuition waiver for family income below INR 2,50,000 and marks of at least 60%. State Post-Matric reimbursement is available for SC/ST/OBC/EWS applicants with income below INR 8,00,000, subject to scheme rules.\nChecklist: complete Form FW-102; attach Tahsildar Income Certificate; attach marksheet and Aadhaar; submit to the Financial Aid Office before September 30. Keep a stamped acknowledgement copy.", size=9.1)
    y = section(page, y, "Bonafide Certificate", "Submit a request to the Registrar with Fee Receipt, College ID, and INR 50 at Counter 1. Collect the certificate at Counter 2 after 2 working days.", size=9.2)
    y = section(page, y, "Hostel Admission", "Eligibility: outstation students residing more than 40 km away. Hostel fee: INR 54,000/year. Submit Form H-01 within 7 days with residence proof, doctor's medical certificate, 2 photographs, and guardian consent. Pay INR 27,000 deposit at the Warden Office.", size=9.2)
    section(page, y, "Semester Exam Registration", "Register 21 days prior to the examination. Requirements: at least 75% attendance; clear library and lab dues; submit the signed form and grade cards at the Exam Cell. Download the Hall Ticket 5 days prior to the examination and report discrepancies to the Exam Cell immediately.", size=9.2)

    doc.set_metadata({"title": "College Handbook 2026 - Academic Structure, Programmes and Student Procedures", "author": "Institutional Academic Office", "subject": "NEP 2020 framework and undergraduate handbook"})
    doc.save(OUT, garbage=4, deflate=True)
    print(f"Created {OUT} ({len(doc)} pages)")


if __name__ == "__main__":
    build()
