"""Profession content for the /p/ city landing pages (use cases, FAQs, per-page leads)."""
from __future__ import annotations

PROS = {
    "plumber": {
        "sing": "Plumber",
        "plural": "plumbers",
        "job": "licensed plumber",
        "items": ["the van door", "the invoice footer"],
        "scenarios": [
            ("Emergency call-backs", "A homeowner scans the code on the van or the invoice and saves your number before the next leak starts."),
            ("Quote follow-ups", "Leave the code with the estimate so the person who signs off can call you without hunting for the paperwork."),
            ("Building manager referrals", "Property managers pass your details to tenants in one scan instead of typing a phone number."),
            ("Service reminders", "A magnet or sticker with the code keeps your number on the boiler for the next service visit."),
        ],
        "faq": [
            ("What should a plumber put on a vCard QR code?", "Your name, business name, mobile number, email, service area and website. Add the licence number in the job title field if local rules require it."),
            ("Will the code still work if I change my phone number?", "A static code carries the details you entered when you made it. If your number changes, generate a new code and replace the printed copies."),
        ],
    },
    "electrician": {
        "sing": "Electrician",
        "plural": "electricians",
        "job": "licensed electrician",
        "items": ["the van panel", "the job folder"],
        "scenarios": [
            ("Quote and bid follow-ups", "A landlord or builder scans the code on the bid and calls you from the site, not from the office."),
            ("Supplier counter", "Hand the code to the counter staff so the order and your account details reach the right person."),
            ("Job-site handoff", "Give the code to the site manager so the next trade can reach you without a group chat."),
            ("Panel labels", "A small label with the code on the consumer unit puts your number where the next fault appears."),
        ],
        "faq": [
            ("What should an electrician put on a vCard QR code?", "Name, business name, mobile, email, website and the towns you cover. Add your licence or registration number if your area requires it on quotes."),
            ("Can I use the code on a job site?", "Yes. Print it on the job folder or a panel label, then test the scan in the light you will have on site."),
        ],
    },
    "chiropractor": {
        "sing": "Chiropractor",
        "plural": "chiropractors",
        "job": "chiropractor",
        "items": ["the appointment card", "the reception desk sign"],
        "scenarios": [
            ("New patient intake", "A first visit starts with a scan, so the front desk has the right phone number and email on the first try."),
            ("Referral cards", "Other clinics hand your code to patients who ask for a chiropractor nearby."),
            ("Front desk check-in", "A counter card lets a walk-in save the clinic number without reading it aloud."),
            ("Workshop sign-ups", "Posture and back-care talks fill faster when the flyer carries a code instead of a web address."),
        ],
        "faq": [
            ("What should a chiropractor put on a vCard QR code?", "Clinic name, your name and title, phone, email, address and booking link. Keep the fields short so the code stays easy to scan."),
            ("Is patient data stored in the code?", "No. The code holds only the contact details you type in. It does not hold notes, insurance data or appointment history."),
        ],
    },
    "real-estate-agent": {
        "sing": "Real Estate Agent",
        "plural": "real estate agents",
        "job": "real estate agent",
        "items": ["the open-house sign", "the listing flyer"],
        "scenarios": [
            ("Open house sign-in", "Visitors scan the sign and save your details, so follow-up does not depend on a paper sheet."),
            ("Listing flyers and yard signs", "A buyer who drives past at night can still save your number from the sign."),
            ("Lender and title referrals", "Give a code to the loan officer or title rep so clients reach the right desk in one step."),
            ("First-time buyer workshops", "A slide with the code lets the room save your contact before the questions start."),
        ],
        "faq": [
            ("What should a real estate agent put on a vCard QR code?", "Name, brokerage, mobile, email, website and licence state. Add your booking link only if you answer it quickly."),
            ("Can I print one code for every listing?", "Yes, a static code points to your contact details, not to one address, so the same code works on every flyer."),
        ],
    },
    "recruiter": {
        "sing": "Recruiter",
        "plural": "recruiters",
        "job": "technical recruiter",
        "items": ["the booth banner", "the interview pack"],
        "scenarios": [
            ("Career fairs", "A student scans the code at the table and saves your details before the queue moves on."),
            ("Candidate follow-up", "Send the code in the interview pack so a candidate can reach you without a lost email thread."),
            ("Hiring manager intros", "Hand the code to a new manager so your desk line and email land in their phone."),
            ("Conference booths", "A booth banner with a code gets more saves than a stack of cards that runs out by noon."),
        ],
        "faq": [
            ("What should a recruiter put on a vCard QR code?", "Name, agency or company, role focus, phone, email, LinkedIn and your booking link. Skip the postal address."),
            ("Does a vCard QR code work on older phones?", "Most phones from the last several years read QR codes in the camera app. Test one iPhone and one Android phone before an event."),
        ],
    },
    "photographer": {
        "sing": "Photographer",
        "plural": "photographers",
        "job": "photographer",
        "items": ["the shoot-day card", "the studio door"],
        "scenarios": [
            ("Shoot-day handoff", "A client scans the card and saves the studio number for the day of the session."),
            ("Model and crew calls", "Crew get the address, phone and email in one scan instead of a long message."),
            ("Gallery delivery notes", "The delivery email carries a code so the client can call about retouching or prints."),
            ("Vendor referrals", "Planners and stylists share your code with clients who ask for a photographer."),
        ],
        "faq": [
            ("What should a photographer put on a vCard QR code?", "Name, studio name, phone, email, website and Instagram. Add the booking link if you take enquiries online."),
            ("Should the code link to my portfolio?", "A vCard code saves contact details. If you want a portfolio link, add your website URL in the website field."),
        ],
    },
    "personal-trainer": {
        "sing": "Personal Trainer",
        "plural": "personal trainers",
        "job": "certified personal trainer",
        "items": ["the gym bag tag", "the session card"],
        "scenarios": [
            ("Gym-floor intros", "A quick scan at the rack saves your number before the next set starts."),
            ("Class sign-ups", "A poster by the studio door lets a member save your details and ask about times."),
            ("Package renewals", "Send the code with the renewal message so the client can reach you without a search."),
            ("Partner studios", "Other studios hand your code to members who want one-to-one coaching."),
        ],
        "faq": [
            ("What should a personal trainer put on a vCard QR code?", "Name, phone, email, certification, gym or studio and a booking link. Keep the title field short."),
            ("Can I use one code for several gyms?", "Yes, as long as your contact details stay the same. Add the studio name in the organisation field."),
        ],
    },
    "yoga-instructor": {
        "sing": "Yoga Instructor",
        "plural": "yoga instructors",
        "job": "yoga instructor",
        "items": ["the studio schedule card", "the mat bag"],
        "scenarios": [
            ("Studio schedule cards", "Students scan at the desk and save the teacher they want to follow."),
            ("Workshop flyers", "A flyer by the changing room turns interest into a saved contact."),
            ("Class cover", "When you cover a class, the code gives students your details before you leave."),
            ("Retreat and training info", "A code on the info sheet saves the question of where to send an email."),
        ],
        "faq": [
            ("What should a yoga instructor put on a vCard QR code?", "Name, phone, email, the studios you teach at and your booking or schedule link. Add certifications in the title field."),
            ("Will the code work on a printed flyer?", "Yes, if you print it at a good size with a white border. Test the flyer at arm's length before the print run."),
        ],
    },
    "wedding-planner": {
        "sing": "Wedding Planner",
        "plural": "wedding planners",
        "job": "wedding planner",
        "items": ["the planning folder", "the sample board"],
        "scenarios": [
            ("Bridal expos", "A couple scans the booth card and saves your details between appointments."),
            ("Vendor referrals", "Photographers and florists pass your code to couples who need a planner."),
            ("Venue walk-throughs", "Venue staff save your number on the day of the site visit."),
            ("Thank-you notes", "A card with the code keeps the door open for reviews and referrals."),
        ],
        "faq": [
            ("What should a wedding planner put on a vCard QR code?", "Business name, your name, phone, email, website and service area. Add Instagram only if you keep it current."),
            ("Should I use a photo in the code?", "A plain code scans best. Add a small logo only if the code stays black on white and you test it before printing."),
        ],
    },
    "event-planner": {
        "sing": "Event Planner",
        "plural": "event planners",
        "job": "event planner",
        "items": ["the badge", "the vendor list"],
        "scenarios": [
            ("Badges and check-in", "A code on the badge lets a guest save the organiser's details in one scan."),
            ("Sponsor decks", "A slide with the code gives sponsors a direct line before the follow-up email lands."),
            ("Venue walk-throughs", "The venue manager saves your contact without a paper file."),
            ("Vendor lists", "A printed vendor sheet with your code keeps every question on one contact."),
        ],
        "faq": [
            ("What should an event planner put on a vCard QR code?", "Name, company, phone, email and website. Add the event name in the title field for a single event."),
            ("Can I put the code on a badge?", "Yes. Print it at least 2 cm wide and test at the distance a guest will hold the phone."),
        ],
    },
    "hair-stylist": {
        "sing": "Hair Stylist",
        "plural": "hair stylists",
        "job": "hair stylist",
        "items": ["the mirror card", "the station tag"],
        "scenarios": [
            ("Salon chair cards", "A client scans the card at the station and saves your number for rebooking."),
            ("Colour consultations", "The code gives the client a direct line for after-care questions."),
            ("Rebooking reminders", "A card in the bag means the next appointment is one scan away."),
            ("Product notes", "Link your contact so clients ask about the product instead of guessing online."),
        ],
        "faq": [
            ("What should a hair stylist put on a vCard QR code?", "Name, salon, phone, email, Instagram and a booking link. Add your specialities in the title field."),
            ("What if I move salons?", "Make a new code with the new salon name and swap the cards at your station. Old cards keep the old details."),
        ],
    },
    "makeup-artist": {
        "sing": "Makeup Artist",
        "plural": "makeup artists",
        "job": "makeup artist",
        "items": ["the kit case", "the bridal card"],
        "scenarios": [
            ("Bridal trials", "The bride scans the card and saves your details before the trial ends."),
            ("Shoot days", "A photographer or stylist saves your number on set in one scan."),
            ("Class bookings", "A code on the class flyer takes the booking question out of the comments."),
            ("Kit cards", "A card in the kit case gives the client a direct line for the wedding day."),
        ],
        "faq": [
            ("What should a makeup artist put on a vCard QR code?", "Name, phone, email, Instagram and a booking link. Add your service area in the address field."),
            ("Can the code hold my price list?", "A vCard holds contact details only. Put the price list on your website and add that link in the website field."),
        ],
    },
    "interior-designer": {
        "sing": "Interior Designer",
        "plural": "interior designers",
        "job": "interior designer",
        "items": ["the sample folder", "the project binder"],
        "scenarios": [
            ("Showroom visits", "A showroom contact scans the code and reaches you without a business card."),
            ("Contractor intros", "Builders and trades save your details before the site meeting ends."),
            ("Mood-board handoffs", "The client gets a direct line for changes and questions."),
            ("Home tours", "A code on the project sheet keeps every supplier on the same contact."),
        ],
        "faq": [
            ("What should an interior designer put on a vCard QR code?", "Name, studio, phone, email, website and portfolio link. Add your service area in the address field."),
            ("Will the code work on a fabric sample card?", "Yes, if you print it on a flat, light area. Avoid printing on textured or dark material."),
        ],
    },
    "landscaper": {
        "sing": "Landscaper",
        "plural": "landscapers",
        "job": "landscape contractor",
        "items": ["the truck door", "the estimate sheet"],
        "scenarios": [
            ("Estimate follow-ups", "The homeowner scans the estimate and calls you when the budget is agreed."),
            ("HOA proposals", "Board members save your details before the next meeting."),
            ("Neighbour referrals", "A yard sign with the code lets a neighbour save your number from the street."),
            ("Seasonal renewals", "A card with the code puts the spring clean-up one scan away."),
        ],
        "faq": [
            ("What should a landscaper put on a vCard QR code?", "Name, business name, mobile, email and the areas you cover. Add your licence number if your state asks for it."),
            ("Can I put the code on a truck?", "Yes. Print it large, keep a white border and test it from a few metres away."),
        ],
    },
    "insurance-agent": {
        "sing": "Insurance Agent",
        "plural": "insurance agents",
        "job": "insurance agent",
        "items": ["the quote sheet", "the renewal letter"],
        "scenarios": [
            ("Quote follow-ups", "A client scans the quote and calls about cover without a phone tree."),
            ("Policy renewals", "The renewal letter carries a code so the client reaches you, not a call centre."),
            ("Referral cards", "Clients pass the code to a friend who needs a quote."),
            ("Community events", "A table card gets more saves than a sign-up sheet."),
        ],
        "faq": [
            ("What should an insurance agent put on a vCard QR code?", "Name, agency, phone, email, website and licence number. Keep personal details out of the code."),
            ("Is it safe to share a vCard QR code?", "Yes. The code holds only what you type in, and our generator builds it in your browser."),
        ],
    },
    "financial-advisor": {
        "sing": "Financial Advisor",
        "plural": "financial advisors",
        "job": "financial advisor",
        "items": ["the seminar handout", "the review folder"],
        "scenarios": [
            ("Seminar sign-ups", "A slide with the code lets the room save your details at the end of the talk."),
            ("Review meetings", "Clients save your direct line before the annual review."),
            ("Referral intros", "A client shares the code with a friend who asked for a name."),
            ("Document handoff", "The disclosure pack carries a code so questions reach you first."),
        ],
        "faq": [
            ("What should a financial advisor put on a vCard QR code?", "Name, firm, phone, email and website. Add your role in the title field and keep the code free of account details."),
            ("Does the code need compliance approval?", "Ask your firm. The code only carries contact details, but some firms review every client-facing asset."),
        ],
    },
    "psychologist": {
        "sing": "Psychologist",
        "plural": "psychologists",
        "job": "licensed psychologist",
        "items": ["the intake folder", "the waiting-room card"],
        "scenarios": [
            ("Intake steps", "A new client scans the card and saves your details before the first session."),
            ("Referral network", "Doctors and schools pass your code to people who ask for a psychologist."),
            ("Workshop flyers", "A talk on stress or sleep fills faster with a code on the flyer."),
            ("Telehealth links", "Add your meeting link in the website field so the client finds it in one place."),
        ],
        "faq": [
            ("What should a psychologist put on a vCard QR code?", "Name, practice name, phone, email and website. Do not include client data or session notes."),
            ("Can I share the code publicly?", "Yes, if it holds only your professional contact details. Keep a separate private line for clients if you need one."),
        ],
    },
    "independent-consultant": {
        "sing": "Independent Consultant",
        "plural": "independent consultants",
        "job": "independent consultant",
        "items": ["the proposal cover", "the conference badge"],
        "scenarios": [
            ("Discovery calls", "A prospect scans the code and saves your details before the call ends."),
            ("Proposals", "The cover page carries a code so the client reaches you, not a shared inbox."),
            ("Conference booths", "A booth card replaces the stack of cards you would otherwise carry."),
            ("Subcontractor network", "Partners save your details without another email thread."),
        ],
        "faq": [
            ("What should an independent consultant put on a vCard QR code?", "Name, phone, email, website and LinkedIn. Add your focus area in the title field."),
            ("Should I use a dynamic code?", "Use a static code for a printed card. A dynamic code helps when the destination link may change."),
        ],
    },
    "graphic-designer": {
        "sing": "Graphic Designer",
        "plural": "graphic designers",
        "job": "graphic designer",
        "items": ["the proof pack", "the studio door card"],
        "scenarios": [
            ("Portfolio handoff", "A prospect scans the card and saves your details with your portfolio link."),
            ("Print proofs", "The proof pack carries a code so the client can call about changes."),
            ("Client onboarding", "New clients save your details on day one."),
            ("Creative meetups", "A code on the studio card gets more replies than a handle read aloud."),
        ],
        "faq": [
            ("What should a graphic designer put on a vCard QR code?", "Name, phone, email, website and portfolio link. Add your specialities in the title field."),
            ("Can I style the code?", "Keep it black on white for the print file. Colour versions can fail on some scanners."),
        ],
    },
    "sales-representative": {
        "sing": "Sales Representative",
        "plural": "sales representatives",
        "job": "sales representative",
        "items": ["the trade-show badge", "the quote sheet"],
        "scenarios": [
            ("Trade-show booths", "A visitor scans the booth card and saves your details before the next stand."),
            ("Demo follow-ups", "The demo handout carries a code so the buyer calls the right rep."),
            ("Distributor intros", "Partners save your contact without typing a number from the deck."),
            ("Price-sheet handoff", "The quote sheet holds a code that reaches you, not the general line."),
        ],
        "faq": [
            ("What should a sales representative put on a vCard QR code?", "Name, company, phone, email and website. Add your region in the address field."),
            ("Can I track how many people scanned it?", "Not with a static code. Use a dynamic code when you need scan counts."),
        ],
    },
}

# One or two unique sentences per page, appended to the shared city note.
LEADS = {
    "chiropractor-los-angeles": "A Los Angeles chiropractor often meets a new patient at the front desk, at a wellness fair or through a referral from another clinic. The first scan sets the tone for the whole course of care.",
    "electrician-houston": "Houston electricians quote across a wide service area, from Downtown high-rises to homes in the Heights. A code on the bid saves the callback that a missing number would cost.",
    "event-planner-las-vegas": "Las Vegas event planners work with hotel staff, sponsors and vendors who change with every booking. A code keeps your details attached to the event, not to a lost badge.",
    "event-planner-new-york": "A New York event planner meets venue managers on site and sponsors over coffee. A code on the deck and the badge keeps both conversations moving.",
    "financial-advisor-new-york": "New York financial advisors get introduced over lunch and at firm events. A code that saves your direct line keeps the follow-up out of a general inbox.",
    "graphic-designer-san-francisco": "San Francisco designers pitch in studios, at demo days and over coffee in the Mission. A card with a code is a portfolio handoff and a contact in one.",
    "hair-stylist-new-york": "A New York stylist builds a book one chair at a time. A code at the station turns a good appointment into a returning client with your number saved.",
    "independent-consultant-washington-dc": "Washington DC consultants meet clients at associations, briefings and Dupont Circle cafes. A code keeps the introduction short and the follow-up easy.",
    "insurance-agent-dallas": "Dallas insurance agents win on the second call, when the client finds your number fast. A code on the quote does that work for you.",
    "interior-designer-new-york": "A New York interior designer works with showrooms, contractors and clients in three boroughs. A code keeps one contact in every hand.",
    "landscaper-phoenix": "Phoenix landscapers quote in heat and often from a truck. A code on the estimate and the truck door keeps the homeowner one scan from a call.",
    "makeup-artist-los-angeles": "A Los Angeles makeup artist books through brides, photographers and studios. A code on the kit case keeps every one of them on the same contact.",
    "personal-trainer-los-angeles": "A Los Angeles trainer meets most clients on the gym floor, not at a desk. A code saves the introduction before the next set begins.",
    "personal-trainer-miami": "Miami trainers often coach in condo gyms and on the beach. A code you can show on a phone works where a card would blow away.",
    "photographer-los-angeles": "Los Angeles photographers work on sets that change every day. A code on the call sheet keeps the client, the stylist and the crew on one number.",
    "photographer-new-york": "A New York photographer meets clients in studios and at gallery openings. A code gives them a direct line and a portfolio link in one scan.",
    "plumber-chicago": "Chicago plumbers get called at the worst moment, often by someone who found the number in a hurry. A code on the van makes that call a single scan.",
    "psychologist-new-york": "A New York psychologist often gets referrals from doctors, schools and other therapists. A code makes that handoff simple and keeps client data out of it.",
    "real-estate-agent-chicago": "Chicago agents run open houses in the Loop and on the North Side. A code on the sign turns a walk-in into a contact you can follow up.",
    "real-estate-agent-houston": "Houston agents show homes across a wide map, from the Heights to Sugar Land. A code on the sign lets a buyer save your details from the driveway.",
    "real-estate-agent-los-angeles": "A Los Angeles agent may show three homes in three neighbourhoods in one afternoon. One code on every sign keeps the same contact in every hand.",
    "real-estate-agent-miami": "Miami property moves fast and often across languages. A code with your details saves the spelling of every name and the right phone number.",
    "real-estate-agent-new-york": "New York agents meet buyers in lobbies and at open houses with no time to spare. A code on the listing sheet saves the follow-up.",
    "recruiter-austin": "Austin recruiters meet candidates at conference weeks and coffee shops. A code gets your details into their phone before the next panel starts.",
    "recruiter-new-york": "A New York recruiter speaks to dozens of people a week. A code that saves your desk line and email cuts the lost follow-up.",
    "recruiter-san-francisco": "San Francisco recruiters work at demo days and hiring events. A code on the booth banner keeps the conversation going after the room empties.",
    "sales-representative-los-angeles": "Los Angeles sales reps work trade shows, studio meetings and client lunches. A code on the badge saves the details that a card would lose.",
    "sales-representative-new-york": "A New York sales rep may meet ten buyers in a day. A code gives each one the same correct number and email.",
    "wedding-planner-los-angeles": "Los Angeles wedding planners meet couples at expos and venue tours. A code on the sample board keeps your details after the appointment.",
    "yoga-instructor-austin": "Austin yoga teachers build a following across several studios. A code on the schedule card lets a student follow you to the next class.",
}

# Title text used in the first step, per profession.
JOB_TITLE = {slug: data["job"] for slug, data in PROS.items()}
