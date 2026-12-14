"""Content data for the /p/ city landing pages (cities, professions, per-page leads)."""
from __future__ import annotations

CITIES = {
    "los-angeles": {
        "name": "Los Angeles",
        "short": "LA",
        "areas": [
            ("Downtown LA", "trade shows at the Los Angeles Convention Center and meetings around Figueroa Street"),
            ("Santa Monica", "pitch meetings and coffee chats near the Third Street Promenade"),
            ("Culver City", "studio days and production offices around the Hayden Tract"),
            ("Silver Lake", "small business pop-ups and casual meetups along Sunset Boulevard"),
            ("Pasadena", "chamber events and client visits around Old Pasadena"),
        ],
        "note": "Los Angeles runs on short meetings and long drives, so a scan that saves your details in one step beats a paper card left on a table.",
    },
    "new-york": {
        "name": "New York",
        "short": "NYC",
        "areas": [
            ("Midtown Manhattan", "client meetings near Grand Central and Bryant Park"),
            ("SoHo", "showroom visits and design walk-throughs"),
            ("Brooklyn", "studio meetings in Williamsburg and DUMBO"),
            ("Lower Manhattan", "conference days around the Financial District"),
            ("the Javits Center", "trade shows and expo booths on the West Side"),
        ],
        "note": "In New York people meet in a lobby for ten minutes and then rush to the next stop, so a code already on your phone is faster than finding a card.",
    },
    "chicago": {
        "name": "Chicago",
        "short": "Chicago",
        "areas": [
            ("the Loop", "office meetings near State and Madison"),
            ("River North", "showrooms, restaurants and gallery openings"),
            ("the West Loop", "client lunches around Randolph Street"),
            ("Wicker Park", "small studios and creative meetups"),
            ("McCormick Place", "trade shows and association events"),
        ],
        "note": "Chicago winters make paper cards awkward, because gloves and cold fingers slow every handshake. A code on a phone screen works at any temperature.",
    },
    "houston": {
        "name": "Houston",
        "short": "Houston",
        "areas": [
            ("Downtown Houston", "meetings near Discovery Green"),
            ("Montrose", "cafes and small studios"),
            ("the Heights", "residential client visits and home walk-throughs"),
            ("Uptown and the Galleria", "corporate offices and hotel meeting rooms"),
            ("the George R. Brown Convention Center", "trade shows and expos"),
        ],
        "note": "Houston spreads across a wide map, so the first meeting often decides the deal. Leave a code that saves your details without a second visit.",
    },
    "miami": {
        "name": "Miami",
        "short": "Miami",
        "areas": [
            ("Brickell", "finance, property and law offices"),
            ("Wynwood", "studios, galleries and creative events"),
            ("South Beach", "hospitality meetings and client dinners"),
            ("Coral Gables", "professional offices and chamber events"),
            ("the Miami Beach Convention Center", "expos and trade shows"),
        ],
        "note": "Many Miami meetings switch between English and Spanish, so a saved contact keeps the spelling of every name exact.",
    },
    "san-francisco": {
        "name": "San Francisco",
        "short": "SF",
        "areas": [
            ("SoMa", "startup offices and demo days"),
            ("the Financial District", "client meetings near Montgomery Street"),
            ("the Mission District", "cafes and small studios"),
            ("Union Square", "hotel meetings and retail pitches"),
            ("Moscone Center", "conferences and product launches"),
        ],
        "note": "San Francisco meetings often start with a shared slide and end with a phone held up for a scan, so keep the code readable on a screen as well as on paper.",
    },
    "austin": {
        "name": "Austin",
        "short": "Austin",
        "areas": [
            ("Downtown Austin", "meetings near Congress Avenue"),
            ("South Congress", "shops, studios and coffee meetings"),
            ("East Austin", "creative studios and pop-ups"),
            ("the Domain", "corporate offices and client visits"),
            ("the Austin Convention Center", "conference weeks and expos"),
        ],
        "note": "Austin hosts conference weeks that fill every cafe, so a code you can show on a phone keeps the introduction moving when there is no table free.",
    },
    "phoenix": {
        "name": "Phoenix",
        "short": "Phoenix",
        "areas": [
            ("Downtown Phoenix", "offices near Roosevelt Row"),
            ("Scottsdale", "client meetings and showrooms"),
            ("Tempe", "campus-area studios and cafes"),
            ("the Camelback Corridor", "professional offices and clinics"),
            ("the Phoenix Convention Center", "expos and trade shows"),
        ],
        "note": "In Phoenix summer heat nobody wants to stand in a car park and write on a card, so a fast scan keeps the meeting short.",
    },
    "dallas": {
        "name": "Dallas",
        "short": "Dallas",
        "areas": [
            ("Uptown Dallas", "office towers and client lunches"),
            ("Deep Ellum", "studios, venues and creative meetups"),
            ("Downtown Dallas", "meetings around the Arts District"),
            ("Bishop Arts", "small shops and cafes"),
            ("the Kay Bailey Hutchison Convention Center", "trade shows and conventions"),
        ],
        "note": "Dallas business runs on introductions, so the easier your details are to save, the more likely the second call happens.",
    },
    "las-vegas": {
        "name": "Las Vegas",
        "short": "Vegas",
        "areas": [
            ("the Strip", "conference floors and hotel meeting rooms"),
            ("Downtown and Fremont East", "small venues and meetups"),
            ("Summerlin", "client visits and offices"),
            ("Henderson", "suburban meetings and home visits"),
            ("the Las Vegas Convention Center", "expos and trade shows"),
        ],
        "note": "Las Vegas events move fast and badges get lost, so a code on the phone you already carry keeps your details within reach.",
    },
    "washington-dc": {
        "name": "Washington DC",
        "short": "DC",
        "areas": [
            ("Dupont Circle", "cafes, nonprofits and independent consultants"),
            ("Capitol Hill", "policy meetings and staff offices"),
            ("Georgetown", "client dinners and small firms"),
            ("Penn Quarter", "offices near the convention center"),
            ("the Walter E. Washington Convention Center", "conferences and briefings"),
        ],
        "note": "Security lines and badge checks slow every DC meeting, so keep the contact handoff to a single scan.",
    },
}
