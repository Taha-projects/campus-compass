"""Generate the 120-page EduAssist 2026-27 institutional prospectus with PyMuPDF."""
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "sample_docs" / "University_Prospectus_2026_120Pages.pdf"
PAGE_W, PAGE_H = 595.28, 841.89
MARGIN = 48
INK = (0.06, 0.09, 0.16)
TEAL = (0.06, 0.46, 0.43)
MUTED = (0.30, 0.36, 0.42)
PALE = (0.91, 0.97, 0.96)

PROGRAMS = [
    {"key":"it", "short":"BSc.IT", "name":"B.Sc. Information Technology", "fee":42000,
     "major":"Information Technology", "tracks":["Data Science", "Cloud & DevOps", "Cyber Security", "Mathematics"],
     "career":"Software development, cloud operations, data engineering, information security, systems analysis and technology research.",
     "semesters":[
      ["Programming Principles with C","Digital Logic & Design","Discrete Mathematics","Database Management Systems","Technical Communication (AEC)","Web Designing Basics (SEC)"],
      ["Object-Oriented Programming with C++","Microprocessor Architecture","Numerical & Statistical Methods","Computer Networks","Environmental Studies (VEC)","Python Programming Lab (VSC)"],
      ["Data Structures & Algorithms","Operating Systems","Java Programming","Applied Mathematics","Minor: Intro to Data Analytics","Android App Development (SEC)"],
      ["Software Engineering","Computer Graphics & Animation","Core Web Technologies (React/Node)","Cyber Security Fundamentals","Minor: Cloud Fundamentals","Linux Administration (VSC)"],
      ["Artificial Intelligence","Enterprise Java / Spring","Network Security","Internet of Things (IoT)","Minor: Machine Learning Basics","Major Project Phase I"],
      ["Cloud Computing & DevOps","Data Warehousing & Mining","Ethical Hacking","Geographic Information Systems","Minor: Big Data Analytics","Major Project Phase II & Internship"],
      ["Advanced Cloud Architecture","Applied Machine Learning","Secure Systems Engineering","Research Methods in Information Technology","Minor Track Capstone","Honours Research Proposal"],
      ["Distributed Systems","Data Engineering at Scale","Digital Forensics","Technology Research Dissertation","Industry Internship / OJT","Honours / Research Thesis Defence"]],
     "courses":["Programming in C","Database Management Systems","Object-Oriented Programming with C++","Python Programming Lab","Data Structures & Algorithms","Operating Systems","Java Programming","Software Engineering","Web Technologies","Cyber Security","Artificial Intelligence","Internet of Things","Cloud Computing & DevOps","Data Mining","Ethical Hacking","Big Data Analytics","Research Methodology"]},
    {"key":"com", "short":"B.Com", "name":"Bachelor of Commerce", "fee":19000,
     "major":"Accountancy & Finance or Business Management", "tracks":["Economics", "Banking & Insurance", "Digital Marketing", "FinTech"],
     "career":"Accounting, audit, banking, financial analysis, taxation, commerce operations and business research.",
     "semesters":[
      ["Financial Accounting I","Business Economics I","Commerce & Business Environment","Business Mathematics & Statistics","Business Communication (AEC)","Tally & Accounting Software (SEC)"],
      ["Financial Accounting II","Macro Economics","Principles of Management","Commercial Law","Indian Constitution (VEC)","Excel for Finance (VSC)"],
      ["Corporate Accounting","Cost Accounting I","Business Law & Company Act","Indian Financial System","Minor: Banking Operations","E-Commerce & Digital Payments"],
      ["Auditing & Assurance","Cost Accounting II","Direct Taxation (Income Tax)","Quantitative Techniques","Minor: Capital Markets","GST Compliance Lab"],
      ["Advanced Financial Accounting","Indirect Taxation (GST)","Financial Management","International Business","Minor: Portfolio Management","Field Project"],
      ["Management Accounting","Corporate Finance","Strategic Management","Commerce Research Methodology","Minor: FinTech & Personal Finance","Internship / Project Viva"],
      ["Advanced Audit and Assurance","Financial Modelling","Business Analytics for Commerce","Corporate Governance","Minor Track Capstone","Honours Research Proposal"],
      ["Strategic Financial Reporting","International Tax and Trade","Investment Research","Commerce Dissertation","Industry Internship / OJT","Honours Thesis Defence"]],
     "courses":["Financial Accounting I & II","Business Economics","Commercial Law","Corporate Accounting","Cost Accounting","Indian Financial System","Auditing & Assurance","Direct Taxation","Indirect Taxation / GST","Financial Management","International Business","Management Accounting","Capital Markets","Portfolio Management","FinTech","Commerce Research Methodology","Business Analytics for Commerce"]},
    {"key":"bms", "short":"BMS", "name":"Bachelor of Management Studies", "fee":36000,
     "major":"Marketing, Finance, or Human Resource Management (HRM)", "tracks":["Business Analytics", "Entrepreneurship"],
     "career":"Marketing, financial services, human resources, consulting, operations, entrepreneurship and management research.",
     "semesters":[
      ["Principles of Management","Introduction to Financial Accounts","Business Law","Business Statistics","Business Communication (AEC)","Spreadsheet Modelling (SEC)"],
      ["Organizational Behaviour","Industrial Law","Principles of Marketing","Business Environment","Ethics & Governance (VEC)","Negotiation & Pitching Skills"],
      ["Cost & Management Accounting","Consumer Behaviour","Human Resource Management","Information Technology in Business","Minor: Intro to Business Analytics","Digital Marketing Tools"],
      ["Financial Management","Production & Total Quality Management","Market Research","Entrepreneurship Management","Minor: Startup Valuation","ERP Systems Lab"],
      ["Logistics & Supply Chain Management","Corporate Communication & PR","Elective Major: Brand / Investment / Talent","Strategic Cost Management","Minor: Operations Analytics","Summer Internship Report"],
      ["Strategic Management","International Marketing & Trade","Operations Research","Elective Major: Retail / International Finance / OD","Minor: Project Management","Capstone Business Plan"],
      ["Business Transformation","Leadership and Change","Management Information Systems","Applied Research in Management","Minor Track Capstone","Honours Research Proposal"],
      ["Global Strategy","Advanced Business Analytics","Corporate Consulting Project","Management Dissertation","Industry Internship / OJT","Honours Thesis Defence"]],
     "courses":["Principles of Management","Organizational Behaviour","Principles of Marketing","Business Statistics","Cost & Management Accounting","Consumer Behaviour","Human Resource Management","Market Research","Entrepreneurship","Financial Management","Supply Chain & Logistics","Corporate Communication & PR","Brand Management","Investment Analysis","Talent Acquisition","Strategic Management","Operations Research"]},
    {"key":"psy", "short":"B.A. Psychology", "name":"B.A. Psychology", "fee":25000,
     "major":"Psychology", "tracks":["Sociology", "English Literature", "Human Resource Development"],
     "career":"Counselling support, community programmes, human resources, research assistance and further study in psychology. Clinical practice requires appropriate postgraduate training and registration.",
     "semesters":[
      ["Foundations of Psychology I","Biopsychology","Social Psychology I","Minor: Introduction to Sociology","Academic Writing (AEC)","Stress Management Workshop"],
      ["Foundations of Psychology II","Cognitive Processes","Social Psychology II","Minor: Indian Society & Culture","Human Rights & Gender Studies","Psychological First Aid"],
      ["Developmental Psychology","Abnormal Psychology I","Experimental Psychology & Lab","Minor: Media & Society","Interviewing & Listening Skills","Research Literacy"],
      ["Adult Development & Aging","Abnormal Psychology II","Psychological Testing & Assessment Lab","Minor: Organizational Behaviour","SPSS & Behavioural Data Lab","Ethics in Practice"],
      ["Counselling Psychology","Industrial & Organizational Psychology","Research Methodology & Statistics","Positive Psychology","Minor: Criminology & Forensic Studies","Practicum / Case Study I"],
      ["Clinical Psychology & Psychotherapy","Health & Community Psychology","Cross-Cultural Psychology","Neuropsychology","Minor: Rehabilitation Studies","Field Internship & Dissertation"],
      ["Advanced Counselling Practice","Psychological Interventions","Programme Evaluation","Advanced Research Seminar","Minor Track Capstone","Honours Research Proposal"],
      ["Community Mental Health","Neuropsychological Assessment","Evidence-Based Practice","Dissertation and Viva","Supervised Field Internship","Honours Thesis Defence"]],
     "courses":["Foundations of Psychology I","Foundations of Psychology II","Biopsychology","Social Psychology","Cognitive Processes","Developmental Psychology","Abnormal Psychology I","Abnormal Psychology II","Experimental Psychology Lab","Psychological Testing & Assessment","Counselling Psychology","Industrial & Organizational Psychology","Research Methodology & SPSS","Positive Psychology","Clinical Psychology","Neuropsychology","Rehabilitation Studies"]}
]

COURSE_DOMAIN = {
 "it":["Computing foundations and terminology","Core models, architecture and design","Applied methods, tools and implementation","Evaluation, ethics and current practice"],
 "com":["Concepts, institutions and terminology","Methods, standards and analytical frameworks","Applied cases, records and decision making","Regulation, ethics and contemporary practice"],
 "bms":["Management concepts and organisational context","Models, methods and decision frameworks","Applied cases, tools and implementation","Ethics, measurement and contemporary practice"],
 "psy":["Core constructs, history and terminology","Theories, evidence and research methods","Applied assessment, intervention or laboratory work","Ethics, culture and contemporary evidence"]
}

# Four subject-specific module themes per course; the loop expands each theme
# into learning content and an assessed application on its dedicated page.
MODULE_TOPICS = {
"it": {
"Programming in C": ["toolchain, tokens, types, expressions and formatted input/output", "selection, iteration, functions, scope and recursion", "arrays, strings, pointers, structures and dynamic memory", "file handling, preprocessor, modular compilation, debugging and algorithmic testing"],
"Database Management Systems": ["data models, relational algebra, ER diagrams and schema design", "SQL DDL/DML, joins, subqueries, views and integrity constraints", "functional dependencies, normalization, transactions and concurrency control", "indexes, query plans, authorization, backup and recovery"],
"Object-Oriented Programming with C++": ["classes, objects, constructors, encapsulation and operator overloading", "inheritance, polymorphism, virtual functions and abstract interfaces", "templates, standard library containers, exceptions and resource management", "file streams, reusable design, debugging and test-driven implementation"],
"Python Programming Lab": ["Python syntax, control flow, functions and modular programme structure", "lists, tuples, dictionaries, sets, comprehensions and iteration", "file formats, exceptions, packages and data validation", "data cleaning, small automation scripts, unit tests and reproducible lab records"],
"Data Structures & Algorithms": ["complexity analysis, recursion, abstraction and algorithm correctness", "arrays, linked lists, stacks, queues and hash tables", "trees, heaps, graphs, traversals and shortest-path reasoning", "searching, sorting, greedy methods, dynamic programming and benchmarking"],
"Operating Systems": ["system structure, processes, threads and process state", "CPU scheduling, synchronisation, deadlocks and concurrency", "memory allocation, virtual memory, paging and protection", "file systems, device management, security and performance monitoring"],
"Java Programming": ["JVM, types, classes, methods and object lifecycle", "inheritance, interfaces, polymorphism and package design", "collections, generics, exceptions and functional constructs", "streams, threads, persistence, unit testing and application packaging"],
"Software Engineering": ["requirements elicitation, user stories, feasibility and traceability", "architecture, UML, design principles and reusable patterns", "verification, validation, test design, quality metrics and configuration control", "Agile planning, estimation, risk, deployment, maintenance and ethics"],
"Web Technologies": ["semantic HTML, responsive CSS, accessibility and browser rendering", "JavaScript, state, React components, forms and client-side routing", "Node services, REST API contracts, data persistence and authentication", "security controls, automated testing, performance and cloud deployment"],
"Cyber Security": ["threat models, security objectives, cryptography and secure protocols", "identity, access control, network defence and endpoint protection", "vulnerability assessment, incident response and evidence handling", "risk governance, privacy, compliance, continuity and security testing"],
"Artificial Intelligence": ["problem formulation, state-space search, heuristics and constraint solving", "knowledge representation, logic, inference and probabilistic reasoning", "supervised learning, model evaluation, NLP and computer vision concepts", "responsible AI, bias, explainability, deployment and human oversight"],
"Internet of Things": ["sensors, actuators, microcontrollers and embedded programming", "device addressing, MQTT/HTTP protocols and wireless connectivity", "edge processing, cloud ingestion, telemetry and dashboard design", "device identity, threat protection, power use and deployment testing"],
"Cloud Computing & DevOps": ["service and deployment models, virtualisation and cloud architecture", "containers, infrastructure as code, configuration and network design", "CI/CD pipelines, release controls, observability and reliability", "identity, encryption, cost governance, backup and incident recovery"],
"Data Mining": ["data warehousing, ETL pipelines, dimensional models and data quality", "sampling, cleaning, feature preparation and exploratory statistics", "classification, clustering, association rules and anomaly detection", "validation, interpretation, privacy, deployment and monitoring"],
"Ethical Hacking": ["authorisation, scope, rules of engagement and reconnaissance", "asset discovery, enumeration, vulnerability analysis and safe exploitation", "web, network and cloud test methods with evidence preservation", "risk-rated reporting, remediation validation, disclosure and legal boundaries"],
"Big Data Analytics": ["distributed storage, partitioning, replication and data lake design", "parallel processing, Spark dataframes and batch transformation", "stream processing, event time, message queues and operational analytics", "data governance, privacy, quality, cost and scalable model evaluation"],
"Research Methodology": ["research questions, literature search, conceptual frameworks and hypotheses", "quantitative, qualitative and mixed-method design with sampling", "measurement, data collection, statistical analysis and validity", "research ethics, citation, reproducibility, dissertation writing and defence"]
},
"com": {
"Financial Accounting I & II": ["accounting principles, source documents, journal and ledger systems", "trial balance, adjustments, depreciation and final statements", "partnership, company and branch accounting cases", "standards, error correction, digital ledgers and statement interpretation"],
"Business Economics": ["scarcity, demand, supply, elasticity and consumer choice", "production, costs, market forms and firm decisions", "national income, inflation, employment and fiscal policy", "monetary policy, business cycles, Indian economy and current data"],
"Commercial Law": ["contract formation, offer, acceptance, consideration and capacity", "sale of goods, consumer protection and commercial remedies", "agency, partnership, company formation and governance", "digital commerce, statutory compliance, case interpretation and ethics"],
"Corporate Accounting": ["share capital, issue, forfeiture and redemption transactions", "company financial statements and disclosure requirements", "amalgamation, reconstruction and liquidation accounting", "consolidation concepts, standards, analysis and reporting controls"],
"Cost Accounting": ["cost concepts, classification, cost sheets and material control", "labour, overhead allocation, absorption and activity-based costing", "job, batch, process and service costing methods", "standard costing, variance analysis, budgets and managerial decisions"],
"Indian Financial System": ["financial markets, institutions, instruments and regulators", "banking operations, payment systems and credit creation", "money and capital markets, mutual funds and insurance", "financial inclusion, fintech, risk and current Indian policy"],
"Auditing & Assurance": ["assurance principles, appointment, independence and professional ethics", "audit planning, materiality, risk assessment and internal controls", "evidence, sampling, substantive procedures and working papers", "audit reports, fraud response, standards and digital audit practice"],
"Direct Taxation": ["income-tax framework, residential status and heads of income", "salary, house property, business income and deductions", "capital gains, other sources, total income and tax computation", "returns, advance tax, assessment, records and compliant advice"],
"Indirect Taxation / GST": ["GST structure, registration, supply, place and time of supply", "classification, valuation, rates, invoices and e-way documentation", "input tax credit, returns, payment, reconciliation and records", "audit, notices, appeals, compliance technology and case analysis"],
"Financial Management": ["financial objectives, time value, risk and return", "capital budgeting, cash-flow estimation and project appraisal", "cost of capital, capital structure and leverage decisions", "working capital, dividend policy, governance and financial planning"],
"International Business": ["trade theories, global institutions and market entry choices", "foreign exchange, balance of payments and trade finance", "cross-border operations, logistics, contracts and risk", "international strategy, ethics, sustainability and Indian policy"],
"Management Accounting": ["management information, cost behaviour and decision relevance", "budgeting, responsibility centres and performance measurement", "marginal costing, CVP analysis and short-run decisions", "variance analysis, dashboards, governance and strategic control"],
"Capital Markets": ["market structure, securities, intermediaries and regulation", "equity issuance, trading, settlement and market indices", "debt instruments, mutual funds, derivatives and risk", "disclosure, investor protection, market analysis and ethics"],
"Portfolio Management": ["investment objectives, asset classes and risk profiling", "valuation, return measurement and portfolio diversification", "asset allocation, performance attribution and rebalancing", "behavioural bias, regulation, suitability and investment reporting"],
"FinTech": ["digital payments, banking platforms and financial data", "open banking, APIs, distributed ledgers and digital identity", "credit analytics, robo-advice, regtech and cyber risk", "consumer protection, inclusion, privacy and fintech business models"],
"Commerce Research Methodology": ["research problem, literature review and conceptual propositions", "research design, sampling, questionnaire and secondary data", "descriptive and inferential analysis, interpretation and limitations", "research ethics, citation, report writing and presentation"],
"Business Analytics for Commerce": ["business data types, spreadsheet models and data quality", "descriptive statistics, visualisation and dashboard design", "forecasting, segmentation and decision support methods", "evidence-led recommendations, privacy and communication of uncertainty"]
},
"bms": {
"Principles of Management": ["management history, functions, levels and organisational context", "planning, objectives, decision models and strategy alignment", "organising, delegation, authority and coordination", "leadership, control, ethics, sustainability and contemporary practice"],
"Organizational Behaviour": ["individual differences, perception, learning and motivation", "teams, communication, conflict and negotiation", "leadership, power, culture and organisational change", "wellbeing, inclusion, ethics and evidence-based diagnosis"],
"Principles of Marketing": ["marketing environment, value, segmentation and positioning", "consumer insight, product decisions, branding and innovation", "pricing, channels, retail and integrated promotion", "digital metrics, responsible marketing and plan evaluation"],
"Business Statistics": ["data collection, classification, sampling and visual summaries", "probability, distributions and statistical inference", "correlation, regression, index numbers and time series", "business interpretation, spreadsheet analysis and decision limits"],
"Cost & Management Accounting": ["cost behaviour, classification, costing systems and records", "budgeting, standard costs and variance interpretation", "marginal analysis, CVP and managerial choice", "responsibility accounting, performance control and ethics"],
"Consumer Behaviour": ["consumer research, needs, perception and learning", "attitudes, motivation, personality and lifestyle", "social, cultural, family and digital influences", "journey mapping, ethical persuasion and evidence-based insight"],
"Human Resource Management": ["HR strategy, job analysis, workforce planning and recruitment", "selection, induction, learning and career development", "performance, rewards, employee relations and labour compliance", "inclusion, wellbeing, HR analytics and ethical practice"],
"Market Research": ["problem definition, research briefs and exploratory design", "sampling, survey instruments, interviews and field quality", "coding, analysis, insight synthesis and presentation", "research ethics, data protection and decision recommendations"],
"Entrepreneurship": ["opportunity discovery, customer problems and venture models", "market validation, value proposition and business planning", "venture finance, startup valuation and legal foundations", "scaling, impact, risk, pitching and entrepreneurial ethics"],
"Financial Management": ["financial goals, statements, time value and risk", "capital investment appraisal and project cash flows", "capital structure, financing sources and cost of capital", "working capital, budgets, controls and financial governance"],
"Supply Chain & Logistics": ["supply network design, demand and procurement", "inventory, warehousing, transport and distribution", "planning systems, service levels and supply analytics", "resilience, sustainability, sourcing ethics and performance"],
"Corporate Communication & PR": ["stakeholder mapping, corporate identity and communication strategy", "media relations, writing, events and public relations practice", "crisis response, reputation measurement and digital channels", "disclosure, accessibility, ethics and campaign evaluation"],
"Brand Management": ["brand identity, equity, positioning and consumer meaning", "brand architecture, naming, design and portfolio choices", "integrated campaigns, experience and digital communities", "brand measurement, protection, sustainability and growth"],
"Investment Analysis": ["investment objectives, markets, instruments and risk", "financial statement and industry analysis", "valuation of equity, fixed income and investment alternatives", "portfolio decisions, ethics, regulation and recommendation writing"],
"Talent Acquisition": ["workforce planning, role analysis and employer branding", "sourcing, screening, structured interviews and selection", "assessment, offer, onboarding and recruitment analytics", "fair hiring, accessibility, privacy and legal compliance"],
"Strategic Management": ["purpose, governance, external analysis and industry structure", "resources, capabilities, competitive and corporate strategy", "implementation, structure, leadership and strategic control", "innovation, global change, sustainability and case evaluation"],
"Operations Research": ["model formulation, decision variables and linear programming", "transportation, assignment and network optimisation", "inventory, queues, simulation and uncertainty", "sensitivity analysis, software solutions and managerial interpretation"]
},
"psy": {
"Foundations of Psychology I": ["psychology's history, goals, perspectives and scientific method", "biological, behavioural, cognitive and psychodynamic foundations", "sensation, perception, consciousness and learning", "research literacy, culture, ethics and applications"],
"Foundations of Psychology II": ["memory, thinking, language and intelligence", "motivation, emotion, personality and individual differences", "development, social context and psychological wellbeing", "integrated perspectives, evidence appraisal and ethical application"],
"Biopsychology": ["neurons, synapses, neurotransmission and research methods", "brain anatomy, nervous system and endocrine regulation", "sensory, motor, sleep and emotion systems", "plasticity, biopsychosocial evidence and ethical interpretation"],
"Social Psychology": ["social cognition, attribution, attitudes and persuasion", "self, identity, group processes and social influence", "prejudice, intergroup relations, aggression and prosocial behaviour", "culture, applied intervention, research evidence and ethics"],
"Cognitive Processes": ["attention, perception and cognitive architecture", "working, semantic and episodic memory", "language, reasoning, problem-solving and decision making", "cognitive assessment, experimental evidence and everyday applications"],
"Developmental Psychology": ["developmental theories, methods and prenatal foundations", "physical, cognitive and language development in childhood", "attachment, identity, adolescence and social-emotional development", "culture, risk, resilience and evidence-based support"],
"Abnormal Psychology I": ["models of psychopathology, classification and assessment", "anxiety, obsessive-compulsive and trauma-related presentations", "mood disorders, suicide risk and evidence-informed support", "culture, stigma, ethics and referral boundaries"],
"Abnormal Psychology II": ["psychotic, personality and dissociative presentations", "substance-related, eating and somatic symptom conditions", "assessment, differential formulation and treatment evidence", "risk, recovery, cultural formulation and professional ethics"],
"Experimental Psychology Lab": ["experimental design, variables, ethics and laboratory records", "perception, attention and psychophysics demonstrations", "learning, memory and reaction-time experiments", "data analysis, replication, interpretation and report writing"],
"Psychological Testing & Assessment": ["test construction, standardisation and psychometric principles", "reliability, validity, norms and culturally fair interpretation", "interview, observation and selected assessment instruments", "report writing, consent, confidentiality and limits of competence"],
"Counselling Psychology": ["counselling relationship, ethics, consent and boundaries", "listening, empathy, questioning and case formulation skills", "major counselling approaches and brief helping strategies", "referral, supervision, outcome review and culturally responsive practice"],
"Industrial & Organizational Psychology": ["work behaviour, job analysis and organisational research", "selection, training, performance and employee development", "motivation, teams, leadership and organisational climate", "wellbeing, inclusion, assessment ethics and evidence-based change"],
"Research Methodology & SPSS": ["research questions, literature search and study design", "sampling, measurement, surveys and ethical data collection", "SPSS data preparation, descriptive and inferential procedures", "interpretation, reproducibility, APA-style reporting and limitations"],
"Positive Psychology": ["wellbeing science, strengths and positive emotion", "resilience, meaning, relationships and engagement", "wellbeing measurement and intervention evaluation", "cultural context, critical evidence review and ethical application"],
"Clinical Psychology": ["clinical roles, formulation, assessment and ethical practice", "evidence-based psychotherapy principles and therapeutic alliance", "case conceptualisation, intervention planning and outcome measures", "risk, multidisciplinary care, referral and professional boundaries"],
"Neuropsychology": ["brain-behaviour relationships and neuroanatomical systems", "cognitive domains, screening and assessment principles", "developmental and acquired conditions with case interpretation", "rehabilitation, cultural validity, ethics and interdisciplinary care"],
"Rehabilitation Studies": ["disability models, participation and rehabilitation principles", "functional assessment, assistive support and person-centred planning", "community inclusion, family partnership and service coordination", "rights, accessibility, outcome evaluation and ethical practice"]
}
}

def course_records(program):
    records=[]
    for i,title in enumerate(program["courses"],1):
        family=COURSE_DOMAIN[program["key"]]
        focus=title.replace("&", "and")
        module_focus=MODULE_TOPICS[program["key"]][title]
        units=[
          (family[0], f"Study {module_focus[0]}. Define the key concepts, explain the assumptions that shape this topic, and distinguish commonly confused terms. Students prepare a concept map and support explanations with examples drawn from the discipline of {focus}."),
          (family[1], f"Examine {module_focus[1]}. Compare the principal frameworks and methods, interpret worked examples, and select an approach for a stated problem. Students document their reasoning, identify assumptions and evaluate the quality of available evidence in {focus}."),
          (family[2], f"Practise {module_focus[2]}. Apply a repeatable method to a realistic case, laboratory exercise or professional scenario; maintain an evidence trail; and check results against stated criteria. Students submit an applied artefact and explain how the method transfers to {focus}."),
          (family[3], f"Integrate {module_focus[3]}. Critique a recent case or study, consider professional standards, inclusion and relevant ethical or legal duties, and communicate a justified conclusion. Students identify limitations and propose a practical improvement grounded in evidence about {focus}.")]
        refbooks={
          "it":["Brookshear & Brylow, Computer Science: An Overview, Pearson", "Silberschatz, Korth & Sudarshan, Database System Concepts, McGraw-Hill", "Kurose & Ross, Computer Networking: A Top-Down Approach, Pearson"],
          "com":["Libby, Libby & Hodge, Financial Accounting, McGraw-Hill", "Mankiw, Principles of Economics, Cengage", "Clarkson, Miller & Cross, Business Law: Text and Cases, Cengage"],
          "bms":["Robbins & Coulter, Management, Pearson", "Kotler & Keller, Marketing Management, Pearson", "Robbins & Judge, Organizational Behavior, Pearson"],
          "psy":["Myers & DeWall, Psychology, Worth Publishers", "Morling, Research Methods in Psychology, W. W. Norton", "Field, Discovering Statistics Using IBM SPSS Statistics, SAGE"]
        }
        records.append({"code":f"{program['short'].replace('.','').replace(' ','').upper()}-{i:03d}","title":title,"credits":4 if i<=8 else 3,"units":units,
          "assessment":"Continuous Internal Assessment (CIA): 40 marks (two assessments, assignments/practical work and participation). External end-semester examination: 60 marks. Passing threshold: 40% overall, subject to university regulations.",
          "activity": ("Laboratory / practical portfolio: complete four guided exercises, maintain a reproducible record, submit a tested artefact and explain results in a viva." if program["key"]=="it" else "Case study / applied assignment: analyse a current institutional or industry case, state assumptions, support recommendations with credible evidence and present findings for peer review."),
          "books":refbooks[program["key"]]})
    return records

def add_page(doc, number, title, kicker="OFFICIAL INSTITUTIONAL PROSPECTUS 2026-27"):
    page=doc.new_page(width=PAGE_W,height=PAGE_H)
    page.draw_rect(fitz.Rect(0,0,PAGE_W,8),color=TEAL,fill=TEAL)
    page.insert_text((MARGIN,31),kicker,fontsize=7.7,fontname="helv",color=MUTED)
    page.insert_textbox(fitz.Rect(MARGIN,48,PAGE_W-MARGIN,95),title,fontsize=21,fontname="hebo",color=INK,lineheight=1.08)
    page.draw_line((MARGIN,103),(PAGE_W-MARGIN,103),color=(.82,.86,.89),width=.7)
    page.draw_line((MARGIN,PAGE_H-34),(PAGE_W-MARGIN,PAGE_H-34),color=(.82,.86,.89),width=.7)
    page.insert_text((MARGIN,PAGE_H-20),"Academic Office | Autonomous College affiliated to University of Mumbai",fontsize=7,fontname="helv",color=MUTED)
    page.insert_text((PAGE_W-MARGIN-43,PAGE_H-20),f"PAGE {number:03d} / 120",fontsize=7,fontname="hebo",color=TEAL)
    return page

def add_body(page, y, heading, body, size=9.1, max_y=PAGE_H-48):
    page.insert_text((MARGIN,y+11),heading,fontsize=11.5,fontname="hebo",color=TEAL)
    top=y+17
    box=fitz.Rect(MARGIN,top,PAGE_W-MARGIN,max_y)
    rest=page.insert_textbox(box,body,fontsize=size,fontname="helv",color=INK,lineheight=1.24)
    if rest < 0: raise ValueError(f"Page content overflow: {heading}")
    return top+box.height-rest+8

def add_lines(page,y,lines,size=9.2,leading=15,max_y=PAGE_H-48):
    for text in lines:
        remain=page.insert_textbox(fitz.Rect(MARGIN,y,PAGE_W-MARGIN,max_y),text,fontsize=size,fontname="helv",color=INK,lineheight=1.24)
        if remain<0: raise ValueError(f"Page {page.number+1} overflows")
        used=max_y-y-remain
        y+=used+leading
    return y

def basic_page(doc, number, title, sections):
    p=add_page(doc,number,title); y=120
    for heading,body in sections: y=add_body(p,y,heading,body)
    return p

def render_cover(doc):
    p=add_page(doc,1,"Official Institutional Prospectus 2026-27")
    p.draw_rect(fitz.Rect(MARGIN,145,PAGE_W-MARGIN,660),color=TEAL,fill=(.95,.98,.97),width=1.2)
    p.insert_textbox(fitz.Rect(76,205,PAGE_W-76,280),"AUTONOMOUS COLLEGE\nAFFILIATED TO UNIVERSITY OF MUMBAI",fontsize=19,fontname="hebo",color=TEAL,align=1,lineheight=1.35)
    p.insert_textbox(fitz.Rect(83,320,PAGE_W-83,425),"NEP 2020\nMULTIDISCIPLINARY UNDERGRADUATE PROGRAMMES",fontsize=23,fontname="hebo",color=INK,align=1,lineheight=1.2)
    p.insert_textbox(fitz.Rect(90,460,PAGE_W-90,535),"B.Sc. Information Technology | B.Com\nBachelor of Management Studies | B.A. Psychology",fontsize=12,fontname="helv",color=MUTED,align=1,lineheight=1.5)
    p.insert_text((155,610),"ACADEMIC YEAR 2026-27   |   MUMBAI, MAHARASHTRA",fontsize=9,fontname="hebo",color=TEAL)

def render_program(doc,p,base):
    page=add_page(doc,base,f"{p['name']} | Programme Overview")
    y=120
    y=add_body(page,y,"Programme identity and outcomes",f"Major: {p['major']}.\nMinor tracks: {', '.join(p['tracks'])}.\nCareer and further-study pathways: {p['career']}")
    y=add_body(page,y,"Annual fee breakdown",f"Annual tuition and programme charges total INR {p['fee']:,} per year. Semester instalment guide: INR {p['fee']//2:,} per semester. Refer to the fee schedule and published notices for deadlines, eligible concessions and refund terms.")
    add_body(page,y,"Programme design and progression","The first six semesters form the three-year bachelor's degree structure. Semesters 7 and 8 provide advanced multidisciplinary study and the Honours / Honours with Research pathway, including a supervised research proposal, internship or dissertation as applicable. Minor-track choices are subject to availability, prerequisites and academic advising.")
    for sem,subjects in enumerate(p["semesters"],1):
        n=base+sem
        page=add_page(doc,n,f"{p['short']} | Semester {sem} Curriculum")
        y=119
        page.insert_textbox(fitz.Rect(MARGIN,y,PAGE_W-MARGIN,y+32),"Semester outcomes: integrate major knowledge with a selected minor, complete ability and value enhancement requirements, and demonstrate learning through assessed applied work.",fontsize=9,fontname="helv",color=MUTED,lineheight=1.2); y+=41
        page.draw_rect(fitz.Rect(MARGIN,y,PAGE_W-MARGIN,y+25),color=TEAL,fill=TEAL)
        page.insert_text((MARGIN+8,y+17),"COURSE / COMPONENT",fontsize=8,fontname="hebo",color=(1,1,1)); page.insert_text((PAGE_W-MARGIN-100,y+17),"TYPE     CREDITS",fontsize=8,fontname="hebo",color=(1,1,1)); y+=29
        for i,subject in enumerate(subjects):
            h=31 if len(subject)<54 else 39
            page.draw_rect(fitz.Rect(MARGIN,y,PAGE_W-MARGIN,y+h),color=(.85,.88,.91),fill=(1,1,1),width=.4)
            page.insert_textbox(fitz.Rect(MARGIN+7,y+5,PAGE_W-MARGIN-110,y+h-3),subject,fontsize=8.7,fontname="helv",color=INK,lineheight=1.1)
            kind="Major" if i<4 else ("Minor" if "Minor:" in subject else "Elective")
            page.insert_text((PAGE_W-MARGIN-100,y+18),f"{kind}   {4 if i<4 else 3}",fontsize=8,fontname="helv",color=MUTED); y+=h
        add_body(page,y+8,"Assessment and advising note","A nominal semester load is approximately 22 credits. The approved course registration, credit allocation, prerequisites and assessment scheme published by the college and University of Mumbai take precedence. Students should meet the programme coordinator before selecting an elective or minor.",size=8.8)
    records=course_records(p)
    for idx,course in enumerate(records):
        n=base+9+idx
        page=add_page(doc,n,f"{p['short']} | Course Syllabus {course['code']}")
        y=116
        page.insert_textbox(fitz.Rect(MARGIN,y,PAGE_W-MARGIN,y+43),course["title"],fontsize=16,fontname="hebo",color=INK,lineheight=1.08); y+=50
        page.draw_rect(fitz.Rect(MARGIN,y,PAGE_W-MARGIN,y+31),color=TEAL,fill=PALE,width=.5)
        page.insert_text((MARGIN+8,y+20),f"Course code: {course['code']}   |   Credits: {course['credits']}   |   Contact: 4 hours/week   |   Assessment: CIA 40 / External 60",fontsize=8,fontname="hebo",color=TEAL); y+=43
        for unit,(heading,body) in enumerate(course["units"],1):
            y=add_body(page,y,f"Unit {unit}: {heading}",body,size=8.7,max_y=PAGE_H-135)
        y=add_body(page,y,"Assessment plan",course["assessment"],size=8.3,max_y=PAGE_H-105)
        y=add_body(page,y,"Practical / case assignment",course["activity"],size=8.3,max_y=PAGE_H-65)
        page.insert_text((MARGIN,PAGE_H-82),"Reference books",fontsize=8.5,fontname="hebo",color=TEAL)
        page.insert_textbox(fitz.Rect(MARGIN,PAGE_H-76,PAGE_W-MARGIN,PAGE_H-43),"\n".join(f"- {book}" for book in course["books"]),fontsize=7,fontname="helv",color=INK,lineheight=1.05)

def render():
    doc=fitz.open()
    render_cover(doc)
    p=add_page(doc,2,"A Message from the Principal")
    add_body(p,130,"Welcome to the 2026-27 academic year","Our autonomous college is committed to rigorous learning, inclusive opportunity and responsible scholarship. This prospectus describes a multidisciplinary undergraduate experience aligned to the National Education Policy 2020 framework and the University of Mumbai pattern. It brings together clear academic expectations, practical learning, student support and routes for progression.")
    add_body(p,270,"Learning with purpose","Students are encouraged to connect disciplinary foundations with communication, quantitative reasoning, digital fluency, civic responsibility and field experience. Faculty will support academic advising, timely feedback and a culture of inquiry. The Honours and research pathway extends this foundation through advanced study and supervised investigation.")
    add_body(p,420,"A note on official requirements","This handbook is a planning and student information resource. Course availability, statutory eligibility, fee notifications, examination rules, scholarship conditions and deadlines can change through official notices. Where a notice differs from this prospectus, the latest approved college or University of Mumbai regulation governs. Students should retain receipts, acknowledgements and examination records.")
    add_body(p,590,"With best wishes","Principal\nOffice of the Principal\nAutonomous College, Mumbai")
    p=add_page(doc,3,"Table of Contents")
    toc=[("Cover and Principal's Message","1-2"),("Degree Framework, Credits and Regulations","4-6"),("Fees, Concessions, Scholarships and Procedures","7-10")]
    for i,pr in enumerate(PROGRAMS):
        base=11+i*26
        toc += [(f"{pr['short']} Programme Overview",str(base)),(f"{pr['short']} Semester 1-8 Curriculum",f"{base+1}-{base+8}"),(f"{pr['short']} Detailed Course Syllabi",f"{base+9}-{base+25}")]
    toc += [("Accessibility and Equal Opportunity","115"),("Safety, Anti-Ragging and Grievance Redressal","116"),("Library, Labs and Sports Facilities","117"),("Academic Calendar 2026-27","118"),("Faculty Directory","119"),("Administrative Counter Directory","120")]
    y=120
    for label,pages in toc:
        p.insert_text((MARGIN,y+12),label,fontsize=9.2,fontname="helv",color=INK)
        p.insert_text((PAGE_W-MARGIN-70,y+12),pages,fontsize=9.2,fontname="hebo",color=TEAL)
        p.draw_line((MARGIN,y+17),(PAGE_W-MARGIN-75,y+17),color=(.87,.89,.91),width=.35); y+=23

    basic_page(doc,4,"NEP 2020 | Multidisciplinary UG Framework",[("Programme duration and exit awards","1 Year (2 Semesters, 44 Credits): Undergraduate Certificate.\n2 Years (4 Semesters, 88 Credits): Undergraduate Diploma.\n3 Years (6 Semesters, 132 Credits): Bachelor's Degree.\n4 Years (8 Semesters, 176 Credits): Bachelor's Degree with Honours / Honours with Research.\nExit recognition requires completion of the prescribed credits, courses and any applicable vocational or internship requirements."),("Flexible, multidisciplinary learning","The framework combines major depth, minor breadth, open electives and skill-based learning. Students may build a coherent academic pathway while meeting prerequisites, credit requirements and progression conditions approved for their programme."),("Research pathway","The research route includes advanced methods, a supervised proposal, research integrity training, dissertation work and a final viva or defence. Allocation to a research supervisor is subject to academic standing and departmental capacity.")])
    basic_page(doc,5,"Credit Distribution Matrix",[("Credit-bearing course components","DSC - Discipline Specific Core / Major: 40-50% of programme credits.\nDSM - Discipline Specific Minor: 12-20%.\nOE - Open Electives: 8-12%.\nVSC - Vocational Skill Courses: 4-8%.\nSEC - Skill Enhancement Courses: 4-8%.\nAEC - Ability Enhancement, including English / Modern Indian Language: 4-8%.\nVEC - Value Education: 2-5%.\nIKS - Indian Knowledge System: at least one approved learning experience as scheduled.\nFP/OJT - Field Project / On-the-Job Training / Internship: 4-10%, according to programme and year."),("Credit interpretation","One credit represents the prescribed learning effort under the approved academic regulations. Credits are awarded only after successful completion of the learning outcomes and assessment. Semester course registrations and exact credit values are published in the approved curriculum and may vary by course."),("Academic advising","Students should review the programme map with their department before changing minor or elective choices. Timetable capacity, prerequisites, attendance and completed credits affect registration.")])
    basic_page(doc,6,"Examinations, Grading and Academic Regulations",[("Assessment and attendance","Assessment follows a 60:40 External-to-Internal split: 60 marks end-semester examination and 40 marks Continuous Internal Assessment (CIA). Minimum 75% attendance is mandatory, subject to approved university provisions. CIA may include tests, assignments, practicals, presentations and participation as specified in course outlines."),("Ten-point grading scale","Indicative grade-point bands: O 10 (90-100); A+ 9 (80-89); A 8 (70-79); B+ 7 (60-69); B 6 (55-59); C 5 (50-54); D 4 (40-49); F 0 (below 40). SGPA is credit-weighted grade points for a semester; CGPA is the cumulative credit-weighted grade point average. Official university conversion and rounding rules apply."),("Passing and ATKT","A minimum 40% overall is required to pass a course, subject to separate minimums in internal and external components notified by the university. Allowed To Keep Terms (ATKT) progression is governed by the current University of Mumbai ordinances, programme rules and backlog limits. Students must clear failed courses within the permitted examination attempts and progression window."),("Examination conduct","Carry college identity and hall ticket, follow the seating and permitted-material instructions, and raise discrepancies with the Exam Cell before the paper begins. Malpractice, impersonation or disruption is handled under university and college examination rules.")])
    basic_page(doc,7,"Annual & Semester Fee Structure",[("Programme fee matrix","B.Sc. Information Technology: Tuition INR 32,000 + Lab & Computer Usage INR 6,500 + Library & Exam INR 3,500 = INR 42,000 annually; INR 21,000 per semester.\nB.Com: Tuition INR 14,500 + Library & Welfare INR 2,500 + Exam INR 2,000 = INR 19,000 annually; INR 9,500 per semester.\nBMS: Tuition INR 28,000 + Management Case-Study & Workshop INR 5,000 + Library & Exam INR 3,000 = INR 36,000 annually; INR 18,000 per semester.\nB.A. Psychology: Tuition INR 18,000 + Psychology Testing & Counselling Lab INR 4,500 + Library & Exam INR 2,500 = INR 25,000 annually; INR 12,500 per semester."),("Installment dates and late fee","Installment 1 due July 15; Installment 2 due December 15. Late fee: INR 100 per day after the notified due date. Pay only through the college's approved channels and retain the official receipt."),("Refund policy","Withdrawal and fee refund requests must be submitted in writing to the Accounts Office with the original receipt and admission documents. Refund amounts and processing deductions follow the latest University of Mumbai and Maharashtra Government schedule applicable on the date of withdrawal. No verbal assurance changes the published schedule.")])
    basic_page(doc,8,"Institutional Fee Waiver and EBC Concession",[("Institutional 50% tuition concession","Indicative eligibility: annual family income below INR 2,50,000 and academic marks of at least 60%. Eligibility is verified against current institutional policy, available funds and supporting documents. A concession is not automatic until approved in writing."),("Application steps - Form FW-102","1. Obtain and complete Form FW-102. 2. Attach a current Tahsildar Income Certificate. 3. Attach the latest marksheet and Aadhaar copy. 4. Attach admission confirmation and fee receipt if requested. 5. Submit to the Financial Aid Office before September 30. 6. Obtain a stamped acknowledgement and respond promptly to verification queries."),("Student responsibility","Report household income accurately and disclose other aid where required. False declarations may result in cancellation, recovery of benefits and disciplinary action. Students should budget for the full fee until a written award is issued.")])
    basic_page(doc,9,"Government Scholarships and External Aid",[("MahaDBT Post-Matric schemes","SC/ST/OBC/EWS applicants may be considered for Post-Matric reimbursement where current scheme criteria are met; the prospectus reference threshold is family income below INR 8,00,000. Category, domicile, course, attendance, fee and income requirements vary by scheme. Apply through the official MahaDBT portal and follow the current government notice."),("Minority scholarships","Eligible minority students may apply under current central or state schemes. Confirm notified community definitions, income ceilings, academic progression, bank verification and application dates on official government portals."),("Rajarshi Shahu Maharaj assistance","Eligible students may apply for current Rajarshi Shahu Maharaj education support as applicable to their category, course and domicile. Check the official scheme notification for current income limits and benefits."),("Common document checklist","Aadhaar / identity proof; domicile or residence proof where applicable; current income certificate; category certificate and validity where applicable; previous marksheets; admission and fee receipts; bank details in the student's name; and a current photograph. Upload legible files and track application status. The official scheme authority makes the final eligibility decision.")])
    basic_page(doc,10,"Administrative Procedures | Student SOP",[("Fee waiver - Financial Aid Office","Use Form FW-102. Attach Tahsildar Income Certificate, marksheet and Aadhaar. Submit before September 30 and keep the acknowledgement. Ask Financial Aid about missing documents; do not assume approval until the award is issued."),("Bonafide Certificate - Registrar","Submit a written request, Fee Receipt, College ID and INR 50 at Counter 1. Collect the certificate at Counter 2 after 2 working days. Check name, course and purpose before leaving."),("Hostel Admission - Warden Office","For eligible outstation students residing more than 40 km away: submit Form H-01 within 7 days; attach residence proof, doctor's medical certificate, 2 photographs and guardian consent; pay INR 27,000 deposit. Annual hostel charge is INR 54,000, subject to current allotment notice."),("Exam registration - Exam Cell","Register 21 days before exams. Confirm at least 75% attendance and clear library/lab dues. Submit the signed examination form and grade cards. Download the hall ticket 5 days before the exam and immediately report errors to the Exam Cell."),("Common controls","Use official counters and portals only. Keep copies of submitted documents, payment references and written replies. Request an acknowledgement for every physical submission.")])

    for i,p in enumerate(PROGRAMS): render_program(doc,p,11+i*26)

    basic_page(doc,115,"Equal Opportunity & Accessibility Cell",[("Location and services","The Equal Opportunity & Accessibility Cell is located in Room 104. It coordinates reasonable accommodations, screen-reader-enabled lab access, accessible learning resources, assistive technology orientation and referrals to remedial classes."),("PwD examination support","Students seeking a scribe, extra time or other examination accommodations should apply through the cell and Exam Cell with current disability documentation and the prescribed university forms by the notified deadline. Scribe eligibility, qualification, undertaking, reporting and permitted assistance follow current University of Mumbai rules. The scribe records the candidate's dictated answers and must not interpret or alter them."),("Inclusive learning","Request accessible formats early. Faculty and the cell coordinate accessible documents, seating, lab access and remedial support while protecting student privacy. Urgent barriers can be reported to the Principal's office.")])
    basic_page(doc,116,"Safety, Anti-Ragging and Grievance Redressal",[("Anti-ragging policy","Ragging, harassment, coercion or humiliating conduct is prohibited on campus, in hostels, online and during college activities. Report concerns promptly to the Anti-Ragging Committee or Principal. The college will record the complaint, protect confidentiality to the extent possible and follow applicable UGC and government rules."),("Internal Complaints Committee (ICC)","The ICC receives complaints relating to sexual harassment under applicable law and institutional policy. Complaints may be submitted through the designated written channel or to the Presiding Officer. Interim support, fair inquiry and confidentiality are handled under the governing procedure."),("Student grievance escalation matrix","Level 1: Class mentor / course coordinator. Level 2: Head of Department. Level 3: Student Grievance Redressal Committee. Level 4: Principal / statutory committee or the University as applicable. Include dates, documents and requested resolution. Emergency or immediate safety concerns go directly to campus security and the Principal.")])
    basic_page(doc,117,"Library, Digital Repository, Labs & Sports",[("Central Library","Borrow and renew materials using a valid college identity. Observe due dates, quiet-study rules and care requirements. Lost or damaged materials may incur replacement charges under library rules. Clear outstanding dues before exam registration."),("Digital repository","Access licensed e-books, journals and course reserves using institutional credentials. Respect copyright and licence restrictions; do not redistribute subscription content. Report inaccessible resources to library staff."),("Computer and specialist laboratories","Use assigned credentials, follow lab safety and acceptable-use rules, and save work to approved storage. Do not install unapproved software or access another user's files. Report equipment faults before use. Psychology testing materials are restricted to supervised, ethical educational use."),("Sports complex","Register with the Sports Office, follow coach and facility instructions, use protective equipment and report injuries. Facility bookings and team selection follow the annual sports notice.")])
    basic_page(doc,118,"Academic Calendar 2026-27",[("Indicative Odd Semester","Orientation and registration: June 22-30, 2026. Classes commence: July 1. CIA 1: August 10-14. CIA 2: September 21-25. Teaching concludes: October 31. Prelim examinations: November 2-10. Semester-end examinations: November 16-December 5, 2026."),("Indicative Even Semester","Classes commence: January 4, 2027. CIA 1: February 8-12. CIA 2: March 15-19. Teaching concludes: April 24. Prelim examinations: April 26-May 4. Semester-end examinations: May 10-29, 2027."),("Convocation and holidays","Result processing and project vivas: June 2027. Convocation: date to be announced by the university. Public holidays, examination timetables and any revisions are notified separately; the latest college calendar prevails."),("Student planning","Review the published timetable and exam circular each term. Attendance, assignment, examination and fee dates remain the student's responsibility.")])
    basic_page(doc,119,"Departmental Faculty Directory",[("Information Technology","Programme Coordinator: Dr. Asha Kulkarni - it.office@eduassist.example. Faculty advising: Monday-Friday, 10:30-12:30, Department Office, Room 302. Laboratory coordination: it.lab@eduassist.example."),("Commerce","Programme Coordinator: Prof. Meera Shah - commerce.office@eduassist.example. Faculty advising: Monday-Friday, 11:00-13:00, Commerce Office, Room 214."),("Management Studies","Programme Coordinator: Prof. Rohan Desai - bms.office@eduassist.example. Faculty advising: Tuesday and Thursday, 11:00-13:00, Management Office, Room 221."),("Psychology","Programme Coordinator: Dr. Nandita Rao - psychology.office@eduassist.example. Faculty advising: Monday and Wednesday, 12:00-14:00, Psychology Office, Room 118. Counselling Lab bookings: psychology.lab@eduassist.example."),("Contact note","Directory entries are institutional sample contacts for this prospectus edition. Verify current faculty assignments and contact details through the college office before sending personal or confidential information.")])
    basic_page(doc,120,"Administrative Counter Directory",[("Counter 1 - Fees and receipts","Monday-Friday, 10:00-14:00. Accounts Office, Ground Floor. fees.office@eduassist.example. Fee payments, receipts and fee-waiver intake."),("Counter 2 - Certificates","Monday-Friday, 10:30-14:30. Registrar Office, Ground Floor. registrar@eduassist.example. Bonafide and routine student certificates."),("Counter 3 - Admissions and records","Monday-Friday, 10:00-15:00. Student Records, Ground Floor. records@eduassist.example. Admission documents, enrolment and profile corrections."),("Counter 4 - Examination Cell","Monday-Friday, 10:30-15:00. Examination Block, Room 106. exams@eduassist.example. Exam registration, hall tickets, grade cards and timetable queries."),("Counter 5 - Financial Aid and scholarships","Monday-Friday, 11:00-14:00. Student Services, Room 104. aid.office@eduassist.example. FW-102, scholarship documents and application tracking."),("Counter 6 - Hostel and student support","Monday-Friday, 10:00-14:00. Warden / Student Support Office. hostel@eduassist.example; support@eduassist.example. Hostel applications, support referrals and grievance routing."),("Service practice","Carry college identity and relevant records. Obtain a dated acknowledgement for submissions. Do not email Aadhaar, bank or medical documents unless staff directs you to an approved secure channel.")])

    if len(doc)!=120: raise AssertionError(f"Expected 120 pages, got {len(doc)}")
    doc.set_metadata({"title":"Official Institutional Prospectus 2026-27 - NEP 2020 Programmes","author":"Academic Office, Autonomous College affiliated to University of Mumbai","subject":"Programme curricula, detailed syllabi, academic regulations and student procedures"})
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    doc.save(OUTPUT,garbage=4,deflate=True)
    check=fitz.open(OUTPUT)
    assert check.page_count==120
    assert "Table of Contents" in check[2].get_text()
    assert "Research Methodology" in check[35].get_text()
    assert "Administrative Counter Directory" in check[119].get_text()
    print(f"Created and verified {OUTPUT} - {check.page_count} pages")

if __name__=="__main__": render()
