"""
Long-form overviews and assumptions for the new services added in
catalogue_new.py.

Pattern matches extensions.py / extensions_2.py: each entry overrides the
'summary' from the base service and adds an 'assumptions' list.
"""

EXTENSIONS_3 = {

    # Additions to existing categories ---------------------------------- #
    "permit-to-remove-building-house-boat": {
        "summary": [
            "If you want to move a building, a house or a boat across public roads in Barbados, you must get a permit from the Barbados Licensing Authority first.",
            "The permit lets the Licensing Authority and the police plan for the move – road closures, traffic management, escort vehicles, low-hanging wires – before it happens. Moving any of these without a permit is a serious offence.",
            "The form is the Application to Remove a Building, House or Boat. You give details about the load, the route, the contractor and the date of the move. The Licensing Authority will look at the route and tell you what conditions apply.",
            "Apply well in advance. Some moves need utility companies to lift wires temporarily, which has its own lead time.",
        ],
        "assumptions": [
            "'Apply well in advance' is general practice. The form does not state a specific lead time.",
            "Document list (route plan, contractor insurance, fee receipt) is inferred from common practice, not stated on the form.",
            "‘Some moves need utility companies to lift wires temporarily’ is a known operational reality but not stated on the form.",
        ],
    },

    "reserve-a-company-name": {
        "summary": [
            "Before you can register a company in Barbados, you need to make sure the name you want is not already taken. Reserving the name puts a hold on it while you prepare the rest of the incorporation paperwork.",
            "The form is Form 33 under the Companies Act. List your preferred name and one or two alternatives in case it is already in use.",
            "Most people work with an attorney-at-law or a corporate services provider to reserve and incorporate at the same time. You can also reserve a name yourself by filing the form directly with CAIPO.",
            "Once reserved, the name is held for a limited period. If you do not complete incorporation in that window, you will have to reserve it again.",
        ],
        "assumptions": [
            "'The name is held for a limited period' – the exact length (often 90 days in similar jurisdictions) should be confirmed with CAIPO.",
            "‘Form 33 under the Companies Act’ – we have inferred the section reference from the form header.",
            "Fees not stated – the form does not include a fee, so we have left it out.",
        ],
    },

    "name-search-and-reservation": {
        "summary": [
            "If you are not sure whether a name is already in use, you can ask CAIPO to do a name search before reserving it.",
            "The form is Form 15. It covers names for companies and societies with restricted liability.",
            "List every name you want CAIPO to check. The results tell you which are clear and which are already taken. You can then reserve a clear name straight away.",
            "Most people do a name search and a reservation together. If you are confident your preferred name is available, you can skip the search and reserve it directly.",
        ],
        "assumptions": [
            "‘Form 15’ is inferred from the form header.",
            "‘Skip the search and reserve directly’ is general practice, not stated on the form.",
            "Fees not stated.",
        ],
    },

    "reserve-a-business-name": {
        "summary": [
            "If you are trading as a sole trader – not as a company – you register your trading name under the Registration of Business Names Act. Before you register, you reserve the name.",
            "The Business Name Reservation form is a single-page form completed by the individual who will trade under the name. You list the proposed name and the nature of the business.",
            "Reserving a business name is different from reserving a company name. A business name is held by an individual person; a company name belongs to a separate legal entity.",
            "Once your name is reserved, file the business name registration to formally register the name and start trading.",
        ],
        "assumptions": [
            "'Sole trader' is the most common use of this form, but partnerships of two or more individuals can also reserve a business name.",
            "‘Different from reserving a company name’ is a real distinction in Barbadian law but not explicit on the form.",
            "Fees and processing times not stated.",
        ],
    },

    "nis-pensioner-declaration": {
        "summary": [
            "If you are 60 or over, live in Barbados and receive interest on savings, your bank or credit union normally withholds a portion of that interest as tax before paying you. Pensioners can make a declaration to stop the withholding for the year ahead.",
            "The form is the Declaration by Pensioners 60 Years and Over Residing in Barbados. You complete it once a year (or whenever your circumstances change) and give it to your bank or credit union.",
            "The declaration does not remove your obligation to declare interest income on your tax return. It just stops the bank from taking tax out at source.",
            "Bring it back to the bank or credit union in person so they can update their records. They keep a copy on file.",
        ],
        "assumptions": [
            "The 60-and-over age threshold is on the form itself.",
            "'Once a year, or whenever your circumstances change' is general practice, not stated on the form.",
            "'You still have to declare interest income on your tax return' is general tax practice in Barbados.",
        ],
    },

    "nis-self-employed-registration": {
        "summary": [
            "If you are self-employed in Barbados, you are responsible for paying your own National Insurance contributions. Register first so the NIS knows you are trading and can give you an NIS number for your contributions.",
            "Once you are registered, you pay contributions on a regular schedule. The amount depends on your declared earnings.",
            "The form is the digital Self-Employment Registration Form from the NIS Online Social Security Service. You can also use the same form to update your details if your business changes.",
            "Keep your receipts. You can later request a Contributions Payment Certificate – useful for loans, visas and tax returns.",
        ],
        "assumptions": [
            "'Pay contributions on a regular schedule' – frequency (monthly, quarterly) and rates should be confirmed with the NIS.",
            "‘You can also update your details on the same form’ is general practice for online registrations.",
            "Processing times not stated.",
        ],
    },

    "digital-media-programme": {
        "summary": [
            "The Digital Media Training Programme is a Ministry of Youth, Sports and Community Empowerment programme run by the Division of Youth Affairs. It trains young Barbadians in content creation, social media, video, photography and digital design.",
            "Participants get classroom training, hands-on practice with kit, and a chance to work on real projects. Many graduates go on to freelance work, jobs in marketing, or starting their own creative businesses.",
            "Applications happen at set times each year. The application form asks for the usual details – name, address, contact, NRN, plus your area of interest and your country of birth and nationality.",
            "The Division of Youth Affairs will keep your details after the programme so they can contact you to ask how you are getting on – with your consent. You can withdraw consent at any time.",
        ],
        "assumptions": [
            "'Run by the Division of Youth Affairs, Prime Minister's Office' is from the form. Other ministry details are inferred.",
            "Eligibility – the form does not state a specific age range. Most Ministry of Youth programmes target 14-30.",
            "Processing times not stated.",
        ],
    },

    # Family, births and certificates ----------------------------------- #
    "register-a-birth": {
        "summary": [
            "Every birth that happens in Barbados must be registered with the Registration Department. Without registration, the child cannot get a birth certificate – and a birth certificate is needed for almost every later interaction with the state, from getting a passport to enrolling in school.",
            "Most births are registered within a few weeks. The hospital or midwife gives you a Notification of Birth, which is what the Registration Department uses to start the process.",
            "If the parents are married, either parent can register. If they are not married, the mother registers on her own; the father can be named only if he comes in with the mother and both sign.",
            "When you register a birth, you can also request a copy of the birth certificate at the same time. Many families do this so they have a copy ready when they need it.",
        ],
        "assumptions": [
            "'Registered within a few weeks' is general practice – the legal deadline in Barbados is longer (often within 1 year for late registration).",
            "‘Mother registers on her own if not married’ is general Barbadian practice. Confirm the current rule with the Registration Department.",
            "Document list (Notification of Birth, marriage certificate, photo ID) is based on common practice. Birth registration forms in Barbados often capture all the data on the front and back of one form – the entry page assumes this.",
            "No fee – inferred. Some registrations do attract a small fee, especially for late registration.",
        ],
    },

    # Immigration and citizenship --------------------------------------- #
    "apply-for-permanent-residence": {
        "summary": [
            "Permanent residence lets a non-national live in Barbados without time limits. You can work, own property and access most services on similar terms to a citizen, but you do not have a Barbadian passport.",
            "The form is Form A.1 under the Immigration Act, Cap. 190. The Chief Immigration Officer reviews every application. Permanent residence is granted at their discretion, and a decision can take several months.",
            "You will need a police record certificate from every country you have lived in for the last five years, a completed Immigration Medical Form, and proof of income or financial support. The bar is high.",
            "If you have lived in Barbados continuously for several years on immigrant status, you may have a stronger case. If you have not, talk to an attorney-at-law before you apply – they can help you put the strongest application together.",
        ],
        "assumptions": [
            "‘Several months’ for a decision is an estimate. The form does not state a processing time.",
            "‘Police record from every country you have lived in for the last five years’ is general Immigration practice; the form may use different wording.",
            "Fees are not named – the current schedule should be confirmed with the Department of Immigration.",
            "Contact details (Careenage House address, phone, email) are working details that should be confirmed.",
        ],
    },

    "apply-for-immigrant-status": {
        "summary": [
            "Immigrant status is the long-term right to live in Barbados. It is different from permanent residence – immigrant status often comes first, and people apply for permanent residence after living here for some years on immigrant status.",
            "The application is Form A under the Immigration Act, Cap. 190. The form must be completed in DUPLICATE – two copies – either by typewriter or in legible block letters. Every question must be answered. Use a separate sheet if there is not enough room.",
            "You need a valid passport, four passport-size photographs, a police record certificate, a completed Medical Form, and proof of income or financial support. If you are married, bring the marriage certificate.",
            "The Chief Immigration Officer reviews every application. Decisions can take several months. If your application is approved, you will be issued with an immigrant status card or letter.",
        ],
        "assumptions": [
            "‘Several months’ for a decision is an estimate.",
            "‘Immigrant status often comes before permanent residence’ is the typical pathway in Barbados but the legal framing should be confirmed.",
            "Document list is from the form's instructions plus general practice (police record).",
        ],
    },

    "extend-your-stay": {
        "summary": [
            "When you arrive in Barbados as a visitor, you are normally given a stamp for a specific period – often 28 or 90 days. If you need to stay longer, you must apply to the Department of Immigration before your current stay expires.",
            "Form B is the application. The Department asks for your name, passport details, arrival date, current expiry date, your address in Barbados, the reason for the extension and the new date you want to stay until.",
            "Apply at least a week before your current stay expires. If you let your stay run out, you can be fined and may have problems on future trips.",
            "Common reasons for extension include medical treatment, a longer holiday, or staying with family. The Department of Immigration looks at every application on its merits.",
        ],
        "assumptions": [
            "'Often 28 or 90 days' is the typical visitor permission – exact length depends on nationality.",
            "‘At least a week before your stay expires’ is general advice, not stated on the form.",
            "Fee structure is not named – confirm with the Department of Immigration.",
            "Document list (return ticket, employer letter, fee receipt) is based on common practice.",
        ],
    },

    "reentry-application": {
        "summary": [
            "If you have permanent residence or immigrant status and you plan to leave Barbados for a while, you can apply for re-entry permission. This guarantees you can come back without losing your status.",
            "Apply before you travel. The form asks for your travel dates, the country or countries you are going to, and details of your status in Barbados.",
            "Once granted, the re-entry permission is normally valid for a set period. If you take longer than the permitted absence, you may lose your status and have to apply again.",
            "Bring your status document (the permanent residence certificate or the immigrant status letter) with you when you apply. The Department of Immigration will check it against their records.",
        ],
        "assumptions": [
            "‘Normally valid for a set period’ – exact lengths should be confirmed with Immigration.",
            "‘May lose your status if absence is too long’ is general Immigration practice.",
            "Fee structure is not named.",
        ],
    },

    "work-permit": {
        "summary": [
            "A Barbadian work permit gives a non-national the right to work for a specific employer in a specific role. It is the employer that applies, not the worker – the form is treated as the employer's job offer plus the worker's qualifications.",
            "There are three related forms. Form C-1 is the worker's Statement of Qualifications. Form C-2 is the employer's Application for Work Permit, including the job offer. Form C-3 is for short-term work permits or training attachments – the form mentions a $200 BBD fee for this category.",
            "Submit two copies of every form and every supporting document. You will need photographs of the worker, a CV with proof of qualifications, a police record certificate, evidence the role was advertised locally, and proof of fee payment.",
            "Decisions can take several months. Plan accordingly – do not arrange for the worker to start until the permit has been issued, and do not employ them without it.",
        ],
        "assumptions": [
            "$200 BBD fee for Form C-3 is from the form. Other work-permit fees are not named.",
            "‘Several months’ for a decision is an estimate.",
            "‘Evidence the role was advertised locally’ is general Immigration practice for showing the job could not be filled by a Barbadian.",
            "We have bundled Forms C-1, C-2 and C-3 on one entry page rather than treating each as its own service. Immigration may want them separated.",
        ],
    },

    "caricom-skilled-national": {
        "summary": [
            "The Caribbean Community (Movement of Skilled Nationals) Act, Cap. 186A is part of how CARICOM gives qualifying nationals the right to live and work across member states. If you are a CARICOM citizen and you have one of the recognised qualifications, you can apply for indefinite stay in Barbados.",
            "Qualifying categories include university degree holders, media workers, artists, musicians, sportspeople, approved skilled-trade qualifications and Associate Degree holders. Other categories have been added over time, so check the latest list before you apply.",
            "You will need a CARICOM Skills Certificate – this is issued by the country where you got your qualification. Bring it with you, plus the original certificates, a police record certificate and two photographs.",
            "Indefinite stay is exactly what it says – there is no expiry. You can work for any employer, change jobs and apply for permanent residence later if you want to.",
        ],
        "assumptions": [
            "Categories of qualifying CARICOM skilled national are based on the long-standing list. New categories may have been added.",
            "‘Indefinite stay is exactly what it says’ – the legal status varies in detail across CARICOM countries.",
            "‘CARICOM Skills Certificate is issued by the country where you got your qualification’ is general practice.",
            "Fees and processing times not named.",
        ],
    },

    "register-as-citizen-commonwealth": {
        "summary": [
            "Citizens of Commonwealth countries can apply to be registered as a citizen of Barbados once they meet the residence and good-character requirements. ‘Registration’ here is the legal route under the Constitution that applies specifically to Commonwealth citizens – it is different from naturalisation.",
            "The application must be completed, subscribed (signed under oath) and submitted in duplicate. Names and addresses must be in block capitals.",
            "Two referees are needed. They must have known you for a substantial period and be willing to confirm your good character. The Department of Immigration may contact them.",
            "Bring your valid passport, your birth certificate, marriage certificate (if applicable), a police record certificate, two passport-size photographs and proof of residence in Barbados.",
        ],
        "assumptions": [
            "‘Substantial period’ for referees – the form may state a specific minimum (commonly 5 years).",
            "‘Submitted in duplicate’ comes from the form. Other instructions are inferred.",
            "Fees and processing times not named.",
        ],
    },

    "naturalisation": {
        "summary": [
            "If you are not a Commonwealth citizen, the way to become a citizen of Barbados is naturalisation. The form is Form N.1 under the Barbados Citizenship Regulations, 1967.",
            "You must have lived in Barbados for a qualifying period and shown good character throughout. The form asks for every address you have lived at for the last 10 years, plus details of your spouse and children.",
            "Two referees are needed. They must have known you for at least 5 years and be of good standing themselves – usually a Justice of the Peace, an attorney-at-law, a Permanent Secretary or a Minister of Religion.",
            "You will also need to make a citizenship affidavit. See the related service for how to do that.",
        ],
        "assumptions": [
            "'Qualifying residence period' – the exact length should be confirmed with the Department of Immigration.",
            "‘Known you for at least 5 years’ is the typical referee requirement.",
            "‘Justice of the Peace, attorney-at-law, Permanent Secretary, Minister of Religion’ are the typical approved referee categories.",
            "Fees and processing times not named.",
        ],
    },

    "citizen-by-marriage": {
        "summary": [
            "Spouses of Barbadian citizens can apply to be registered as a citizen themselves under Sections 3(1), 3(3), 3A(1)(b) or 6 of the Constitution. The form is Form R.1.",
            "You must have been married to your Barbadian spouse for a qualifying period before you can apply. The form asks for the date and place of the marriage, plus every address you have lived at since the wedding.",
            "Caution – Section 15(1) of the Barbados Citizenship Act says it is an offence to make a false statement on the form, or to omit a material fact. The application should be filled in carefully and honestly.",
            "Bring your marriage certificate, your spouse's birth certificate or other proof of Barbadian citizenship, your own birth certificate, a police record certificate and two passport-size photographs.",
        ],
        "assumptions": [
            "'Qualifying period of marriage' – the exact period should be confirmed with the Department of Immigration.",
            "The Section 15(1) caution is from the form.",
            "Fees and processing times not named.",
        ],
    },

    "register-child-under-18-as-citizen": {
        "summary": [
            "A child under 18 who has a claim to Barbadian citizenship (usually through a Barbadian parent) can be registered as a citizen. The form is Form R.4 under the Barbados Citizenship Regulations 1967.",
            "A parent, guardian, or other person with parental responsibility makes the application. The child's birth certificate, the parent's birth certificate or proof of Barbadian citizenship, and the marriage certificate of the parents (if applicable) are all needed.",
            "The application must be completed, subscribed and submitted in duplicate. Bring two passport-size photographs of the child.",
            "Once approved, the child is a citizen of Barbados and is eligible for a Barbadian passport.",
        ],
        "assumptions": [
            "‘Submitted in duplicate’ is on the form. Other instructions inferred.",
            "Fees and processing times not named.",
            "‘Eligible for a Barbadian passport’ is the natural next step but is not part of this form.",
        ],
    },

    "certificate-of-citizenship-by-descent": {
        "summary": [
            "If you were born outside Barbados and a parent or grandparent is a Barbadian citizen, you may have a claim to Barbadian citizenship by descent under the Constitution. A Certificate of Citizenship by Descent is the formal proof.",
            "The relevant sections of the Constitution are 2(2), 5(1) and 5(2). The form lets you apply under any of them. The Department of Immigration will check which applies to you.",
            "Bring your birth certificate, plus the birth certificate of the Barbadian parent or grandparent. Marriage certificates that link the line of descent are also needed.",
            "Once issued, the certificate is your proof of Barbadian citizenship. You can use it to apply for a Barbadian passport.",
        ],
        "assumptions": [
            "Document list (birth certificates plus marriage certificates linking the line of descent) is general practice for citizenship-by-descent claims.",
            "Fees and processing times not named.",
        ],
    },

    "citizenship-affidavit": {
        "summary": [
            "A citizenship affidavit is a sworn statement that supports a citizenship application. You make the affidavit before a Notary Public, an attorney-at-law or a Commissioner for Oaths.",
            "The affidavit usually confirms three things: who you are, where you have lived, and that you are of good character. The exact wording depends on the application you are supporting.",
            "Bring your photo ID, proof of your residence in Barbados, and the citizenship application that this affidavit supports. The attorney or notary will help you draft the wording if you do not have a template.",
            "There is no government fee for the affidavit itself, but the attorney or notary will normally charge their professional fee.",
        ],
        "assumptions": [
            "‘Made before a Notary Public, attorney-at-law or Commissioner for Oaths’ is general practice for affidavits in Barbados.",
            "‘No government fee’ is inferred.",
            "‘Confirms identity, residence and good character’ is the typical content – actual content depends on the application.",
        ],
    },

    "renounce-citizenship": {
        "summary": [
            "Some countries do not allow dual citizenship. If you are a Barbadian citizen who is also – or is about to become – a citizen of one of those countries, you may have to renounce Barbadian citizenship.",
            "The form is the Declaration of Renunciation of Citizenship under Section 7 of the Constitution. The Barbados Citizenship Regulations, 1967 (Regulation 9) set out the process.",
            "Bring your Barbadian passport, proof of your other citizenship (or that you are about to acquire it), and photo ID. The declaration is signed under oath before an approved officer.",
            "Renunciation is a serious step. If you change your mind later, you would have to apply to be registered or naturalised again, with no guarantee of success. Talk to an attorney-at-law before you proceed.",
        ],
        "assumptions": [
            "'Some countries do not allow dual citizenship' is a known reality but the specific countries vary over time.",
            "'Talk to an attorney-at-law before you proceed' is general advice, not on the form.",
            "Fees and processing times not named.",
        ],
    },

    "non-immigrant-student-eligibility": {
        "summary": [
            "Educational institutions in Barbados issue Form H.1 to a student who has been accepted onto a course. The form confirms eligibility so the student can apply for a non-immigrant student status with the Department of Immigration.",
            "Most students will not see this form themselves – the institution completes it on their behalf and sends it to Immigration. The student then receives confirmation of their non-immigrant student status.",
            "The institution needs to be approved by the Department of Immigration before it can issue Form H.1. Most established schools, colleges and universities in Barbados are already approved.",
            "Once the student has their status, they should also complete Form H.2 (the student certificate) at the start of the course.",
        ],
        "assumptions": [
            "‘Most students will not see this form themselves’ is general practice – the institution drives it.",
            "‘Approved institutions’ – the actual approval process is not documented on the form.",
            "Processing times not named.",
        ],
    },

    "non-immigrant-student-certificate": {
        "summary": [
            "Once a non-immigrant student has started their course, they complete Form H.2 – the Certificate by Non-Immigrant Student. It is part of the regular reporting required for non-immigrant student status.",
            "The form asks for your passport details, the name and address of the institution, your course and your address in Barbados.",
            "You will normally complete a new form for each academic year, and again if any of the key details (course, institution, address) change.",
            "Keep a copy. You may be asked for it at re-entry or when you renew your non-immigrant status.",
        ],
        "assumptions": [
            "‘Complete a new form for each academic year’ is general practice for student certificates.",
            "‘Keep a copy’ is general advice.",
            "Fees not named.",
        ],
    },

    "non-immigrant-student-notice-and-report": {
        "summary": [
            "Form H.3 is for institutions, not students. If a non-immigrant student leaves the course, transfers, completes early, or has any other change in status, the institution must notify the Department of Immigration.",
            "The notice protects the student – the Department needs to know whether the student is still entitled to the non-immigrant status they were granted.",
            "Most institutions have a designated reporting officer (often the registrar or international student officer) who handles all H.3 filings.",
            "The form should be sent in promptly. Late or missing reports can lead to enforcement action against the institution.",
        ],
        "assumptions": [
            "‘Late or missing reports can lead to enforcement action’ is general Immigration practice.",
            "‘Designated reporting officer’ is common practice in institutions.",
            "Fees and processing times not stated.",
        ],
    },

    "student-transfer": {
        "summary": [
            "If a non-immigrant student wants to change institutions during their studies, they apply for a Student Transfer using Form H.4 under the Immigration Act, Cap. 190.",
            "The Department of Immigration needs to be satisfied that the new institution is approved, that the student has been accepted, and that the original institution has released them.",
            "Bring the acceptance letter from the new institution and a letter from the current institution confirming the release. Two passport-size photographs and your valid passport are also needed.",
            "Plan the timing carefully. The new course should not start before the transfer is approved.",
        ],
        "assumptions": [
            "'New course should not start before the transfer is approved' is general advice.",
            "Fees and processing times not named.",
        ],
    },

    "immigration-medical-form": {
        "summary": [
            "Several Immigration applications – permanent residence, immigrant status and some others – require a completed Medical Form from an approved doctor.",
            "Before your appointment, fill in the top of the form with your name, address, passport details and any allergies, conditions or medications.",
            "Your doctor completes the rest, including a physical exam and any required tests. They sign and stamp the form when they are happy you meet the medical requirements.",
            "Bring a passport-size photograph – there is a place to attach it on the form. The Department of Immigration will not accept the form without the photo.",
        ],
        "assumptions": [
            "‘Approved doctor’ – the form may include a list of approved doctors; the entry page assumes any registered doctor will do.",
            "‘Required tests’ – the exact tests are not always on the form and may vary by application type.",
            "Fees (the doctor may charge) are not named.",
        ],
    },

    # Housing and land -------------------------------------------------- #
    "purchase-land-or-property-nhc": {
        "summary": [
            "The National Housing Corporation sells land and properties to Barbadians who meet its eligibility criteria. Most of the properties sold are starter homes for first-time buyers or affordable housing units.",
            "Use the Application Form for the Purchase of Land or Property. The NHC asks for your personal details, your household income, your savings towards a deposit, and the type of property you want.",
            "Once your application is in, the NHC will assess your eligibility and add you to the relevant list. As suitable properties become available, the NHC matches them to applicants.",
            "Bring your photo ID, recent payslips or income tax assessment, proof of any deposit you have saved, and your marriage certificate if applicable.",
        ],
        "assumptions": [
            "'Most of the properties sold are starter homes for first-time buyers or affordable housing units' is general NHC practice.",
            "‘NHC will assess your eligibility and add you to a list’ is the typical process.",
            "Fees and processing times not stated on the form.",
            "Contact details (Country Road address, phone, email) are working details that should be confirmed.",
        ],
    },

    "nhc-rental-application": {
        "summary": [
            "The National Housing Corporation owns and manages rental homes across Barbados. Use this form to apply to rent one.",
            "The NHC keeps a waiting list. As homes become available, the NHC matches them to applicants based on family size, income and how long you have been waiting.",
            "You will need to give details of every person who will live with you – their names, ages and relationship to you. You also need to give your household income so the NHC can work out which rents you can afford.",
            "Bring photo ID for every adult in the household, recent payslips or proof of income, birth certificates for any children, and your marriage certificate if applicable.",
        ],
        "assumptions": [
            "‘NHC matches applicants based on family size, income and how long you have been waiting’ is general practice.",
            "Fees and waiting-list lengths not stated.",
        ],
    },

    "use-state-land": {
        "summary": [
            "State Land is land owned by the Government of Barbados. The Ministry of Housing, Lands and Maintenance is responsible for it.",
            "If you want to use a parcel of State Land – for example, for a community garden, a youth project, a sports field or some other non-residential purpose – you apply to the Ministry. Residential use of State Land follows a different process.",
            "The form asks for the location and size of the land, what you want to use it for, how long you want to use it for, and any organisation behind the application.",
            "Bring photo ID, a sketch or plan of the land you are interested in, and a short written proposal of the planned use. The Ministry will assess your application and either approve it, ask for more information, or decline.",
        ],
        "assumptions": [
            "'Residential use of State Land follows a different process' – the form is general and the residential pathway is not on this form.",
            "Fees, processing times and conditions for approval are not stated on the form.",
            "Contact details (Garrison address, phone, email) are working details that should be confirmed.",
        ],
    },

    "tenantry-freehold-purchase-notice": {
        "summary": [
            "Barbados has a long history of tenantries – settlements where individual families rented small lots from a single landowner. The Tenantries Freehold Purchase Act, Cap. 239B gives qualifying tenants a right to purchase the freehold of the lot they live on.",
            "Form I is the formal notice you give to your landlord that you intend to exercise that right. Section 12(1) of the Act sets out the requirements.",
            "Bring your photo ID, proof of your tenancy and any survey or sketch of the lot. The form does not need a lawyer, but most people work with one because the purchase that follows is a significant transaction.",
            "After you give notice, the Act sets out a sequence of valuations and conveyances. If you and your landlord cannot agree, the matter can be referred for arbitration.",
        ],
        "assumptions": [
            "'Most people work with a lawyer' is general advice, not on the form.",
            "‘Sequence of valuations and conveyances’ is general Cap. 239B procedure – the specific steps should be confirmed with the Ministry.",
            "Fees not stated on the form.",
        ],
    },

    # Senior care ------------------------------------------------------ #
    "home-care-programme": {
        "summary": [
            "The Home Care Programme is run by the National Assistance Board (NAB), part of the Ministry of People Empowerment and Elder Affairs. Trained care workers visit older Barbadians in their homes to help with the activities of daily living – washing, dressing, meal preparation, light housekeeping and companionship.",
            "The programme is for older Barbadians who can stay in their own homes with the right support. It is not a residential service.",
            "An NAB officer will visit the senior to assess their needs and agree a care plan. After the assessment, the NAB matches a care worker to the senior and arranges a schedule of visits.",
            "Bring a recent medical report from the senior's doctor. The NAB needs to know about medications, allergies and any conditions that will affect the care plan.",
        ],
        "assumptions": [
            "‘NAB officer will visit’ assessment process is general practice for home care programmes.",
            "‘Not a residential service’ is implicit in the programme description.",
            "Fees, processing times and eligibility criteria (age, income) are not on the form's section listings.",
            "Contact details (Wildey, St. Michael address) are working details that should be confirmed.",
        ],
    },

    "community-elder-care-programme": {
        "summary": [
            "The Community Elder Care Companion Programme is similar to the Home Care Programme but lighter-touch. A trained companion visits the senior at regular intervals for social interaction, conversation, light practical help and to keep an eye on their general wellbeing.",
            "It is for older Barbadians who are still largely independent but benefit from regular contact – particularly people who live alone or whose family is overseas.",
            "An NAB officer will speak to the senior to understand their interests, daily routine and any mobility needs. The NAB then matches a companion with similar interests.",
            "Bring a recent medical report and photo ID. The NAB will set up the first visit and check in regularly to make sure the match is working.",
        ],
        "assumptions": [
            "'Lighter-touch' description is inferred from the contrast with the Home Care Programme.",
            "‘Particularly people who live alone or whose family is overseas’ is a known target group but not on the form's section list.",
            "Fees and processing times not stated.",
        ],
    },

    "seniors-recreational-activities": {
        "summary": [
            "The Seniors' Recreational Activities Programme offers older Barbadians a wide range of community-based activities. Common offers include gentle exercise classes, social events, day trips to places of interest, learning sessions and crafts.",
            "Activities are designed to be accessible. The NAB takes mobility, dietary and medical needs into account when planning sessions.",
            "Most activities happen in community centres or at NAB venues. Some are free; others have a small charge to cover materials or transport.",
            "Sign up using the registration form. If the senior is doing physical activity, a recent medical clearance from their doctor is required.",
        ],
        "assumptions": [
            "'Some are free; others have a small charge' is general practice for community programmes.",
            "‘Medical clearance for physical activity’ is a working assumption.",
            "Processing times and exact activity calendars not stated.",
        ],
    },
}
