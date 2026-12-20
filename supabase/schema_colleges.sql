-- Campus Compass multi-college scope and scholarship provenance migration.
alter table public.documents
  add column if not exists college_name text not null default 'General / All Colleges';
create index if not exists documents_college_status_idx
  on public.documents (college_name, status);

alter table public.scholarships
  add column if not exists provider_type text not null default 'COLLEGE',
  add column if not exists college_name text not null default 'All Colleges',
  add column if not exists government_body text;

alter table public.scholarships drop constraint if exists scholarships_provider_type_check;
update public.scholarships set provider_type = 'COLLEGE' where provider_type = 'INSTITUTIONAL';
alter table public.scholarships add constraint scholarships_provider_type_check
  check (provider_type in ('COLLEGE', 'STATE_GOVT', 'CENTRAL_GOVT'));
create index if not exists scholarships_scope_active_idx
  on public.scholarships (provider_type, college_name, is_active);

-- Backfill existing rows to an explicit institutional scope.
alter table public.scholarships drop constraint if exists scholarships_provider_scope_check;
alter table public.scholarships add constraint scholarships_provider_scope_check
  check ((provider_type = 'COLLEGE' and college_name in (
    'All Colleges','KC College','Lala Lajpat Rai College','K.P.B. Hinduja College',
    'Jai Hind College','Burhani College','St. Xavier''s College (Autonomous)','Mithibai College'
  )) or (provider_type in ('STATE_GOVT','CENTRAL_GOVT') and college_name = 'All Colleges'));

insert into public.scholarships
  (name, description, min_percentage, max_income, eligible_courses, required_documents, deadline, official_url, is_active, provider_type, college_name, government_body)
select v.name, v.description, v.min_percentage, v.max_income, v.eligible_courses, v.required_documents, v.deadline::date, v.official_url, true, v.provider_type, v.college_name, v.government_body
from (values
  ('Xavier Merit and Need Grant','Institutional tuition assistance for academically strong students with demonstrated financial need.',70::numeric,500000::numeric,array['All courses']::text[],array['Application form','Income certificate','Previous marksheet']::text[],'2027-08-31','https://xaviers.edu', 'COLLEGE','St. Xavier''s College (Autonomous)',null),
  ('Xavier Women in STEM Award','Annual support for women pursuing science, technology, mathematics, or computing programmes.',65::numeric,600000::numeric,array['BSc.IT','BSc','Science']::text[],array['Marksheets','Income certificate','Personal statement']::text[],'2027-09-15','https://xaviers.edu','COLLEGE','St. Xavier''s College (Autonomous)',null),
  ('KC College Merit Assistance','Fee assistance for high-performing KC College students enrolled in undergraduate programmes.',75::numeric,550000::numeric,array['All courses']::text[],array['Marksheets','Income certificate','College ID']::text[],'2027-08-30','https://kccollege.edu.in','COLLEGE','KC College',null),
  ('KC College Commerce Support Grant','Need-based support for commerce and management students with satisfactory academic progress.',60::numeric,450000::numeric,array['B.Com','BMS']::text[],array['Previous marksheet','Income certificate']::text[],'2027-09-10','https://kccollege.edu.in','COLLEGE','KC College',null),
  ('Jai Hind Academic Excellence Award','Merit award for students with strong academic performance and active campus participation.',80::numeric,800000::numeric,array['All courses']::text[],array['Marksheets','Activity record']::text[],'2027-08-20','https://www.jaihindcollege.com','COLLEGE','Jai Hind College',null),
  ('Jai Hind Financial Aid','Means-tested tuition relief for continuing students facing documented financial hardship.',55::numeric,400000::numeric,array['All courses']::text[],array['Income certificate','Fee receipt','Marksheets']::text[],'2027-09-05','https://www.jaihindcollege.com','COLLEGE','Jai Hind College',null),
  ('Mithibai Merit Scholarship','Merit assistance for undergraduate students who maintain the college academic standard.',80::numeric,700000::numeric,array['All courses']::text[],array['Marksheets','College ID']::text[],'2027-08-31','https://mithibai.ac.in','COLLEGE','Mithibai College',null),
  ('Mithibai Student Support Fund','Need-based support for students with family income constraints and satisfactory attendance.',60::numeric,500000::numeric,array['All courses']::text[],array['Income certificate','Attendance record','Marksheets']::text[],'2027-09-12','https://mithibai.ac.in','COLLEGE','Mithibai College',null),
  ('Lala Lajpat Rai College EWS Aid','College fee assistance for eligible students from economically weaker households.',60::numeric,300000::numeric,array['All courses']::text[],array['Income certificate','Aadhaar','Previous marksheet']::text[],'2027-09-15','https://llim.edu','COLLEGE','Lala Lajpat Rai College',null),
  ('Lala Lajpat Rai Academic Award','Academic merit award for undergraduate students with consistent results.',75::numeric,600000::numeric,array['All courses']::text[],array['Marksheets','College ID']::text[],'2027-08-31','https://llim.edu','COLLEGE','Lala Lajpat Rai College',null),
  ('Hinduja College Merit Scholarship','Merit-based assistance for students who meet the academic threshold and demonstrate financial need.',70::numeric,500000::numeric,array['All courses']::text[],array['Marksheets','Income certificate']::text[],'2027-09-01','https://www.hindujacollege.com','COLLEGE','K.P.B. Hinduja College',null),
  ('Hinduja College Commerce Grant','Support for commerce students to continue their degree programme.',60::numeric,400000::numeric,array['B.Com']::text[],array['Marksheets','Income certificate','Fee receipt']::text[],'2027-09-15','https://www.hindujacollege.com','COLLEGE','K.P.B. Hinduja College',null),
  ('Burhani College Need-Based Bursary','Need-based bursary for eligible undergraduate students with satisfactory progress.',55::numeric,350000::numeric,array['All courses']::text[],array['Income certificate','Marksheets','Fee receipt']::text[],'2027-09-10','https://burhanicollege.edu.in','COLLEGE','Burhani College',null),
  ('Burhani College Academic Excellence Award','Annual merit award recognizing high-performing students across programmes.',80::numeric,700000::numeric,array['All courses']::text[],array['Marksheets','College ID']::text[],'2027-08-31','https://burhanicollege.edu.in','COLLEGE','Burhani College',null),
  ('MahaDBT Post-Matric Scholarship','Maharashtra post-matric support for eligible SC, ST, OBC, EWS and other notified categories; final eligibility follows the current scheme rules.',50::numeric,800000::numeric,array[]::text[],array['Aadhaar','Income certificate','Caste/category certificate','Previous marksheet']::text[],'2027-10-31','https://mahadbt.maharashtra.gov.in','STATE_GOVT','All Colleges','Government of Maharashtra (MahaDBT)'),
  ('Rajarshi Chhatrapati Shahu Maharaj Shikshan Shulkh Shishyavrutti','Maharashtra fee reimbursement scheme for eligible economically weaker students in approved courses.',60::numeric,800000::numeric,array[]::text[],array['Domicile certificate','Income certificate','Aadhaar','Admission proof']::text[],'2027-10-31','https://mahadbt.maharashtra.gov.in','STATE_GOVT','All Colleges','Government of Maharashtra (MahaDBT)'),
  ('National Scholarship Portal Post-Matric Scheme','Central post-matric scholarship listing for eligible students; scheme-specific category, income and course rules apply.',50::numeric,250000::numeric,array[]::text[],array['Aadhaar','Income certificate','Previous marksheet','Bank details']::text[],'2027-10-31','https://scholarships.gov.in','CENTRAL_GOVT','All Colleges','Government of India (NSP)'),
  ('AICTE Pragati and Saksham Scholarships','Central assistance for eligible girl students and students with disabilities admitted to approved AICTE programmes.',60::numeric,800000::numeric,array['AICTE-approved programmes']::text[],array['Admission proof','Income certificate','Aadhaar','Disability certificate if applicable']::text[],'2027-11-15','https://www.aicte-india.org/schemes/students-development-schemes','CENTRAL_GOVT','All Colleges','Government of India (NSP / AICTE)'),
  ('Minority Affairs Post-Matric Scholarship','Central minority student scheme subject to the current Ministry of Minority Affairs notification and verified criteria.',50::numeric,250000::numeric,array[]::text[],array['Minority declaration','Income certificate','Marksheets','Bank details']::text[],'2027-10-31','https://www.minorityaffairs.gov.in','CENTRAL_GOVT','All Colleges','Ministry of Minority Affairs (Government of India)')
) as v(name,description,min_percentage,max_income,eligible_courses,required_documents,deadline,official_url,provider_type,college_name,government_body)
where not exists (select 1 from public.scholarships s where s.name = v.name and s.college_name = v.college_name);

comment on table public.scholarships is 'Campus Compass discovery list; demo college-specific entries must be confirmed with the named college. Government entries summarize sample discovery metadata, not an eligibility determination.';
update public.scholarships
set description = 'Demonstration listing; confirm availability and current terms directly with the college. ' || description
where provider_type = 'COLLEGE'
  and name in ('Xavier Merit and Need Grant','Xavier Women in STEM Award','KC College Merit Assistance','KC College Commerce Support Grant','Jai Hind Academic Excellence Award','Jai Hind Financial Aid','Mithibai Merit Scholarship','Mithibai Student Support Fund','Lala Lajpat Rai College EWS Aid','Lala Lajpat Rai Academic Award','Hinduja College Merit Scholarship','Hinduja College Commerce Grant','Burhani College Need-Based Bursary','Burhani College Academic Excellence Award')
  and description not like 'Demonstration listing;%';
