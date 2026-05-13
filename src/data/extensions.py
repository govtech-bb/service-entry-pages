"""
Per-service extensions: longer plain-language overviews and an explicit list of
every guess I made.

Build merging rules (see build.py):
- If a slug has `summary` here, it REPLACES the summary from the base catalogue.
- If a slug has `assumptions`, they are appended to the service.

Plain language. British English. Sentences under 20 words where possible.
"""

EXTENSIONS = {

    # ================================================================ #
    # DRIVING AND TRANSPORT
    # ================================================================ #
    "register-or-renew-a-vehicle": {
        "summary": [
            "You must register your vehicle with the Barbados Licensing Authority before you can use it on the road. After that, you renew the registration every year so you can keep driving it.",
            "First-time registration happens when a vehicle is brand new, when it has just been imported, or when it has changed owner. The Licensing Authority records who owns the vehicle, what it looks like, the engine and chassis numbers, what you will use it for, and where it is normally kept.",
            "If you are renewing an existing registration, you only need to fill in the first two lines of the form and anything that has changed since last year – for example, a new address or a change of insurer.",
            "The form is officially called the LA.33 Application for Registration or Renewal of Licence for Motor Vehicle. There are separate paths if your vehicle is owned by a company, a partnership or a sole trader – see the related declaration form.",
        ],
        "assumptions": [
            "The annual fees shown (from $400 BBD for a private car, $1,000 BBD for goods or commercial, $200 BBD for a motorcycle) are illustrative. Actual fees are set by the Barbados Revenue Authority and may have changed.",
            "‘Issued the same day if all your documents are in order’ is based on common BLA practice, not stated on the form.",
            "Vehicle inspection requirement (‘needed for vehicles over a certain age’) is general practice. The exact threshold should be confirmed with the BLA.",
            "Hours of opening (8:15am to 3:30pm, Monday to Friday) and the BLASupport@barbados.gov.bb email need to be confirmed with the BLA.",
        ],
    },

    "import-a-vehicle": {
        "summary": [
            "You must get permission from the Barbados Licensing Authority before you bring a vehicle into Barbados. The Licensing Authority needs to know about you, the vehicle, where it is coming from and how it will be used.",
            "An import permit is separate from the customs duty you pay when the vehicle actually arrives. The Barbados Revenue Authority handles the duty. The Licensing Authority handles the permit.",
            "If you qualify for a duty-free concession – for example, as a returning national or a person with a disability – you can apply for that as well so you do not pay customs duty. See ‘Apply for a duty-free vehicle concession’.",
            "The form is called the Application for the Importation of Vehicles into Barbados. You need it whether the vehicle is new or used, and whether it is coming by sea or by air.",
        ],
        "assumptions": [
            "Processing time of ‘2 to 4 weeks’ is an estimate. The form does not state how long a decision takes.",
            "‘An import permit application fee is payable’ is inferred – the form does not state a fee.",
            "Document list (bill of sale, export certificate, bill of lading, photo ID) is the common BLA practice. The form itself does not enumerate the documents you must attach.",
        ],
    },

    "vehicle-inspection": {
        "summary": [
            "You must have your vehicle inspected by the Barbados Licensing Authority before it can be registered, and from time to time after that. The inspection checks that the vehicle is safe to drive.",
            "Inspectors look at the lights, brakes, tyres, body, chassis number, engine number and other key items. They also confirm the make, model and year so the registration record matches the vehicle.",
            "If the vehicle passes, you get a certificate on the same day. If it fails, you get a list of the problems that need to be fixed before you can come back for another inspection.",
            "The form is the LA.36R Application for Inspection of a Motor Vehicle. You can also be asked to bring your vehicle in for a re-inspection after major changes – for example, a new engine or a change from private to commercial use.",
        ],
        "assumptions": [
            "Inspection fee ‘from $50 BBD’ is illustrative. The current fee is set by the Barbados Revenue Authority.",
            "‘Inspections normally take less than an hour’ is an estimate based on common BLA practice.",
            "The list of items inspectors look at (lights, brakes, tyres etc.) is based on general motor-vehicle inspection practice, not the form itself.",
        ],
    },

    "sell-a-vehicle": {
        "summary": [
            "Under Section 18 of the Road Traffic Act, if you sell a vehicle for money you must tell the Barbados Licensing Authority. This keeps the Licensing Authority’s record of who owns what up to date.",
            "There is one version of the Sale of Vehicle form for a single owner and one version for joint owners. They ask for the same things – who you are, what the vehicle is, who you sold it to and whether you want to keep your registration number.",
            "You can choose to keep your registration number if you want to put it on a different vehicle later. If you do not say anything, the registration number goes back into the Licensing Authority’s pool.",
            "Bring the registration card or disc with you. The buyer will not be able to register the vehicle in their name until you have completed this step.",
        ],
        "assumptions": [
            "We have merged the single-owner and joint-owner versions of the Sale of Vehicle form onto one entry page. The BLA may want to keep them as two separate services.",
            "‘Recorded the same day’ is based on common BLA practice. The form does not state a processing time.",
            "Document list (registration card or disc, receipt of sale, photo ID) is inferred from standard BLA practice.",
        ],
    },

    "transfer-a-vehicle": {
        "summary": [
            "If you are giving a vehicle to someone with no money changing hands – for example, to a family member or as a gift – you still need to tell the Barbados Licensing Authority.",
            "The Transfer of Vehicle form is similar to the Sale of Vehicle form, but it is used only when there is no payment. Like the sale form, there is a single-owner version and a joint-owner version.",
            "After the transfer, the new owner has to register the vehicle in their own name. They will not be able to do that until your transfer has been recorded.",
            "Section 18 of the Road Traffic Act requires this notification. The Licensing Authority will record the transfer and update the registration of the vehicle.",
        ],
        "assumptions": [
            "We have merged the single-owner and joint-owner versions of the Transfer of Vehicle form onto one entry page.",
            "‘Recorded the same day’ is based on common BLA practice. The form does not state a processing time.",
            "Document list (registration card or disc, photo ID for each owner) is inferred from standard BLA practice.",
        ],
    },

    "change-vehicle-colour": {
        "summary": [
            "Your registration record includes the colour of your vehicle. If you respray it or wrap it in a different colour, you must tell the Barbados Licensing Authority so the record matches the vehicle.",
            "This is a short form. You confirm who you are, the registration number, the current colour and the new colour. The Licensing Authority updates the record and approves the change.",
            "It matters because traffic enforcement and the police rely on the registration record. If your vehicle is stopped or stolen, the colour on file needs to match what the vehicle actually looks like now.",
        ],
        "assumptions": [
            "‘Approval given the same day’ is based on common BLA practice. The form does not state a processing time.",
            "‘There is no fee’ is inferred – the form does not state a fee.",
        ],
    },

    "change-vehicle-engine": {
        "summary": [
            "Every vehicle has a unique engine number. The Barbados Licensing Authority records that number when you register the vehicle. If the engine is replaced, the number changes – and the record needs to be updated to match.",
            "You should tell the Licensing Authority within 30 days of changing the engine. You will need to say where the new engine came from – for example, from a dealer or a scrapped vehicle – and what happened to the old one.",
            "The old engine can be sold, transferred to someone else, disposed of, or kept in your possession. The form asks you to say which.",
            "The change is recorded against your existing registration. You should not need a new registration card unless other details have also changed.",
        ],
        "assumptions": [
            "The ‘30-day’ deadline is a common practice in motor-vehicle administration. The form itself does not state a deadline.",
            "‘Approval given the same day’ is based on common BLA practice.",
            "‘There is no fee’ is inferred from the form not stating one.",
        ],
    },

    "change-vehicle-use": {
        "summary": [
            "Your registration record says what the vehicle is used for – for example, private use, hire, goods or public service. The fees and the insurance you need depend on that classification.",
            "If you change how you use the vehicle, you must apply to the Barbados Licensing Authority for the change to be approved. This is especially important if you are moving from private to commercial use, because commercial use carries different fees and stricter insurance requirements.",
            "The Licensing Authority may need to inspect the vehicle again before approving the change. Your insurance must also be updated to match the new use before you drive the vehicle commercially.",
            "The form is a short letter to the Chief Licensing Officer. You confirm the vehicle, the current use and what you want to change it to.",
        ],
        "assumptions": [
            "‘A decision is usually given within 5 working days’ is an estimate. The form does not state a processing time.",
            "‘A fee may apply depending on the new vehicle class’ is inferred from how vehicle classification fees normally work.",
            "Document list (photo ID, registration card, updated insurance) is inferred from standard practice.",
        ],
    },

    "vehicle-investigation": {
        "summary": [
            "If a vehicle is off the road, you can ask the Barbados Licensing Authority to investigate it. The investigation confirms key details like the registration number, chassis number, engine number, make, model and condition.",
            "People usually ask for an investigation when they need to clear up the record on a vehicle – for example, to settle an insurance claim, to support a sale, or to write the vehicle off.",
            "The Licensing Authority will go to where the vehicle is being kept. You will need to give them the name and phone number of a contact at that location so they can arrange access.",
            "The fee is currently $50 BBD. Pay it at the Barbados Revenue Authority before you apply, and bring the receipt with you.",
        ],
        "assumptions": [
            "Although the form states a $50 BBD fee, it does not mention how long the investigation usually takes. ‘Within 10 working days’ is an estimate.",
            "Document list (photo ID, proof of ownership) is inferred from standard practice. The form itself does not specify what to bring.",
        ],
    },

    "vanity-plate": {
        "summary": [
            "A vanity plate is a personalised number plate. Instead of a regular number, you choose the letters and numbers you want – for example, your initials or a meaningful word.",
            "An Advisory Committee at the Barbados Licensing Authority reviews every application. They make sure the plate is not offensive, contentious, sensitive, sexual or in breach of a trademark. They reserve the right to accept or reject any request.",
            "The first-time registration is $3,000 BBD. After that, you pay $1,000 BBD each year to keep the plate. These fees are clearly stated on the form itself.",
            "If the plate you want is already in use, or the Committee rejects it, you can amend your request and apply again.",
        ],
        "assumptions": [
            "‘The Advisory Committee usually decides within 4 to 6 weeks’ is an estimate. The form does not state a processing time.",
            "‘Proof of payment of the registration fee’ requirement is inferred. The form does not list documents to attach.",
        ],
    },

    "retain-registration-number": {
        "summary": [
            "Sometimes a vehicle goes off the road for a reason other than a sale – for example, it has been written off after an accident, it is being repaired, or it has changed from private to commercial use.",
            "If you want to put the same number on a different vehicle later, you can ask the Barbados Licensing Authority to hold the registration number for you. The number stays reserved for up to one year after its expiry date.",
            "You need to say why your vehicle is off the road. The form lists the three reasons that are usually accepted: total loss, under repair, or changed from private to commercial use.",
            "If you have not used the number on another vehicle within one year, it goes back into the Licensing Authority’s pool and can be issued to someone else.",
        ],
        "assumptions": [
            "‘Approval is usually given within 5 working days’ is an estimate. The form does not state a processing time.",
            "‘There is no fee’ is inferred from the form not mentioning one.",
        ],
    },

    "scrap-or-sell-vehicle-in-parts": {
        "summary": [
            "When a vehicle is no longer roadworthy, you can either scrap it or sell it for parts. Either way, the Barbados Licensing Authority needs to know so the vehicle can be permanently taken off the road.",
            "Scrapping means the vehicle as a whole is destroyed. Selling in parts means the vehicle is broken up and the parts are sold to other owners or workshops. The form lets you tick whichever applies.",
            "Once the Licensing Authority records the change, you will no longer be liable for vehicle licence fees. The registration number is freed up and the chassis is taken off the active register.",
            "Make sure you have the registration card or disc with you. If you also want to keep the registration number for a future vehicle, fill in the Retain Registration Number letter at the same time.",
        ],
        "assumptions": [
            "‘Confirmation is usually given within 5 working days’ is an estimate. The form does not state a processing time.",
            "‘There is no fee’ is inferred from the form not stating one.",
        ],
    },

    "graphics-on-vehicle": {
        "summary": [
            "If you want to put a logo, lettering or a graphic design on a vehicle, you must get permission from the Barbados Licensing Authority first. This applies whether the graphics go on the front, the rear or the sides.",
            "You cannot put graphics on the windows or windscreens. That rule comes from Section 20 (2) of the Road Traffic Regulations and is not negotiable.",
            "Send an image of the proposed graphics with your application – a photograph or a clear drawing is fine. The Licensing Authority will tell you whether it is approved.",
            "Do not apply the graphics before you get approval. If you do and the design is rejected, you will have to remove it at your own cost.",
        ],
        "assumptions": [
            "‘A decision is usually given within 10 working days’ is an estimate. The form does not state a processing time.",
            "‘There is no fee’ is inferred from the form not stating one.",
        ],
    },

    "duty-free-vehicle-concession": {
        "summary": [
            "Some people and businesses can bring in a vehicle without paying customs duty. This is called a duty-free concession. Returning nationals, people with disabilities, government employees, diplomats and certain authorised businesses are common categories.",
            "There are two versions of the application: one for individuals and one for businesses. Both ask for the same vehicle details – registration, engine and chassis numbers, year and vehicle type.",
            "Before you apply to the Barbados Licensing Authority, you usually need a letter of approval from the relevant ministry or agency. That letter is what tells the Licensing Authority you are eligible for a concession.",
            "Once your concession is processed, the Licensing Authority will phone or email you to collect the document. The duty-free status only removes customs duty – other fees, like the licence fee, may still apply.",
        ],
        "assumptions": [
            "We have merged the individual and business versions of the form onto one entry page.",
            "‘A letter of approval from the relevant ministry or authority’ requirement is general practice. The form itself just asks for the vehicle details.",
            "The categories of people who can apply (returning national, disability, government employee, etc.) are inferred from common Barbadian practice, not listed on the form.",
        ],
    },

    "alternate-fuel-levy": {
        "summary": [
            "Since April 2023, the Government of Barbados has charged an Alternate Fuel Levy on vehicles that are not powered by petrol or diesel. This mainly affects electric vehicles and some hybrids.",
            "The levy is $25 BBD per month or $300 BBD per year. You choose which option you prefer. These figures come directly from the Barbados Licensing Authority’s explanatory document.",
            "The levy is collected by the Barbados Revenue Authority. The Licensing Authority records the payment against your vehicle so that, at renewal, your record shows you have paid the levy.",
            "If your vehicle is not on the road – for example, it has been written off or is being repaired – you do not need to pay the levy for that period. Tell the Licensing Authority so they can update your record.",
        ],
        "assumptions": [
            "The fees ($25 BBD monthly, $300 BBD annually) come from the form. Everything else (where to pay, what happens if a vehicle is off the road) is inferred.",
            "‘Payment is processed the same day’ is an estimate.",
        ],
    },

    "international-circulation-permit": {
        "summary": [
            "If you are visiting Barbados with your own vehicle for a short time, you must register it for the length of your stay. The Licensing Authority gives you an International Circulation Permit (ICP), which is your temporary registration.",
            "You need an ICP if you are coming on holiday, on business or for a short work assignment with a vehicle that is registered overseas. Without it, your vehicle is not legally allowed on Barbadian roads.",
            "Bring the overseas registration document, your overseas insurance certificate and any shipping documents. If you are travelling on a Carnet de Passage, bring that too.",
            "The permit lasts for the length of your planned stay. If you decide to stay longer, you must apply to extend the ICP before it expires.",
        ],
        "assumptions": [
            "‘Permits are usually issued within 5 working days’ is an estimate.",
            "Fee structure (‘depends on the length of stay and the vehicle class’) is general practice. The form itself does not list a fee schedule.",
            "Document list (registration, insurance, Carnet de Passage, shipping documents) is based on common ICP practice, not the form.",
        ],
    },

    "business-vehicle-declaration": {
        "summary": [
            "Section 2 of the Road Traffic (Amendment) Act, 2018-31 says that any business that owns a vehicle must declare who is behind that business. The declaration tells the Barbados Licensing Authority who the owners, partners or directors are.",
            "There is one version of the form for a sole trader, one for a partnership and one for a company. They all ask for the same things, just in slightly different layouts.",
            "Make the declaration when you first register a business-owned vehicle, and update it whenever the ownership, partners or directors change. The Licensing Authority keeps the declaration on file alongside the vehicle’s registration.",
            "You will need to bring your certificate of incorporation or business registration, photo ID for every signatory, and your business stamp or seal.",
        ],
        "assumptions": [
            "We have merged the sole trader, partnership and company versions of the declaration onto one entry page.",
            "‘Recorded the same day’ and ‘there is no fee’ are inferred from the form not stating either.",
        ],
    },

    "vehicle-registration-summary": {
        "summary": [
            "The Vehicle Registration Summary Sheet is a one-page document the Barbados Licensing Authority uses to capture the key facts about a newly-imported, newly-registered or re-registered vehicle.",
            "It is normally completed alongside the main registration form. The Licensing Authority uses the summary sheet to confirm the registration type – for example, ‘new import with new registration number’ or ‘transfer’ – and to record the chassis and engine numbers in one place.",
            "Citizens rarely fill this in on their own. Most people will see it as part of the bundle of paperwork their dealership or shipping agent submits on their behalf.",
            "If you are managing the import yourself, complete it together with the LA.33 registration form and the Application for the Importation of Vehicles into Barbados form.",
        ],
        "assumptions": [
            "Because the summary sheet is normally completed alongside other registration forms, fees and processing times are tied to those forms rather than to this one. The entry page reflects that.",
            "‘Citizens rarely fill this in on their own’ is a working assumption – it could be that more individuals than I expect do submit it directly.",
        ],
    },

    # ================================================================ #
    # NATIONAL INSURANCE AND BENEFITS
    # ================================================================ #
    "old-age-contributory-pension": {
        "summary": [
            "The Old Age Contributory Pension is a monthly payment from the National Insurance Office for people who have reached pension age and have paid enough National Insurance contributions during their working life.",
            "Full pension age in Barbados is 67. You can also choose to claim from age 60 at a reduced rate, but only if you have stopped working. The reduction stays for as long as you receive the pension.",
            "Whether you get the full or reduced rate depends on the number of contributions you have paid. The National Insurance Office will look at your record when you apply and confirm what you are eligible for.",
            "Once you are receiving the pension, you have to send in a Life Certificate every June and December so payments keep coming. Most people are paid by direct deposit – see the related services for both.",
        ],
        "assumptions": [
            "Pension age of 67 is the current statutory age. It has changed in the past and could change again. ‘Reduced rate from age 60’ is the long-standing rule but the exact percentage is not on the form.",
            "‘A first decision usually takes 6 to 12 weeks’ is an estimate.",
            "The list of documents (national ID, birth certificate, marriage certificate, bank header, payslips) is based on common NIS practice. The form lists relevant sections but not a full document checklist.",
        ],
    },

    "unemployment-benefit": {
        "summary": [
            "Unemployment benefit is a weekly payment from the National Insurance Office for people who have stopped working through no fault of their own. It runs for up to 26 weeks while you look for a new job.",
            "To claim, you must have made at least 20 weeks of contributions in the 3 years before you stopped working. You must also be willing and able to take a suitable new job – the benefit is meant to support you while you look, not while you wait.",
            "You should apply within 21 days of your last day at work. If you wait longer, you may lose some of your benefit. Bring the Termination of Services or Layoff Certificate your employer gave you, your last payslip and your bank account details.",
            "The benefit cannot be paid at the same time as another NIS benefit. If you find work while claiming, you must tell the National Insurance Office straight away.",
        ],
        "assumptions": [
            "‘At least 20 weeks of contributions in the 3 years before you stopped working’ is the long-standing eligibility rule. It is not stated on the form itself.",
            "The 21-day application window is general practice. The form does not state a deadline.",
            "‘Up to 26 weeks’ duration is the standard maximum. The form does not state the duration.",
            "‘A first decision usually takes 4 to 6 weeks’ is an estimate.",
        ],
    },

    "termination-of-services-certificate": {
        "summary": [
            "When an employee stops working, their employer must complete a Termination of Services or Layoff Certificate. This is required under Regulation 47 of the National Insurance and Social Security Act.",
            "The certificate is the employer’s formal statement that the employee has stopped working, why they have stopped, and how much they were earning in the last 12 weeks. The employee then uses it to claim unemployment benefit.",
            "Employers should complete it promptly. The longer it takes, the longer the former employee has to wait for benefit payments to start.",
            "The completed certificate can either be returned to the National Insurance Office directly or given to the worker to take with them when they apply.",
        ],
        "assumptions": [
            "‘Most employers can complete the certificate within a week’ is an estimate.",
            "‘There is no fee’ is inferred from the form not stating one.",
        ],
    },

    "nis-direct-deposit": {
        "summary": [
            "Most NIS benefits and pensions can be paid by direct deposit into your bank or credit union account. This is faster, safer and means you do not have to collect a paper cheque.",
            "To set it up, you need to give the National Insurance Office the details of your account. The simplest way is to bring a copy of the header from your account – the document that shows your name, your account number and the branch.",
            "Most banks and credit unions can print this header for you on request. Some online banking apps let you download it as a PDF.",
            "Once your form is processed, the next payment will normally go straight to your account. If you change banks or accounts later, submit a new Direct Deposit Form to update the record.",
        ],
        "assumptions": [
            "‘Direct deposit is usually active within 1 to 2 payment cycles’ is an estimate.",
            "‘There is no fee’ is inferred.",
            "Description of how to get an account header (banking app, branch) is general guidance, not specific to any one Barbadian bank.",
        ],
    },

    "nis-educational-status": {
        "summary": [
            "If a child or young adult is receiving a Survivors’ Benefit or a Death Benefit and they are still in full-time education between the ages of 16 and 25, the benefit can continue. The National Insurance Office needs proof of their student status to keep paying.",
            "The Educational Status Form is that proof. It is completed and stamped by the school, college or university, then sent to the National Insurance Office.",
            "You will normally need a new form every academic year. The Office will pause payments if a form has not come in.",
            "If the student takes a break from study, finishes their course, or starts working full-time, the benefit ends. Tell the National Insurance Office promptly.",
        ],
        "assumptions": [
            "‘Aged 16 to 25’ is the typical range for student survivors’ benefit eligibility. The form does not state the age range.",
            "‘Confirmation is recorded within 2 weeks’ is an estimate.",
            "‘New form for each new academic year’ is general practice, not explicit on the form.",
        ],
    },

    "nis-life-certificate": {
        "summary": [
            "Every six months, the National Insurance Office needs to confirm that someone receiving a pension is still alive. This is the purpose of the Life Certificate.",
            "You sign the certificate, and an approved witness – for example, a Justice of the Peace, a Notary Public, a Minister of Religion, a Permanent Secretary, or an officer at a Barbadian Consulate or High Commission – signs and stamps it to confirm they have seen you in person.",
            "Send the completed certificate to the National Insurance Office by 30 June and 31 December every year. If it does not arrive in time, payments may pause until the Office can confirm you are still alive.",
            "If you are living overseas, the Barbadian Consulate or High Commission near you can act as the witness so you do not have to travel back to Barbados to keep your pension active.",
        ],
        "assumptions": [
            "The deadlines of 30 June and 31 December are inferred from the ‘June and December’ instruction on the form. The form does not state exact dates.",
            "List of approved witnesses is based on common Barbadian practice. The form itself may list a different set.",
        ],
    },

    "self-employed-contributions-certificate": {
        "summary": [
            "If you are self-employed in Barbados, you pay your own National Insurance contributions. Sometimes you need formal proof that you have done so – for example, when applying for a loan, a visa or filing your tax return.",
            "The Contributions Payment Certificate is that proof. It is an official statement from the National Insurance Office showing what you have paid, and for which periods.",
            "On the form, you tell the Office your details, the period the certificate should cover and what you need it for. The wording on the certificate is sometimes tailored to the purpose, so it helps to be specific.",
            "Bring any past payment receipts you have. They make it easier for the Office to match your records and avoid delays.",
        ],
        "assumptions": [
            "‘Certificates are usually ready within 10 working days’ is an estimate.",
            "‘There is no fee’ is inferred.",
        ],
    },

    "nis-online-employee": {
        "summary": [
            "The NIS Online Social Security Service is the National Insurance Office’s online portal for individuals. Once you have an account, you can check your contribution record, update your details and apply for some benefits online instead of at the office.",
            "You only need to register once. After that, you log in with your details whenever you need to use the service.",
            "Registration is in person. You take a completed registration form and a valid photo ID to the National Insurance Office, and they activate the account for you.",
            "There is no fee. If you change employer or move address, log in and update your account so the Office always has your current details.",
        ],
        "assumptions": [
            "‘Account is usually active within 5 working days’ is an estimate.",
            "‘There is no fee’ is inferred.",
        ],
    },

    "nis-online-employer": {
        "summary": [
            "The NIS Online Social Security Service has a separate area for employers. With an account, you can submit your monthly contribution returns, pay contributions and register new hires without coming into the office.",
            "You need to register your business once. The authorised contact named on the form will be the person who logs in and runs the account.",
            "Bring your certificate of incorporation or business registration, plus photo ID for the authorised contact. If the contact changes later, send a new registration form to update the record.",
            "Most active employers in Barbados now manage their NIS obligations through this portal.",
        ],
        "assumptions": [
            "‘Account is usually active within 5 working days’ is an estimate.",
            "‘There is no fee’ is inferred.",
            "‘Most active employers now manage their NIS obligations through this portal’ is a working assumption.",
        ],
    },

    "dp10-contributions-certificate": {
        "summary": [
            "The DP-10 is a National Insurance Contributions Certificate. Employers issue one to every employee at the end of each tax year. It shows the contributions that have been paid for the employee during that year.",
            "You use the DP-10 mainly for your annual tax return – it is the document the Barbados Revenue Authority looks at to confirm your NIS contributions for the year.",
            "If you have lost your DP-10, your first step is to ask your employer for a replacement. They are required to issue one for each tax year you worked there.",
            "If you cannot get it from your employer – for example, because the company has closed – the National Insurance Office can usually issue a replacement directly.",
        ],
        "assumptions": [
            "‘Replacements are usually ready within 10 working days’ is an estimate.",
            "‘There is no fee’ is inferred.",
        ],
    },

    # ================================================================ #
    # FIREARMS
    # ================================================================ #
    "firearm-licence": {
        "summary": [
            "Under the Firearms Act, you must have a licence before you can have, use or carry a firearm in Barbados. This is the standard licence for an individual – a single firearm, used for a specific reason like sport shooting, hunting or work.",
            "Applications go to The Royal Barbados Police Force. The Commissioner of Police reviews every one. You will need to give a clear reason for needing a firearm, and you will need to show that you can store it safely.",
            "Two character references are required. The referees should have known you for at least five years and should not be relatives.",
            "A firearm licence is valid for one year and must be renewed before it expires. If your circumstances change – for example, you sell the firearm or move address – you must tell the Police Headquarters.",
        ],
        "assumptions": [
            "‘Over 18’ minimum age is inferred from common firearms law practice. The form does not state a minimum age.",
            "‘Two character references’, ‘known you for at least 5 years’, ‘not be relatives’ are common practice. The form may have different wording.",
            "‘8 to 12 weeks’ processing time is an estimate.",
            "‘Valid for one year’ is the typical renewal cycle. The form does not state a duration.",
            "Fee structure is not on the form – we have said ‘fees vary’ rather than name a figure.",
        ],
    },

    "firearm-import-export-licence": {
        "summary": [
            "If you want to bring a firearm into Barbados, or send one out of the country, you need a separate licence from your individual firearm licence. The form for this is Form B under the Firearms Act.",
            "You can apply if you have a current firearm licence yourself, or if you are a registered dealer, gunsmith, collector or shooting club.",
            "You need to give the make, model, calibre and serial number of the firearm, plus where it is coming from or going to. The Commissioner of Police reviews every application.",
            "Customs at the port of arrival or departure will check the licence. Travelling with a firearm without one is a serious offence.",
        ],
        "assumptions": [
            "‘A decision usually takes 6 to 10 weeks’ is an estimate.",
            "Document list is inferred from common firearms law practice – the form itself does not provide a checklist.",
        ],
    },

    "firearms-dealer-licence": {
        "summary": [
            "If you want to sell firearms, repair them as a gunsmith, or hold a registered collection, you need a special licence under Section 6 of the Firearms Act. This is Form C.",
            "There are two parts to the form. Part A is for individuals applying in their own name. Part B is for companies. If a company is applying, every director and partner needs to be named.",
            "Police record certificates are required for every named applicant. You also have to show that your premises and storage are approved by The Royal Barbados Police Force.",
            "This is the most rigorous of the firearms licences. Decisions usually take longer than for a single-firearm licence because the Police have to check every person and every storage location.",
        ],
        "assumptions": [
            "‘21 or over’ minimum age is inferred from common dealer-licence practice. The form does not state a minimum age.",
            "‘10 to 14 weeks’ processing time is an estimate.",
            "Document list is inferred from common practice for dealer applications.",
        ],
    },

    "shooting-club-licence": {
        "summary": [
            "Section 12 of the Firearms Act says every shooting club in Barbados must hold a current licence. This is Form D.",
            "The licence is held by the club, not by individual members. The secretary or chairperson usually applies on the club’s behalf.",
            "The application needs the names of every member who will use firearms at the club, every officer, every range location and the types of firearms used. The Police will inspect the club’s range and safety plan before issuing the licence.",
            "Once issued, the licence covers the club’s activities for the year. You will need to renew before it expires and re-confirm any changes to members, officers or ranges.",
        ],
        "assumptions": [
            "‘10 to 14 weeks’ processing time is an estimate.",
            "Document list (constitution, member list with firearm licences, range safety plan and inspection report) is inferred from common shooting-club regulation.",
        ],
    },

    # ================================================================ #
    # SAFETY AND PUBLIC EVENTS
    # ================================================================ #
    "march-or-motorcade-permit": {
        "summary": [
            "If you want to hold a march, walk, run or motorcade on public roads, you need permission from The Royal Barbados Police Force. The Police review the planned route and manage traffic on the day.",
            "The form asks for the date, the times, the route, and the expected number of participants and vehicles. You also need to name the marshals or organisers and say what the event is for.",
            "Apply as far ahead as you can – at least four weeks. Late applications make it harder for the Police to plan and may be refused. The Police will let you know if they need to change the route, the times or the number of marshals.",
            "If anything changes after you have applied – for example, the route or the start time – tell the Police Headquarters straight away. A new approval may be needed.",
        ],
        "assumptions": [
            "‘At least 4 weeks’ lead time is general practice. The form does not state a lead time.",
            "‘There is no application fee’ is inferred from the form.",
            "Document list (route map, letter of support) is inferred from common practice.",
        ],
    },

    "police-accident-report": {
        "summary": [
            "If you were involved in a road traffic accident in Barbados, you can ask for a copy of the police report. Insurance companies almost always need one before they will settle a claim.",
            "The form asks for the date, time and place of the accident, the registration numbers of the vehicles involved, and what you need the report for. Anyone with a legitimate interest – the driver, the owner, the named insured, an insurance company or an attorney – can apply.",
            "The fee is $50 BBD. Pay it at the Barbados Revenue Authority and bring the receipt with you when you submit the form.",
            "Reports can take a few weeks to prepare, especially for serious accidents that are still being investigated. Plan around that timeline if you have a deadline from your insurer.",
        ],
        "assumptions": [
            "The $50 BBD fee is from the form. ‘Pay it at the Barbados Revenue Authority’ is inferred from how Police fees are normally collected.",
            "‘Reports are usually ready within 4 to 6 weeks’ is an estimate.",
            "Document list (photo ID, proof of relationship, receipt) is inferred from common practice.",
        ],
    },

    "loud-music-permit": {
        "summary": [
            "If you are planning an event with loud music – for example, a fete, a wedding reception or a religious event – you must apply to The Royal Barbados Police Force for a permit.",
            "The form asks for the date, the start and end times, the address, the type of event and how many people you expect. You also need to say what you have done to limit the noise reaching neighbours.",
            "Apply at least two weeks before the event. If the event runs past midnight, you will need to give more detail about how you will manage noise and when the music will end.",
            "You will need permission from the property owner if you do not own the venue yourself.",
        ],
        "assumptions": [
            "‘At least 2 weeks’ lead time is general practice. The form does not state a lead time.",
            "‘Fees may apply’ is hedged because the form does not state a fee.",
            "‘A decision usually takes 5 to 10 working days’ is an estimate.",
        ],
    },
}
