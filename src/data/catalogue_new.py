"""
New services added after the second round of forms came in.

Covers: Immigration and citizenship, Housing and land, Family / registration,
Senior care / NAB, plus new additions to existing categories
(BLA building/boat removal, CAIPO name reservation forms, NIS self-employed
and pensioner declaration, YDP Digital Media Programme).

Long-form overviews and assumptions live in extensions_3.py.
"""

from .catalogue import (
    BLA, NIS, CAFFAIRS, MOY,
    IMMIGRATION, NHC, MIN_HOUSING, REGISTRATION, NAB,
)

SERVICES_NEW = [

    # ================================================================ #
    # ADDITIONS TO EXISTING CATEGORIES
    # ================================================================ #

    {
        "slug": "permit-to-remove-building-house-boat",
        "title": "Apply for a permit to move a building, house or boat",
        "category": "driving-and-transport",
        "description": "Apply for a Barbados Licensing Authority permit to move a building, house or boat on public roads.",
        "summary": ["If you are planning to move a building, a house or a boat across public roads, you must get a permit from the Barbados Licensing Authority before you start."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address and phone number",
                "the size, weight and description of what you are moving",
                "the start and end addresses",
                "the proposed route and date of the move",
                "the name of the contractor or transport company doing the move",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID"},
                {"name": "Route plan"},
                {"name": "Proof of insurance for the contractor"},
                {"name": "Proof of payment of any escort or permit fees"},
            ],
        },
        "how_to_apply": {
            "options": [
                {"heading": "In person", "content": ["Hand the completed Application to Remove a Building, House or Boat to the Barbados Licensing Authority."]},
            ],
        },
        "contact": BLA,
    },

    {
        "slug": "reserve-a-company-name",
        "title": "Reserve a company name",
        "category": "business-and-companies",
        "description": "Reserve a name for a new Barbadian company before you incorporate it.",
        "summary": ["Use Form 33 under the Companies Act to reserve a name for a new Barbadian company before you finish incorporation."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the proposed name (plus one or two alternatives in case it is taken)",
                "the type of company (limited, unlimited, society with restricted liability)",
                "your full name, address and contact details",
            ],
        },
        "contact": CAFFAIRS,
        "related": [
            {"slug": "register-a-domestic-company", "title": "Register a domestic company"},
            {"slug": "reserve-a-business-name", "title": "Reserve a business name (sole trader)"},
            {"slug": "name-search-and-reservation", "title": "Request a company name search"},
        ],
    },

    {
        "slug": "name-search-and-reservation",
        "title": "Request a company name search and reservation",
        "category": "business-and-companies",
        "description": "Ask CAIPO to check whether your chosen name is available and reserve it.",
        "summary": ["Use Form 15 to ask CAIPO to search for a proposed name before you reserve it. This applies to companies and societies with restricted liability."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the names you want CAIPO to search (you can list more than one)",
                "the type of entity you plan to register",
                "your contact details",
            ],
        },
        "contact": CAFFAIRS,
    },

    {
        "slug": "reserve-a-business-name",
        "title": "Reserve a business name (sole trader)",
        "category": "business-and-companies",
        "description": "Reserve a trading name for a sole trader.",
        "summary": ["If you are trading as a sole trader, use the Business Name Reservation form to put a hold on a trading name before you register it under the Registration of Business Names Act."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the proposed business name",
                "the nature of the business",
                "your full name, address and National Registration Number",
            ],
        },
        "contact": CAFFAIRS,
    },

    {
        "slug": "nis-pensioner-declaration",
        "title": "Submit a pensioner declaration to stop tax on interest",
        "category": "national-insurance-and-benefits",
        "description": "Pensioners aged 60+ can ask their bank or credit union to stop withholding tax on interest income.",
        "summary": ["Pensioners aged 60 or over who live in Barbados can declare to stop tax being withheld from the interest on their savings."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address and date of birth",
                "your National Registration Number",
                "the name of your bank or credit union and your account number",
                "the year the declaration applies to",
            ],
        },
        "contact": NIS,
    },

    {
        "slug": "nis-self-employed-registration",
        "title": "Register as self-employed with the NIS",
        "category": "national-insurance-and-benefits",
        "description": "Register your self-employment with the National Insurance Office so you can pay contributions.",
        "summary": ["If you are self-employed in Barbados, you are responsible for paying your own NIS contributions. Register with the NIS first."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, date of birth and contact details",
                "your National Registration Number",
                "the nature of your self-employed business",
                "the date you started or plan to start trading",
                "your expected weekly or monthly earnings",
            ],
        },
        "contact": NIS,
        "related": [
            {"slug": "self-employed-contributions-certificate", "title": "Get a Contributions Payment Certificate (self-employed)"},
        ],
    },

    {
        "slug": "digital-media-programme",
        "title": "Apply for the Digital Media Training Programme",
        "category": "youth-and-community",
        "description": "Apply to the Ministry of Youth Digital Media Training Programme.",
        "summary": ["The Digital Media Training Programme trains young Barbadians in content creation, social media, video, photography and digital design. It is run by the Division of Youth Affairs, Prime Minister's Office."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address, sex and age",
                "your phone number, email and date of birth",
                "your National Registration Number",
                "your country of birth and nationality",
                "the area of digital media you want to focus on",
            ],
        },
        "contact": MOY,
    },

    # ================================================================ #
    # FAMILY, BIRTHS AND CERTIFICATES
    # ================================================================ #

    {
        "slug": "register-a-birth",
        "title": "Register a birth",
        "category": "family-and-registration",
        "description": "Register the birth of a child born in Barbados with the Registration Department.",
        "summary": ["Every birth in Barbados must be registered with the Registration Department. Once registered, you can request a copy of the birth certificate."],
        "who_can_apply": {
            "intro": "These people can register a birth:",
            "items": [
                "the mother of the child",
                "the father of the child, if the parents are married",
                "the father of the child, if both parents come in together (for unmarried parents)",
                "another adult occupier of the house where the child was born, if neither parent can",
            ],
        },
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the child's full name and sex",
                "the date and place of birth",
                "the mother's full name, maiden name, occupation, address and date of birth",
                "the father's full name, occupation, address and date of birth (if being recorded)",
                "the date and place of the parents' marriage (if married)",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID for the person registering"},
                {"name": "Notification of Birth from the hospital or midwife"},
                {"name": "Marriage certificate (if married)"},
            ],
        },
        "how_to_apply": {
            "options": [
                {"heading": "In person", "content": ["Take the completed Birth Registration form and supporting documents to the Registration Department at the Supreme Court Complex."]},
            ],
        },
        "contact": REGISTRATION,
    },

    # ================================================================ #
    # IMMIGRATION AND CITIZENSHIP
    # ================================================================ #

    {
        "slug": "apply-for-permanent-residence",
        "title": "Apply for permanent residence",
        "category": "immigration-and-citizenship",
        "description": "Apply to live in Barbados permanently under the Immigration Act, Cap. 190.",
        "summary": ["Form A.1 is for people who want to live in Barbados permanently. The Chief Immigration Officer reviews every application."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and any other names you have used",
                "your date and country of birth, and nationality",
                "your passport number and expiry date",
                "your address in Barbados and overseas",
                "your occupation and your income",
                "details of family members who will live with you",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid passport"},
                {"name": "Four passport-size photographs"},
                {"name": "Police record certificate from every country you have lived in for the last 5 years"},
                {"name": "Medical Form (see 'Complete the Immigration Medical Form')"},
                {"name": "Marriage certificate, if applicable"},
                {"name": "Proof of income or financial support"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "apply-for-immigrant-status",
        "title": "Apply for immigrant status",
        "category": "immigration-and-citizenship",
        "description": "Apply for the right to live and work in Barbados as an immigrant (non-national registration).",
        "summary": ["Form A under the Immigration Act, Cap. 190. The form must be filled in DUPLICATE by typewriter or in legible block letters."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, surname and middle names",
                "your date and country of birth, and your nationality",
                "your passport details",
                "your address in Barbados and overseas",
                "your occupation and your income",
                "details of family members in Barbados",
            ],
        },
        "documents": {
            "intro": "Bring with you (two copies of each):",
            "items": [
                {"name": "Valid passport"},
                {"name": "Four passport-size photographs"},
                {"name": "Police record certificate"},
                {"name": "Medical Form"},
                {"name": "Marriage certificate, if applicable"},
                {"name": "Proof of income or financial support"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "extend-your-stay",
        "title": "Apply to extend your stay in Barbados",
        "category": "immigration-and-citizenship",
        "description": "Apply for an extension of stay before your current permission to be in Barbados runs out.",
        "summary": ["Form B is for people who are already in Barbados and need more time. Apply before your current stay expires."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and passport details",
                "the date you arrived in Barbados",
                "the date your current stay expires",
                "your address in Barbados",
                "the reason you need more time",
                "the new date you want to stay until",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid passport"},
                {"name": "Two passport-size photographs"},
                {"name": "Onward or return ticket, if you have one"},
                {"name": "Letter from your employer, host or school, if relevant"},
                {"name": "Proof of payment of the extension fee"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "reentry-application",
        "title": "Apply for re-entry to Barbados",
        "category": "immigration-and-citizenship",
        "description": "Non-nationals with permanent residence apply for re-entry permission before travelling overseas.",
        "summary": ["If you have permanent residence or immigrant status and you plan to travel, apply for re-entry permission so you can come back without losing your status."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and address",
                "your TRN (Tax Registration Number) or NRN",
                "your passport details",
                "the date you plan to leave Barbados and the date you plan to return",
                "the country or countries you are travelling to",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid passport"},
                {"name": "Permanent residence certificate or immigrant status document"},
                {"name": "Two passport-size photographs"},
                {"name": "Proof of payment of the re-entry fee"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "work-permit",
        "title": "Apply for a work permit",
        "category": "immigration-and-citizenship",
        "description": "Employers apply for permission to hire a non-national. Covers short-term, long-term and extension applications.",
        "summary": [
            "A work permit lets a non-national work for a specific employer in Barbados. The employer applies, not the worker.",
            "There are several related forms: Form C-1 is the worker's Statement of Qualifications, Form C-2 is the employer's job offer and main application, Form C-3 is for short-term work permits or training attachments. The work permit fee for a short-term permit (Form C-3) is $200 BBD.",
        ],
        "before_you_start": {
            "intro": "The employer will need to know:",
            "items": [
                "the worker's full name, address, nationality and passport details",
                "the worker's qualifications and experience",
                "the job title, salary, hours and place of work",
                "the dates the permit should cover",
                "why the role cannot be filled by a Barbadian",
                "the employer's business details and contact",
            ],
        },
        "documents": {
            "intro": "Submit two copies of each:",
            "items": [
                {"name": "Form C-2 (Application for Work Permit / Job Offer)"},
                {"name": "Form C-1 (Worker's Statement of Qualifications)"},
                {"name": "Four photographs of the worker"},
                {"name": "The worker's CV and proof of qualifications"},
                {"name": "Police record certificate for the worker"},
                {"name": "Evidence of advertising the role in Barbados"},
                {"name": "Proof of payment of the work permit fee"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "caricom-skilled-national",
        "title": "Apply for indefinite stay as a CARICOM Skilled National",
        "category": "immigration-and-citizenship",
        "description": "Qualifying CARICOM nationals apply for indefinite stay under the Movement of Skilled Nationals Act.",
        "summary": ["The Caribbean Community (Movement of Skilled Nationals) Act, Cap. 186A lets qualifying CARICOM nationals live and work in Barbados indefinitely."],
        "who_can_apply": {
            "intro": "You can apply if you are a CARICOM national and you have one of:",
            "items": [
                "a university degree",
                "a recognised qualification as a media worker, sportsperson, artist or musician",
                "an approved skilled-trade qualification",
                "an Associate Degree or equivalent",
                "any other category added to the Act",
            ],
        },
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address and contact details",
                "your passport details and nationality",
                "your qualifications and experience",
                "your CARICOM Skills Certificate (if you have one)",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid CARICOM passport"},
                {"name": "CARICOM Skills Certificate"},
                {"name": "Original certificates of your qualifications"},
                {"name": "Police record certificate"},
                {"name": "Two passport-size photographs"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "register-as-citizen-commonwealth",
        "title": "Register as a citizen of Barbados (Commonwealth citizen)",
        "category": "immigration-and-citizenship",
        "description": "Commonwealth citizens apply to be registered as a citizen of Barbados.",
        "summary": ["Commonwealth citizens can apply to be registered as a citizen of Barbados once they meet the residence and good-character requirements. The application must be completed, subscribed and submitted in duplicate."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and address (in block capitals)",
                "your date and place of birth",
                "your current nationality and any other citizenship you hold",
                "every address you have lived at in Barbados, with dates",
                "the names and addresses of two referees",
            ],
        },
        "documents": {
            "intro": "Bring with you (two copies of each):",
            "items": [
                {"name": "Valid passport"},
                {"name": "Birth certificate"},
                {"name": "Marriage certificate, if applicable"},
                {"name": "Police record certificate"},
                {"name": "Two passport-size photographs"},
                {"name": "Proof of residence in Barbados"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "naturalisation",
        "title": "Apply for citizenship by naturalisation",
        "category": "immigration-and-citizenship",
        "description": "Aliens or British Protected Persons apply to become citizens of Barbados by naturalisation.",
        "summary": ["Form N.1 under the Barbados Citizenship Regulations 1967. Use this form if you are not a Commonwealth citizen and you want to become a Barbadian citizen."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address and date of birth",
                "your current nationality and passport details",
                "every address you have lived at for the last 10 years",
                "details of your spouse and children, if any",
                "the names and addresses of two referees who have known you for at least 5 years",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid passport"},
                {"name": "Birth certificate"},
                {"name": "Police record certificate"},
                {"name": "Marriage certificate, if applicable"},
                {"name": "Two passport-size photographs"},
                {"name": "Proof of residence in Barbados"},
                {"name": "Citizenship affidavit (see 'Make a citizenship affidavit')"},
            ],
        },
        "contact": IMMIGRATION,
        "related": [
            {"slug": "citizenship-affidavit", "title": "Make a citizenship affidavit"},
        ],
    },

    {
        "slug": "citizen-by-marriage",
        "title": "Apply for citizenship by marriage to a Barbadian",
        "category": "immigration-and-citizenship",
        "description": "Spouses of Barbadian citizens apply for registration as a citizen.",
        "summary": ["Form R.1 under the Barbados Citizenship Regulations, 1967. It is for people who are married to a Barbadian citizen and want to be registered as a citizen themselves under Sections 3(1), 3(3), 3A(1)(b) or 6 of the Constitution."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, maiden name (if applicable), address and date of birth",
                "your current nationality and passport details",
                "your spouse's full name, date of birth and Barbadian citizenship details",
                "the date and place of your marriage",
                "every address you have lived at since the marriage",
            ],
        },
        "documents": {
            "intro": "Bring with you (two copies of each):",
            "items": [
                {"name": "Valid passport"},
                {"name": "Marriage certificate"},
                {"name": "Your spouse's birth certificate or proof of Barbadian citizenship"},
                {"name": "Your own birth certificate"},
                {"name": "Police record certificate"},
                {"name": "Two passport-size photographs"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "register-child-under-18-as-citizen",
        "title": "Register a child under 18 as a citizen of Barbados",
        "category": "immigration-and-citizenship",
        "description": "Parents or guardians apply to register a child under 18 as a citizen of Barbados.",
        "summary": ["Form R.4 under the Barbados Citizenship Regulations 1967. It is for the registration of a child under 18 as a citizen, where the parent (or other qualifying basis) gives the child a claim to citizenship."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the child's full name, date and place of birth",
                "the parent(s)' full name and Barbadian citizenship details",
                "the basis on which the child can be registered",
                "the child's current nationality and passport, if any",
                "your relationship to the child",
            ],
        },
        "documents": {
            "intro": "Bring with you (two copies of each):",
            "items": [
                {"name": "The child's birth certificate"},
                {"name": "The parent's birth certificate or proof of Barbadian citizenship"},
                {"name": "Marriage certificate of the parents, if applicable"},
                {"name": "Two passport-size photographs of the child"},
                {"name": "The child's current passport, if any"},
                {"name": "Photo ID for the parent or guardian"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "certificate-of-citizenship-by-descent",
        "title": "Get a certificate of citizenship by descent",
        "category": "immigration-and-citizenship",
        "description": "Apply for a certificate confirming Barbadian citizenship by descent under the Constitution.",
        "summary": ["Use this form to apply for a Certificate of Citizenship by Descent under Section 2(2), 5(1) or 5(2) of the Constitution of Barbados. It applies to people born outside Barbados whose parent or grandparent is a Barbadian citizen."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name (in capital letters), maiden name if married",
                "your date and place of birth",
                "your current nationality and passport details",
                "the full name, date of birth and citizenship details of the Barbadian parent or grandparent",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Your birth certificate"},
                {"name": "The Barbadian parent's or grandparent's birth certificate"},
                {"name": "Marriage certificates linking the line of descent"},
                {"name": "Two passport-size photographs"},
                {"name": "Valid passport"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "citizenship-affidavit",
        "title": "Make a citizenship affidavit",
        "category": "immigration-and-citizenship",
        "description": "A sworn affidavit in support of a citizenship application.",
        "summary": ["A citizenship affidavit is a sworn statement, made before a Notary Public or Commissioner for Oaths, that supports your application for citizenship. It usually confirms identity, residence and good character."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and address",
                "the parish in Barbados where you live",
                "the citizenship application you are supporting",
                "the facts you are swearing to (identity, residence, character)",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID"},
                {"name": "Proof of residence in Barbados"},
                {"name": "The completed citizenship application this affidavit supports"},
            ],
        },
        "contact": IMMIGRATION,
        "related": [
            {"slug": "naturalisation", "title": "Apply for citizenship by naturalisation"},
            {"slug": "register-as-citizen-commonwealth", "title": "Register as a citizen of Barbados (Commonwealth citizen)"},
        ],
    },

    {
        "slug": "renounce-citizenship",
        "title": "Renounce Barbadian citizenship",
        "category": "immigration-and-citizenship",
        "description": "Declare you are giving up Barbadian citizenship.",
        "summary": ["Use this form to declare you are renouncing Barbadian citizenship under Section 7 of the Constitution. It is for Barbadians who are also – or are about to become – a citizen of another country and who choose to give up their Barbadian citizenship."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address and date of birth",
                "your Barbadian citizenship details",
                "the other country where you hold or are taking up citizenship",
                "your reason for renouncing",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Barbadian passport"},
                {"name": "Proof of citizenship in the other country (or evidence that you are about to acquire it)"},
                {"name": "Photo ID"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "non-immigrant-student-eligibility",
        "title": "Get a certificate of eligibility for non-immigrant student status",
        "category": "immigration-and-citizenship",
        "description": "Educational institutions issue this so a student can apply for a student visa or status.",
        "summary": ["Form H.1 under the Immigration Act, Cap. 190 is issued by an approved educational institution. It confirms that the student has been accepted and can be used to apply for a non-immigrant student status."],
        "before_you_start": {
            "intro": "The institution will need:",
            "items": [
                "the student's full name, nationality and passport details",
                "the course of study, start date and expected end date",
                "the institution's name, address and approval reference",
                "the financial arrangements supporting the student",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Acceptance letter from the institution"},
                {"name": "Proof of the student's passport"},
                {"name": "Proof of financial support"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "non-immigrant-student-certificate",
        "title": "Apply for a non-immigrant student certificate",
        "category": "immigration-and-citizenship",
        "description": "Students complete this form after starting their studies in Barbados.",
        "summary": ["Form H.2 under the Immigration Act, Cap. 190 is completed by the student after they have started their studies. It is part of the regular reporting required for non-immigrant student status."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and passport details",
                "your nationality and date of birth",
                "the name and address of your institution",
                "your course of study and current year",
                "your address in Barbados",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid passport"},
                {"name": "Letter from your institution confirming current enrolment"},
                {"name": "Two passport-size photographs"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "non-immigrant-student-notice-and-report",
        "title": "Submit a notice and report on a non-immigrant student",
        "category": "immigration-and-citizenship",
        "description": "Institutions notify Immigration when a non-immigrant student's status changes.",
        "summary": ["Form H.3 is used by educational institutions to notify the Department of Immigration about changes affecting a non-immigrant student – for example, leaving the course, changing course, or transferring institution."],
        "before_you_start": {
            "intro": "The institution will need:",
            "items": [
                "the student's full name and passport details",
                "the change being reported (left course, transfer, completed, etc.)",
                "the date the change took effect",
                "any new institution or course information",
                "the reporting officer's name and contact",
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "student-transfer",
        "title": "Apply for a student transfer",
        "category": "immigration-and-citizenship",
        "description": "Non-immigrant students apply to transfer to a different institution.",
        "summary": ["Form H.4 under the Immigration Act, Cap. 190 is for non-immigrant students who want to change institutions during their studies."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name and passport details",
                "your current institution and the date you started there",
                "the new institution you want to transfer to",
                "the date you want the transfer to take effect",
                "the reason for the transfer",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Valid passport"},
                {"name": "Acceptance letter from the new institution"},
                {"name": "Letter from the current institution confirming release"},
                {"name": "Two passport-size photographs"},
            ],
        },
        "contact": IMMIGRATION,
    },

    {
        "slug": "immigration-medical-form",
        "title": "Complete the Immigration medical form",
        "category": "immigration-and-citizenship",
        "description": "A medical form is required for several Immigration applications, including permanent residence and immigrant status.",
        "summary": ["The Department of Immigration Medical Form is completed by an approved doctor. It is required as part of several Immigration applications, including permanent residence and immigrant status."],
        "before_you_start": {
            "intro": "Before you see your doctor, fill in:",
            "items": [
                "your full name, address and date of birth",
                "your passport details",
                "any allergies, long-term conditions or medications",
            ],
        },
        "documents": {
            "intro": "Bring to your medical appointment:",
            "items": [
                {"name": "The Medical Form"},
                {"name": "Photo ID"},
                {"name": "A passport-size photograph (the form has a place to attach one)"},
                {"name": "Any recent test results, if you have them"},
            ],
        },
        "contact": IMMIGRATION,
    },

    # ================================================================ #
    # HOUSING AND LAND
    # ================================================================ #

    {
        "slug": "purchase-land-or-property-nhc",
        "title": "Apply to buy land or property from the National Housing Corporation",
        "category": "housing-and-land",
        "description": "Apply to buy a house, plot or property from the National Housing Corporation.",
        "summary": ["The National Housing Corporation sells land and properties to Barbadians who meet its criteria. Use this form to apply."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, address, date of birth and marital status",
                "your National Registration Number",
                "your phone number and email",
                "your household income and any spouse's income",
                "the property or area you are interested in",
                "details of any existing property you own",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID"},
                {"name": "Recent payslips or income tax assessment"},
                {"name": "Proof of any deposit you have saved"},
                {"name": "Marriage certificate, if applicable"},
            ],
        },
        "contact": NHC,
    },

    {
        "slug": "nhc-rental-application",
        "title": "Apply for National Housing Corporation rental housing",
        "category": "housing-and-land",
        "description": "Apply to rent a home from the National Housing Corporation.",
        "summary": ["Use this form to apply to rent a home owned by the National Housing Corporation. The NHC keeps a waiting list and offers homes as they become available."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "your full name, current address and date of birth",
                "your National Registration Number",
                "your household income",
                "the people who will live with you, with their names and ages",
                "the type of home you need (size, location, accessibility)",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID for every adult in the household"},
                {"name": "Recent payslips or proof of income"},
                {"name": "Birth certificates for any children"},
                {"name": "Marriage certificate, if applicable"},
            ],
        },
        "contact": NHC,
    },

    {
        "slug": "use-state-land",
        "title": "Apply to use State Land",
        "category": "housing-and-land",
        "description": "Apply to the Ministry of Housing for permission to use a parcel of State Land.",
        "summary": ["The Ministry of Housing, Lands and Maintenance is responsible for State Land in Barbados. Use this form if you want to apply for permission to use a parcel of State Land – for example, for a community project, a garden, or another non-residential use."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the applicant's full name and contact details",
                "the location and approximate size of the land",
                "what you want to use the land for",
                "the period you want to use it for",
                "the name of any organisation behind the application",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID"},
                {"name": "Sketch or plan of the land"},
                {"name": "A short proposal of the planned use"},
            ],
        },
        "contact": MIN_HOUSING,
    },

    {
        "slug": "tenantry-freehold-purchase-notice",
        "title": "Give notice of intention to buy your tenantry freehold",
        "category": "housing-and-land",
        "description": "Under the Tenantries Freehold Purchase Act, Cap. 239B, give your landlord notice that you intend to buy the freehold of your lot.",
        "summary": ["The Tenantries Freehold Purchase Act, Cap. 239B gives tenants of registered tenantries a right to purchase the freehold of the lot they live on. Form I is the formal notice you give to your landlord that you intend to buy the freehold."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the name of the person who owns the tenantry (your landlord)",
                "the name of the tenantry the lot is in",
                "the parish the tenantry is in",
                "your full name and address",
                "the date you are giving notice",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID"},
                {"name": "Proof of your tenancy"},
                {"name": "Any survey or sketch of the lot"},
            ],
        },
        "contact": MIN_HOUSING,
    },

    # ================================================================ #
    # SENIOR CARE
    # ================================================================ #

    {
        "slug": "home-care-programme",
        "title": "Apply for the Home Care Programme",
        "category": "senior-care",
        "description": "Apply for in-home care for an older person through the National Assistance Board.",
        "summary": ["The National Assistance Board Home Care Programme provides in-home support for older Barbadians who need help with daily living. Services include personal care, light housekeeping, meal preparation and companionship."],
        "who_can_apply": {
            "intro": "You can apply on behalf of:",
            "items": [
                "yourself, if you are an older person living in Barbados",
                "a relative or close friend who needs care",
                "an older person under the care of your organisation",
            ],
        },
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the senior's full name, address and date of birth",
                "the senior's National Registration Number",
                "the type of care needed",
                "the senior's medical history and current medications",
                "the senior's family or emergency contacts",
                "any other care services already in place",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID for the senior"},
                {"name": "Recent medical report from the senior's doctor"},
                {"name": "Photo ID for the applicant"},
                {"name": "Proof of relationship, if you are applying on someone's behalf"},
            ],
        },
        "contact": NAB,
    },

    {
        "slug": "community-elder-care-programme",
        "title": "Apply for the Community Elder Care Companion Programme",
        "category": "senior-care",
        "description": "Apply for a community elder care companion through the National Assistance Board.",
        "summary": ["The Community Elder Care Companion Programme matches older Barbadians with a trained companion who provides regular visits, social interaction and light practical help. It is run by the National Assistance Board."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the senior's full name, address and date of birth",
                "the senior's National Registration Number",
                "the senior's interests, daily routine and any mobility needs",
                "the family or emergency contact",
                "any existing care arrangements",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID for the senior"},
                {"name": "Photo ID for the applicant"},
                {"name": "Recent medical report"},
                {"name": "Proof of relationship, if you are applying on someone's behalf"},
            ],
        },
        "contact": NAB,
    },

    {
        "slug": "seniors-recreational-activities",
        "title": "Register for the Seniors' Recreational Activities Programme",
        "category": "senior-care",
        "description": "Register an older person for community-based recreational and social activities.",
        "summary": ["The Seniors' Recreational Activities Programme offers community-based activities for older Barbadians – exercise, social events, day trips, learning sessions and crafts. It is run by the National Assistance Board."],
        "before_you_start": {
            "intro": "You will need to know:",
            "items": [
                "the senior's full name, address and date of birth",
                "the senior's National Registration Number",
                "the activities the senior is interested in",
                "any mobility, dietary or medical needs",
                "the family or emergency contact",
            ],
        },
        "documents": {
            "intro": "Bring with you:",
            "items": [
                {"name": "Photo ID for the senior"},
                {"name": "Recent medical clearance, if doing physical activities"},
            ],
        },
        "contact": NAB,
    },
]
