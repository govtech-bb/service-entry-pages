"""
Per-service extensions, part 2: business, companies, trade, youth.
Same structure as extensions.py.
"""

EXTENSIONS_2 = {

    # ================================================================ #
    # BUSINESS AND COMPANIES
    # ================================================================ #
    "register-a-domestic-company": {
        "summary": [
            "If you want to set up a company that operates in Barbados, you must register it with the Corporate Affairs and Intellectual Property Office (CAIPO). This is the standard route for any business that is not an International Business Company or a non-profit.",
            "Registration is done under the Companies Act, Cap. 308. A Barbadian attorney-at-law has to sign the declaration form on your behalf – the law requires it. Most people work with an attorney-at-law throughout the process, but you can also use a registered corporate services provider.",
            "Before you start, decide on a name. Reserve the name with CAIPO first, because if it is already in use, you will need to choose another. You will also need to decide on the directors, the shareholders and the share structure.",
            "Once incorporated, the company gets a certificate of incorporation and a unique company number. You can then open a bank account in the company’s name, register for taxes and start trading.",
        ],
        "assumptions": [
            "Name reservation fee of $25 BBD and incorporation fee of $750 BBD are illustrative. Actual fees are set by CAIPO and may have changed.",
            "‘A decision usually takes 5 to 10 working days’ is an estimate.",
            "‘A Barbadian attorney-at-law has to sign the declaration form on your behalf – the law requires it’ is the long-standing rule. The form itself just refers to ‘Attorney-at-Law’.",
            "List of supporting documents (Form 4, Form 9, notice of directors, notice of registered office) is based on standard CAIPO practice.",
        ],
    },

    "register-an-ibc": {
        "summary": [
            "An International Business Company (IBC) is a Barbadian company that does its business outside Barbados. Common uses include holding intellectual property, providing professional services to overseas clients, and managing offshore investments.",
            "To register an IBC, you need both a declaration from a Barbadian attorney-at-law (the standard company declaration form) and a Government Form 1 application. The combination is what makes it an IBC rather than a regular domestic company.",
            "An IBC must keep its records in Barbados, hold board meetings here and have a local registered office. These conditions are what allow the company to benefit from Barbados’s tax treaties and IBC tax regime.",
            "The application is reviewed by the International Business Unit alongside CAIPO. Police record certificates are required for every director and shareholder. The whole process typically takes longer than a standard domestic company because of the extra scrutiny.",
        ],
        "assumptions": [
            "Fees ($750 BBD incorporation, $1,000 BBD annual IBC licence) are illustrative. Actual fees should be confirmed with CAIPO and the International Business Unit.",
            "‘A decision usually takes 4 to 8 weeks’ is an estimate.",
            "‘Police record certificates for every director and shareholder’ is general practice for IBC applications.",
            "‘Hold board meetings in Barbados, keep records here, local registered office’ are general IBC rules but the exact wording in current law should be checked.",
        ],
    },

    "register-a-non-profit-company": {
        "summary": [
            "A non-profit company is a company that exists for a charitable, religious, educational or other public-good purpose. It is registered under the Companies Act, Cap. 308, but a different declaration form is used.",
            "The key difference between a non-profit and a regular company is what happens with any money or assets it has. A non-profit must use them for its stated purpose – they cannot be paid out to members as profit.",
            "Common examples include charities, religious organisations, sports clubs, professional associations and community groups. If your activity is for a public good and you do not plan to distribute profits, this is usually the right structure.",
            "Like other companies, a non-profit needs a Barbadian attorney-at-law to sign the declaration. The fees are usually lower than for a regular for-profit company.",
        ],
        "assumptions": [
            "‘A reduced incorporation fee for non-profit companies’ is a common practice in Caribbean company registries. Exact fees should be confirmed with CAIPO.",
            "‘A decision usually takes 5 to 10 working days’ is an estimate.",
        ],
    },

    "articles-of-reincorporation": {
        "summary": [
            "Some Barbadian companies were originally set up under the older Companies Act. If your company needs to be brought under the current Act, you file Articles of Reincorporation under Section 355.5.",
            "Reincorporation is not a fresh start. The company keeps the same company number and continues its existing contracts, debts and assets. What changes is the legal framework it sits under.",
            "Articles of Reincorporation set out the modern equivalents of the old company’s constitution – the maximum number of shares, restrictions on share issues or transfers, the size of the board, and any limits on what the company can do.",
            "Most companies file Articles of Reincorporation through their attorney-at-law, alongside an updated set of by-laws and a resolution of directors approving the change.",
        ],
        "assumptions": [
            "‘Filing fees are set by CAIPO’ – we have not named a figure because the form does not include one.",
            "‘A decision usually takes 4 to 6 weeks’ is an estimate.",
            "Document list (resolution, notice of registered office and directors, updated by-laws) is based on common CAIPO practice.",
        ],
    },

    "external-company-cancellation": {
        "summary": [
            "An external company is a company registered overseas that has been registered to do business in Barbados. If the company stops doing business in Barbados, the law requires it to file a notice of cancellation so the external company register stays accurate.",
            "The relevant section of the Companies Act is Section 338. The notice removes the company from the register of external companies but does not affect its existence in its home country.",
            "Before filing the notice, the directors usually pass a resolution approving the cancellation and prepare a statement of accounts covering activities up to the cancellation date.",
            "Most external companies file the notice through a Barbadian attorney-at-law who has been acting as their local agent.",
        ],
        "assumptions": [
            "‘Filing fees are set by CAIPO’ – we have not named a figure.",
            "‘A decision usually takes 4 to 6 weeks’ is an estimate.",
            "Document list (resolution, statement of accounts) is based on common CAIPO practice.",
        ],
    },

    "register-an-agent": {
        "summary": [
            "Companies registered with CAIPO can appoint an agent to act on their behalf. The agent is the person CAIPO will contact about the company – for example, to send reminders for annual returns or to confirm changes.",
            "Use the Registered Agent Application Form to register a new agent for the first time, to change the agent for a company, or to update the agent’s details. Most law firms and corporate services providers in Barbados act as registered agents for the companies they look after.",
            "The form is short. You give the agent number (if you already have one), the agent’s name, address, phone, fax and email, and the company they will be representing.",
            "Bring a letter of authority from the company confirming that they have appointed the agent. Without that, CAIPO will not record the change.",
        ],
        "assumptions": [
            "‘Updates are usually recorded within 5 working days’ is an estimate.",
            "‘There is no fee’ is inferred from the form not stating one.",
        ],
    },

    "geographical-indications-agent": {
        "summary": [
            "Geographical indications protect product names that come from a specific place – for example, ‘Champagne’ or ‘Scotch whisky’. The Geographical Indications Act, Cap. 320 sets out how these protections work in Barbados.",
            "If you are bringing or responding to a geographical indications matter under the Act, you can appoint an agent – usually an attorney-at-law – to handle the case on your behalf.",
            "Once the authorisation is filed, CAIPO will send all correspondence about the matter to the agent rather than to you directly. This makes the process simpler if you do not have time to manage it yourself or if you are based overseas.",
            "The form is the same whether the appointer is an individual or a company. Companies will need a board resolution confirming the appointment.",
        ],
        "assumptions": [
            "‘Authorisations are recorded within 5 working days’ is an estimate.",
            "‘There is no fee’ is inferred.",
        ],
    },

    "url-declaration": {
        "summary": [
            "Sometimes a business needs to prove that it legally owns a particular website domain – for example, when it is being sold, when it is acquired, or when it is used as a trademark.",
            "The URL declaration is a sworn statement made before an attorney-at-law. The declarant confirms that the URL is registered to and beneficially owned by the company.",
            "Bring a WHOIS print-out or registrar receipt as proof of the URL’s registration. The attorney-at-law witnesses your signature and stamps the document.",
            "There is no government fee. Your attorney-at-law may charge their normal fee for preparing and witnessing the declaration.",
        ],
        "assumptions": [
            "‘No government fee’ is inferred – URL declarations are not usually filed with a public authority.",
            "‘Same day with your attorney-at-law’ is an estimate based on common practice.",
        ],
    },

    "financial-declaration": {
        "summary": [
            "Some public officials and senior officers must make a financial declaration each year. The declaration sets out their assets, their liabilities, their income, and the same details for their spouse and any minor children.",
            "The duty to declare comes from the Prevention of Corruption Act and from other laws covering specific public roles. If you have been asked to declare, you will normally have received a written notice telling you what to include and when it is due.",
            "The form is long. It covers property, vehicles, bank and investment accounts, loans and mortgages, income, and gifts of $500 BBD or more received during the year.",
            "Late or incomplete declarations can lead to investigation. If you cannot get all the information in time, tell the Commission in writing so they know you are still working on it.",
        ],
        "assumptions": [
            "‘Some public officials, directors and senior officers’ – the exact list of people who must declare depends on which law you fall under. The form is generic.",
            "‘Gifts of $500 BBD or more’ is the threshold typically used. The form may use a different figure.",
            "‘Submit by the date in the notice you received’ – the form itself does not state a universal deadline.",
        ],
    },

    # ================================================================ #
    # TRADE, EXPORTS AND IMPORTS
    # ================================================================ #
    "caricom-certificate-of-origin": {
        "summary": [
            "If you are exporting goods from Barbados to another CARICOM country and you want them to qualify for preferential customs treatment, you need a CARICOM Certificate of Origin. The certificate is the proof that the goods are eligible.",
            "It is a combined document: part declaration by the exporter, and part certificate of origin issued by the Barbados Investment and Development Corporation (BIDC). You complete your side, BIDC checks the goods meet CARICOM rules of origin, and they issue the certified version.",
            "Bring the commercial invoice, the bill of lading or airway bill, the packing list and any documents that show the goods meet CARICOM rules of origin. ‘Rules of origin’ usually means a minimum amount of Barbadian or CARICOM content in what you are exporting.",
            "Without the certificate, your goods may still be exported, but they will face full customs duty in the destination country instead of the preferential rate. For most CARICOM exporters, the certificate is worth getting.",
        ],
        "assumptions": [
            "‘Certificates are usually issued within 3 to 5 working days’ is an estimate.",
            "Fees are not named – we have asked the reader to confirm with BIDC because the form does not state them.",
            "Document list (invoice, bill of lading, packing list, rules of origin evidence) is general practice for certificates of origin.",
        ],
    },

    "caricom-colombia-certificate": {
        "summary": [
            "Barbados and CARICOM have a trade agreement with Colombia. The agreement gives qualifying Barbadian goods preferential customs treatment when they arrive in Colombia, instead of full duty.",
            "The Certificate of Origin under this agreement is the proof that your goods qualify. It is issued by BIDC after you complete the form and provide supporting documents.",
            "It is similar to the standard CARICOM certificate, but the rules of origin and the form layout are specific to the Colombia agreement. You will need to identify which rule of origin your goods meet.",
            "If you regularly export to Colombia, talk to BIDC about getting set up with a streamlined process – it can save a lot of time on repeat shipments.",
        ],
        "assumptions": [
            "‘Certificates are usually issued within 3 to 5 working days’ is an estimate.",
            "‘Talk to BIDC about a streamlined process’ is general guidance, not a specific BIDC service.",
        ],
    },

    "caricom-costa-rica-certificate": {
        "summary": [
            "The Free Trade Agreement between CARICOM and Costa Rica gives qualifying goods preferential customs treatment when they move between the two markets. The Certificate of Origin is the proof that your goods qualify.",
            "Unlike a single-shipment certificate, this one can cover a period of time. You set the period on the form, and the certificate covers every shipment of the listed goods during that period.",
            "You need to identify the producer of the goods, if it is not the same as the exporter. You also need to give the HS tariff code for each item and confirm which origin criterion applies to it.",
            "BIDC reviews and issues the certificate. If a customs authority in Costa Rica later queries the origin of the goods, BIDC may be asked to confirm what they certified.",
        ],
        "assumptions": [
            "‘Certificates are usually issued within 3 to 5 working days’ is an estimate.",
            "‘Covers a period of time’ is a common feature of free-trade-agreement certificates; confirm the exact wording on the current form.",
        ],
    },

    "caricom-dominican-republic-certificate": {
        "summary": [
            "The Free Trade Agreement between CARICOM and the Dominican Republic gives qualifying goods preferential customs treatment. The Certificate of Origin is the proof.",
            "The form is bilingual – the same fields appear in English and in Spanish, so the certificate is recognised on both sides of the agreement. The Spanish heading is ‘Certificado de Origen’.",
            "You will need to confirm the country of origin, the HS code, the value, the quantity, and how the goods qualify under the rules of origin. BIDC reviews the application and issues the certificate.",
            "If you are exporting regularly under this agreement, keep good records – the Dominican Republic customs authority can ask for evidence supporting any certificate.",
        ],
        "assumptions": [
            "‘Certificates are usually issued within 3 to 5 working days’ is an estimate.",
        ],
    },

    "eur1-movement-certificate": {
        "summary": [
            "An EUR.1 movement certificate proves that goods you are exporting to the European Union (or another country with a similar trade agreement) qualify for preferential customs treatment. Without it, your goods face full duty on arrival.",
            "Customs and Excise issues EUR.1 certificates in Barbados. You complete the form for each shipment and provide documents that show the goods meet the rules of origin under the relevant trade agreement.",
            "The certificate covers a specific shipment. The next shipment needs its own certificate – there is no rolling version of EUR.1 for multiple shipments.",
            "Some exporters can become ‘approved exporters’, which lets them self-certify rather than apply for a new EUR.1 every time. That is a separate process – ask Customs and Excise about it if you export frequently.",
        ],
        "assumptions": [
            "‘Certificates are usually issued within 3 to 5 working days’ is an estimate.",
            "‘Approved exporters can self-certify’ is a general EU trade-agreement provision; confirm the current Barbadian implementation.",
            "Customs and Excise contact details (address, phone, email, hours) are illustrative and should be confirmed.",
        ],
    },

    "bidc-certificate-of-origin": {
        "summary": [
            "Some exports do not fit under one of the CARICOM trade agreements – for example, sales to countries with no specific trade agreement, or sales of products that are not covered by an agreement. For these, the Barbados Investment and Development Corporation issues a general certificate of origin.",
            "The certificate confirms that the goods were made in Barbados. It can be useful for customs in the destination country, for the buyer’s records, or to claim that goods are eligible for general-system-of-preferences (GSP) rates.",
            "Manufacturer details go in Part A. Exporter details follow if the exporter is not the same as the manufacturer. You will also need to confirm the goods, the consignee, the country of destination and the transport route.",
            "Bring an invoice and a packing list, plus proof that the goods were actually made in Barbados (for example, a manufacturer’s declaration or a list of materials and processes).",
        ],
        "assumptions": [
            "‘Certificates are usually issued within 3 to 5 working days’ is an estimate.",
            "‘Eligible for GSP rates’ is one possible use but not the only one. The certificate is general-purpose.",
        ],
    },

    "csme-complaint": {
        "summary": [
            "Under the Caribbean Single Market and Economy (CSME), CARICOM nationals have the right to move freely across member states. If you are denied that right at a port – for example, you are refused entry, asked irrelevant questions, or treated rudely – you can make a formal complaint.",
            "The complaint form covers ports of entry, ports of departure and inland posts in any CARICOM country. The CSME Unit reviews complaints and follows up with the country involved.",
            "Try to capture as much detail as you can while it is still fresh – the date, the time, the place, the names or badge numbers of officials, and the boarding pass or ticket details. The more specific your complaint, the easier it is to follow up.",
            "There is no fee. You should get an acknowledgement within 10 working days. A full investigation can take longer, especially if the CSME Unit needs to follow up with another country.",
        ],
        "assumptions": [
            "Contact details for the CSME Unit at the Tom Adams Financial Centre are illustrative and should be confirmed.",
            "‘Acknowledgement within 10 working days’ is an estimate.",
        ],
    },

    # ================================================================ #
    # YOUTH AND COMMUNITY
    # ================================================================ #
    "byac-recruitment": {
        "summary": [
            "The Barbados YouthADVANCE Corps (BYAC) is a Ministry of Youth, Sports and Community Empowerment programme. It gives young Barbadians training, work experience and a chance to serve their community.",
            "Members come from across the island and go through a structured programme of skills training, physical conditioning and community work. Trades include construction, hospitality, agriculture and customer service, alongside life skills like budgeting and team work.",
            "To apply, you complete a Recruitment Form. You also need a doctor to fill in a Health Assessment Form, and two referees to send in Reference Forms. The three documents go together as one application.",
            "Recruitment intakes happen at set times each year. If you miss one, you can apply for the next. Successful applicants are invited to an interview before being offered a place.",
        ],
        "assumptions": [
            "‘Aged 16 to 30’ eligibility is the commonly-quoted range. The form does not state an age range.",
            "‘A reply within 6 to 8 weeks of the closing date’ is an estimate.",
            "List of trades (construction, hospitality, agriculture, customer service) is based on BYAC’s general programme, not the form itself.",
            "Contact details (BYAC phone, info@byac.gov.bb email) are illustrative and should be confirmed.",
        ],
    },

    "byac-health-assessment": {
        "summary": [
            "BYAC members take part in physical training and community service work. The Ministry needs to know each applicant is healthy enough to do that safely. That is the purpose of the Health Assessment Form.",
            "You fill in the top of the form yourself with your name, contact details, allergies, conditions and any medications you take. Your doctor fills in the rest after examining you.",
            "Take the form with you to your appointment. The doctor will check the usual things – height, weight, blood pressure, eyes, ears, heart and lungs – and confirm whether you are fit to take part.",
            "Once your doctor has signed and stamped the form, send it back to BYAC. Your application will not move forward without it.",
        ],
        "assumptions": [
            "‘Your doctor may charge a fee’ is a common reality but not stated on the form.",
            "The list of things a doctor checks is general medical practice, not specified on the form.",
        ],
    },

    "byac-reference-form": {
        "summary": [
            "Every BYAC applicant needs two referees. The referees are people who know the applicant well and can speak honestly about their character, attitude and how they are likely to do in the programme.",
            "Good referees include teachers, employers, pastors, coaches and youth leaders. The form asks them to say how long they have known the applicant and in what capacity.",
            "Referees should not be relatives. The Ministry wants an independent view, not a family endorsement.",
            "The referee can send the completed form straight to BYAC, or give it back to the applicant in a sealed envelope to submit with their other documents.",
        ],
        "assumptions": [
            "‘Should have known the applicant for at least 2 years’ is a common reference requirement. The form may have different wording.",
            "‘Should not be a relative’ is a common rule but should be confirmed against the current form.",
        ],
    },

    "get-hired-programme": {
        "summary": [
            "Get Hired is a Ministry of Youth, Sports and Community Empowerment programme that helps young Barbadians prepare for and find work. It runs in cohorts each year.",
            "Participants get training in workplace skills – things like CV writing, interview practice, professional communication and basic digital skills – and a placement with an employer to put the training into practice.",
            "The programme is open to Barbadians who are out of work, looking to change careers, or new to the job market. There is no fee, and you do not need formal qualifications to apply.",
            "Applications open at set times each year and run for several weeks. You will hear back from the Ministry within four to six weeks of the closing date.",
        ],
        "assumptions": [
            "‘Aged 18 to 35’ is a common eligibility range for Get Hired but should be confirmed.",
            "‘Training in CV writing, interview practice, etc.’ is based on general programme descriptions.",
            "‘A reply within 4 to 6 weeks’ is an estimate.",
        ],
    },

    "pathways-employability-programme": {
        "summary": [
            "Pathways is the Ministry of Youth’s employability programme for young Barbadians who are not in school, training or full-time work. It combines classroom training, a work placement and one-to-one mentoring.",
            "The programme is designed for people who are still finding their direction. You do not need formal qualifications to apply. The training covers basic employability skills – communication, team work, time-keeping, customer service – plus the specific skills needed for the area of work you choose.",
            "The work placement is usually with a Barbadian employer. The Ministry matches participants and employers based on the skills the participant has been training in and the type of work the employer offers.",
            "There is no fee for the programme. Most participants come out with a clearer sense of what they want to do and the contacts to help them get there.",
        ],
        "assumptions": [
            "‘Aged 17 to 30’ is the commonly-quoted range for Pathways. The form may use different wording.",
            "Description of what the programme covers (classroom training, work placement, mentoring) is based on general programme descriptions, not the form.",
            "‘A reply within 4 to 6 weeks’ is an estimate.",
        ],
    },

    "yes-first-contact": {
        "summary": [
            "The Youth Entrepreneurship Scheme (YES) helps young Barbadians turn ideas into businesses. It is run by the Division of Youth and Culture in the Office of the Prime Minister.",
            "The First Contact form is the starting point. You tell YES about yourself, your business idea (or your existing business), and what kind of support you are looking for – training, funding, mentoring, or just someone to talk through your plans with.",
            "Once your form is in, a YES officer will get in touch within two weeks to arrange a meeting. The meeting is usually one-to-one and runs for about an hour.",
            "The First Contact form is not an application for funding. It is the start of a conversation. Funding, training and mentoring all come later, once YES understands what you need.",
        ],
        "assumptions": [
            "‘Aged 18 to 35’ eligibility is the commonly-quoted YES range.",
            "‘An existing business that is under 3 years old’ is commonly used. The form may use different wording.",
            "‘You will be contacted within 2 weeks’ is an estimate.",
            "Contact details for the Division of Youth and Culture are illustrative.",
        ],
    },

    "nscp-camper-registration": {
        "summary": [
            "The National Summer Camp Programme (NSCP) is the Ministry of Youth’s annual summer camp. It runs across parishes during the school holidays and gives children a mix of sports, arts, learning and community activities.",
            "Children aged 7 to 12 are the main intake. Parents and guardians register children using the NSCP Camper Registration form.",
            "The 2025 form is currently not open. Check back when registration opens – usually a few weeks before the summer holidays begin.",
            "Bring (or upload) the child’s birth certificate, the parent or guardian’s photo ID and the child’s most recent school report. Let the Ministry know about any allergies, medical conditions or dietary needs so the camp staff can plan for them.",
        ],
        "assumptions": [
            "‘Aged 7 to 12’ is the commonly-quoted NSCP range.",
            "‘Confirm fees when registration opens’ – we have not named a figure because the form is not currently open.",
            "‘Places are usually offered within 2 to 4 weeks of the closing date’ is an estimate.",
        ],
    },

    "national-community-cultural-training": {
        "summary": [
            "The National Community Cultural Training Programme is a free Ministry of Youth programme that gives young Barbadians a chance to train in community-based cultural activities. Drumming, dance, drama and visual arts are common strands.",
            "Classes run after school and at weekends across the parishes. Trainers are usually established practitioners in their field, supported by the Ministry’s cultural team.",
            "The programme is open to people aged 10 to 25. If you are under 16, a parent or guardian needs to register you and give their consent.",
            "Places are usually confirmed within two weeks of the closing date. There is no fee.",
        ],
        "assumptions": [
            "‘Aged 10 to 25’ is the commonly-quoted eligibility range.",
            "‘Places are usually confirmed within 2 weeks’ is an estimate.",
            "List of cultural strands (drumming, dance, drama, visual arts) is based on the programme’s general scope. The current form may list different options.",
        ],
    },

    "yar-performing-arts": {
        "summary": [
            "Youth Achieving Results (YAR) supports young Barbadians in the arts. The Performing Arts strand is for people working in music, dance, theatre and spoken word.",
            "You get classes with experienced practitioners, mentoring from established artists, and performance opportunities – sometimes at Ministry events, sometimes at festivals.",
            "The programme is open to people aged 12 to 30. If you are under 16, a parent or guardian needs to register you.",
            "There is no fee. You can include a performance reel or sample with your application if you have one, but it is not required.",
        ],
        "assumptions": [
            "‘Aged 12 to 30’ is the commonly-quoted eligibility range.",
            "‘Places are usually confirmed within 2 weeks’ is an estimate.",
            "Description of mentoring and performance opportunities is based on the programme’s general scope, not the form.",
        ],
    },

    "yar-visual-arts": {
        "summary": [
            "Youth Achieving Results (YAR) supports young Barbadians in the arts. The Visual Arts strand is for people working in painting, drawing, photography, sculpture and digital art.",
            "You get classes with experienced practitioners, mentoring from established artists, and a chance to show your work at end-of-programme exhibitions.",
            "The programme is open to people aged 12 to 30. If you are under 16, a parent or guardian needs to register you.",
            "There is no fee. You can include a portfolio or sample of recent work with your application if you have one – it helps the team understand where you are and how the programme can support you.",
        ],
        "assumptions": [
            "‘Aged 12 to 30’ is the commonly-quoted eligibility range.",
            "‘Places are usually confirmed within 2 weeks’ is an estimate.",
        ],
    },

    "youth-mc-training": {
        "summary": [
            "The Youth MC Training Programme trains young Barbadians to MC, present and host – on stage, on radio, and online. It is run by the Ministry of Youth, Sports and Community Empowerment.",
            "Training covers the basics of stage presence, scriptwriting, voice control, audience interaction and working with a production team. Participants get coaching from established MCs and presenters.",
            "The 2025 form is currently not open. Check back when registration opens.",
            "The programme is open to people aged 14 to 25. If you are under 16, a parent or guardian needs to register you and give their consent.",
        ],
        "assumptions": [
            "‘Aged 14 to 25’ is the commonly-quoted eligibility range.",
            "‘Places are usually confirmed within 2 weeks’ is an estimate.",
            "List of training topics is based on common MC training, not the form.",
        ],
    },
}
