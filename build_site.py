#!/usr/bin/env python3
"""Generates the full multi-page Step Away Lodging static site."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

PHONE_DISPLAY = "541-921-8885"
PHONE_TEL = "5419218885"
EMAIL = "stay@stepawaylodging.com"

# ---------------------------------------------------------------- data ----

PROPERTIES = [
    dict(slug="americana", name="Americana", area="Bella Beach",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2020/12/americana-1.jpg",
         meta="Bella Beach | Pet-Friendly | Hot Tub | Bikes Included",
         desc="Four stories of spacious, thoughtfully designed living just steps from the Oregon Coast. Can combine with the adjoining Paris Suite to sleep up to 12.",
         sleeps=10, beds="4 + loft", baths="2.5", pets=True, price="$250/night", excluded=False),
    dict(slug="paris-suite", name="Americana's Paris Suite", area="Bella Beach",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2020/12/americanas-paris-suite-1.jpg",
         meta="Bella Beach | Last-Minute/Off-Season | Fireplace | Pet-Friendly",
         desc="A quaint suite with kitchenette, king bed, and a cozy fireplace — a great last-minute getaway for two, or combine with Americana next door.",
         sleeps=2, beds="Studio", baths="1", pets=True, price="$99/night", excluded=True),
    dict(slug="barefoot-bungalow", name="Barefoot Bungalow", area="Bella Beach",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2026/05/001-4-1024x685.jpg",
         meta="Bella Beach | Pet-Friendly | Hot Tub",
         desc="An open floor plan with a large covered front porch and a private back deck with hot tub. Can combine with the adjoining Carriage House to sleep up to 10.",
         sleeps=8, beds="3", baths="2.5", pets=True, price="$200/night", excluded=True,
         extended="$4,800/month (October – February)"),
    dict(slug="carriage-house", name="Barefoot Bungalow's Carriage House", area="Bella Beach",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2026/05/035-1024x682.jpg",
         meta="Bella Beach | Last-Minute/Off-Season | Pet-Friendly",
         desc="A cozy, warm carriage house with a private hot tub — the perfect off-season getaway for two.",
         sleeps=2, beds="Studio", baths="1", pets=True, price="$89/night", excluded=True),
    dict(slug="beach-bungalow", name="Beach Bungalow ... By The Sea", area="Bella Beach",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2026/06/004-3-1024x684.jpg",
         meta="Bella Beach | Pet-Friendly | Fire Pit",
         desc="A one-level, two-bedroom Nantucket-style cottage tucked a few homes back from the Pacific, with a large deck and fire pit.",
         sleeps=4, beds="2", baths="2", pets=True, price="$175/night", excluded=False,
         extended="$4,200/month (October – February)"),
    dict(slug="ebb-and-flow", name="Ebb & Flow", area="Lincoln City",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2026/06/039-2-1024x683.jpg",
         meta="Lincoln City | Waterfront | Pet-Friendly | Hot Tub",
         desc="Clean, elegant, and romantic — a waterfront cottage with a large deck, hot tub, fireplace, crab traps, bikes, and a fire pit.",
         sleeps=10, beds="3", baths="2", pets=True, price="$250/night", excluded=False),
    dict(slug="sea-glass-cottage", name="Sea Glass Cottage", area="Lincoln City",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2023/08/1-1.jpg",
         meta="Lincoln City | Waterfront | Extended Stay Only",
         desc="A waterfront studio cottage just steps to the sandy shoreline of Siletz Bay. 30-day minimum stay, available year-round.",
         sleeps=2, beds="Studio", baths="1", pets=True, price="$2,500/month", excluded=True,
         extended="$2,500/month (30-day minimum, year-round)"),
    dict(slug="ocean-peak-ridge", name="Ocean Peak Ridge", area="Olivia Beach, Lincoln City",
         img="https://www.bellabeachrentals.com/wp-content/uploads/2026/04/28869003_2kx-1024x768.jpg",
         meta="Olivia Beach | Ocean Views | Hot Tub",
         desc="Three floors of luxurious coastal living with west and southwest ocean views — built for families and friends.",
         sleeps=10, beds="3", baths="3.5", pets=False, price="$199/night", excluded=False),
]

# --------------------------------------------------------------- header ---

def nav():
    return """
    <nav>
      <ul>
        <li><a href="vacation-rentals.html">All Homes</a>
          <ul class="dropdown">
            <li><a href="vacation-rentals.html">By Name</a></li>
            <li><a href="by-accommodation.html">By Accommodation</a></li>
            <li><a href="pet-friendly.html">Pet Friendly</a></li>
            <li><a href="pet-free.html">Pet Free</a></li>
            <li><a href="bella-beach-homes.html">Bella Beach</a></li>
            <li><a href="lincoln-city-homes.html">Lincoln City</a></li>
            <li><a href="homes-for-sale.html">Homes For Sale</a></li>
          </ul>
        </li>
        <li><a href="extended-stay.html">Extended Stay</a></li>
        <li><a href="specials.html">Specials</a></li>
        <li><a href="our-location.html">Maps &amp; Recreation</a>
          <ul class="dropdown">
            <li><a href="our-location.html">Our Location</a></li>
            <li><a href="community.html">The Community</a></li>
            <li><a href="recreation.html">Recreation</a></li>
          </ul>
        </li>
        <li><a href="lodging-policies.html">Lodging Policies</a></li>
        <li><a href="list-with-us.html">List With Us</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </nav>
    """

def header():
    return f"""
<div class="topbar">
  <div class="container">
    <span>9am to 9pm daily</span>
    <span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> &nbsp;|&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></span>
  </div>
</div>

<header>
  <div class="container navwrap">
    <a href="index.html" class="logo">Step Away<span>Lodging</span></a>
    {nav()}
    <a href="vacation-rentals.html" class="cta">View Homes</a>
    <button class="menu-toggle" aria-label="Menu">&#9776;</button>
  </div>
</header>
"""

def footer():
    return f"""
<footer>
  <div class="container">
    <div class="footer-grid">
      <div>
        <h4>Step Away Lodging</h4>
        <p style="max-width:320px;opacity:0.85;">Beautifully maintained vacation rental homes on the Oregon Coast. Managed by Maxwell Ward.</p>
        <div class="socials">
          <a href="#" aria-label="Facebook">f</a>
          <a href="#" aria-label="Instagram">i</a>
          <a href="#" aria-label="X">x</a>
        </div>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="vacation-rentals.html">Vacation Rentals</a></li>
          <li><a href="extended-stay.html">Extended Stay</a></li>
          <li><a href="specials.html">Specials</a></li>
          <li><a href="our-location.html">Our Location</a></li>
          <li><a href="lodging-policies.html">Lodging Policies</a></li>
          <li><a href="list-with-us.html">List With Us</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li>Maxwell Ward</li>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>7 Fairway Lane, Suite 1164<br>Gleneden Beach, OR 97388</li>
        </ul>
      </div>
    </div>
    <div class="copyright">
      Step Away Lodging &copy; 2026. All rights reserved.
    </div>
  </div>
</footer>
"""

def page(title, description, body, extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title} | Step Away Lodging</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="style.css">
{extra_head}
</head>
<body>
{header()}
{body}
{footer()}
</body>
</html>
"""

def page_hero(h1, sub):
    return f"""
<section class="page-hero">
  <div class="container">
    <h1>{h1}</h1>
    <p>{sub}</p>
    <div class="quick-call">Are your dates flexible? Have other questions? Call us at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</div>
  </div>
</section>
"""

def property_card(p, note=None):
    price_line = p["price"]
    if note:
        price_line = note
    pet_line = "Pets: Yes" if p["pets"] else "Pets: No"
    return f"""
      <div class="community-card">
        <img src="{p['img']}" alt="{p['name']}">
        <div class="body">
          <div class="meta">{p['meta']}</div>
          <h3><a href="{p['slug']}.html">{p['name']}</a></h3>
          <p>{p['desc']}</p>
          <p style="font-size:13px;color:#777;">Sleeps {p['sleeps']} | Bedrooms: {p['beds']} | Baths: {p['baths']} | {pet_line}</p>
          <div class="price">{price_line}</div>
          <div class="cta-row"><a href="contact.html">Inquire &rarr;</a></div>
        </div>
      </div>"""

def property_grid(props, note_fn=None):
    cards = "".join(property_card(p, note_fn(p) if note_fn else None) for p in props)
    return f"""
<section class="communities">
  <div class="container">
    <div class="grid">{cards}
    </div>
  </div>
</section>
"""

# ------------------------------------------------------------- writer -----

def write(name, html):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)

# ---- vacation-rentals.html -------------------------------------------------
body = page_hero("All Vacation Homes", "Clean, well-kept Oregon Coast vacation rentals — browse our full collection below.")
body += property_grid(PROPERTIES)
write("vacation-rentals.html", page(
    "All Vacation Homes",
    "Browse the full collection of Step Away Lodging vacation rental homes on the Oregon Coast.",
    body))

# ---- by-accommodation.html --------------------------------------------------
groups = {}
for p in PROPERTIES:
    groups.setdefault(p["sleeps"], []).append(p)
body = page_hero("Homes By Accommodation", "Find the right size home for your group, from cozy studios to homes that sleep 10.")
body += '<section class="page-content"><div class="container">'
for size in sorted(groups.keys()):
    body += f"<h2>Sleeps {size}</h2>"
    body += property_grid(groups[size])
body += "</div></section>"
write("by-accommodation.html", page(
    "Homes By Accommodation",
    "Browse Step Away Lodging vacation rentals grouped by how many guests they sleep.",
    body))

# ---- pet-friendly.html -------------------------------------------------
pet_friendly = [p for p in PROPERTIES if p["pets"]]
body = page_hero("Pet Friendly Homes", "Bring the whole family — furry members included. Pet-friendly homes allow a maximum of one dog, 50 lb. weight limit.")
body += property_grid(pet_friendly)
write("pet-friendly.html", page(
    "Pet Friendly Vacation Rentals",
    "Pet-friendly Oregon Coast vacation rentals from Step Away Lodging.",
    body))

# ---- pet-free.html -------------------------------------------------
pet_free = [p for p in PROPERTIES if not p["pets"]]
body = page_hero("Pet Free Homes", "Traveling without pets? These homes are kept pet-free.")
body += property_grid(pet_free)
body += """
<section class="page-content"><div class="container">
<p>Looking for more pet-free options? Give us a call at <a href="tel:%s">%s</a> and we'll help you find the right fit.</p>
</div></section>
""" % (PHONE_TEL, PHONE_DISPLAY)
write("pet-free.html", page(
    "Pet Free Vacation Rentals",
    "Pet-free Oregon Coast vacation rentals from Step Away Lodging.",
    body))

# ---- bella-beach-homes.html -------------------------------------------------
bella_beach = [p for p in PROPERTIES if p["area"] == "Bella Beach"]
body = page_hero("Bella Beach Homes", "New England-style beach cottages in the Bella Beach community, just south of Lincoln City on the Central Oregon Coast.")
body += property_grid(bella_beach)
write("bella-beach-homes.html", page(
    "Bella Beach Vacation Homes",
    "Vacation rentals located in the Bella Beach community on the Oregon Coast.",
    body))

# ---- lincoln-city-homes.html -------------------------------------------------
lincoln_city = [p for p in PROPERTIES if p["area"] != "Bella Beach"]
body = page_hero("Lincoln City Homes", "Waterfront cottages on Siletz Bay and ocean-view homes in the Olivia Beach community.")
body += property_grid(lincoln_city)
write("lincoln-city-homes.html", page(
    "Lincoln City Vacation Homes",
    "Vacation rentals located in Lincoln City and the Olivia Beach community on the Oregon Coast.",
    body))

# ---- extended-stay.html -------------------------------------------------
extended = [p for p in PROPERTIES if "extended" in p]
body = page_hero("Extended Stay Rentals", "Vacation homes available for 30-90+ day stays. No lodging tax applies for stays of 30 days or longer.")
body += property_grid(extended, note_fn=lambda p: p["extended"])
write("extended-stay.html", page(
    "Extended Stay Rentals",
    "Extended stay vacation rentals (30-90+ days) on the Oregon Coast from Step Away Lodging.",
    body))

# ---- specials.html -------------------------------------------------
body = page_hero("Seasonal Specials", "Current deals and seasonal savings on select Step Away Lodging homes.")
body += f"""
<section class="page-content"><div class="container">

  <h2>Gift Certificates</h2>
  <p>Looking for the perfect gift for a family member or friend? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and we'll email a personalized gift certificate the same day.</p>

  <h2>10% Off Last-Minute Reservations</h2>
  <p>Book a cottage within 72 hours of arrival and receive 10% off the nightly rate. Please call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> before booking to apply this discount. Blackout dates and restrictions apply.</p>

  <h2>Spring &amp; Fall Special</h2>
  <p><strong>Book three nights, get the fourth free.</strong> Valid for stays between April 13 &ndash; May 6 (Spring) and October 12 &ndash; November 19 (Fall). Call ahead to apply the discount; blackout dates apply.</p>

  <h2>Winter Special</h2>
  <p><strong>Book two nights, get the third free.</strong> Valid for stays between December 1 &ndash; February 6 (excluding the December 18 &ndash; January 3 holiday period). Call ahead to apply the discount; blackout dates apply.</p>

  <h2>10% Off Midweek Stays</h2>
  <p>Stay Monday, Tuesday, or Wednesday during the off-season and save 10% on the nightly rate. Call ahead to apply the discount; blackout dates apply.</p>

  <div class="callout">
    <p style="margin-bottom:0;">Blackout dates and restrictions apply to major holidays, spring break, and summer season (June onward). Americana's Paris Suite, Barefoot Bungalow, Barefoot Bungalow's Carriage House, and Sea Glass Cottage are excluded from all specials. Specials apply to new reservations only — please call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> prior to booking to confirm eligibility.</p>
  </div>

</div></section>
"""
write("specials.html", page(
    "Seasonal Rental Specials",
    "Seasonal specials and discounts on Step Away Lodging vacation rentals.",
    body))

# ---- our-location.html -------------------------------------------------
body = page_hero("Our Location", "Bella Beach sits just south of Lincoln City on the Central Oregon Coast, with additional homes in Lincoln City itself.")
body += f"""
<section class="page-content"><div class="container">
  <h2>Getting Here</h2>
  <p>Our Bella Beach community homes are located about 5 miles south of Lincoln City on Highway 101, just past the Salishan area. Watch for Oceanview St on the west side of the highway — that's the entrance to the Bella Beach community. We also offer homes directly in Lincoln City, along Siletz Bay and in the Olivia Beach neighborhood.</p>

  <h3>From Portland &amp; Salem</h3>
  <ul>
    <li>Take I-5 S toward Salem, exit at Salem Parkway, and follow signs for Ocean Beaches (OR-22).</li>
    <li>Stay on OR-22 approximately 20 miles to OR-18, then continue to Lincoln City.</li>
    <li>Take OR-18 W to US-101 S.</li>
    <li>For Bella Beach, continue about 5 miles south of Lincoln City; for Lincoln City homes, follow the specific directions on your reservation confirmation.</li>
  </ul>

  <h3>From the South</h3>
  <ul>
    <li>Take US-101 N through Depoe Bay.</li>
    <li>Watch for Oceanview St on the west side of the highway, roughly halfway between Depoe Bay and Lincoln City.</li>
    <li>Continue north about 100 yards past Oceanview St, make a U-turn, then turn onto Oceanview St to enter the Bella Beach community.</li>
  </ul>

  <p>Exact driving directions and gate/lockbox codes are included in your arrival confirmation email once your reservation is paid in full. Questions? Call us at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
</div></section>
"""
write("our-location.html", page(
    "Our Location",
    "Directions to Step Away Lodging's Oregon Coast vacation rental communities.",
    body))

# ---- community.html -------------------------------------------------
body = page_hero("The Community", "New England-style cottages, a central green, and walking trails just steps from the sand.")
body += """
<section class="page-content"><div class="container">
  <h2>Bella Beach</h2>
  <p>Bella Beach is a planned coastal community in Lincoln Beach, just south of Lincoln City on the Central Oregon Coast. New England-style beach cottages with front porches, cedar shake siding, and classic architectural details line the family-friendly streets, giving the neighborhood the feel of a small seaside village. The community centers around a shared green space and walking trails, and guests are just a short walk from a seven-mile stretch of sandy beach — perfect for beachcombing, kite flying, and hunting for agates.</p>

  <h2>Lincoln City &amp; Olivia Beach</h2>
  <p>Alongside our Bella Beach homes, we offer waterfront cottages on Siletz Bay in Lincoln City, great for crabbing, kayaking, and watching local wildlife, plus homes in the Olivia Beach neighborhood with its community green and seasonal pool. Every neighborhood combines coastal charm with easy access to Lincoln City's shops, restaurants, and attractions.</p>

  <h2>Nearby Amenities</h2>
  <ul>
    <li>A children's playground within the community</li>
    <li>A neighborhood pet clean-up station</li>
    <li>Cafe C'est La Vie, a short walk away for coffee and pastries</li>
  </ul>
</div></section>
"""
write("community.html", page(
    "The Community",
    "Learn about the Bella Beach and Lincoln City communities where Step Away Lodging homes are located.",
    body))

# ---- recreation.html -------------------------------------------------
body = page_hero("Recreation", "Everything to do on the Central Oregon Coast, from crabbing and surfing to tide pools and fine dining.")
body += f"""
<section class="page-content"><div class="container">
  <p>Staying with Step Away Lodging puts you close to everything the Central Oregon Coast has to offer, whether you're based in Bella Beach, Olivia Beach, or Lincoln City.</p>

  <h2>The Beach</h2>
  <p>All of our homes are steps or a short stroll from wide, sandy beaches. Walk seven miles of coastline, fly a kite, build sandcastles, or just watch the sunset.</p>

  <h2>Crabbing &amp; Fishing</h2>
  <p>Siletz Bay is a great spot for Dungeness crab, and guided fishing trips run out of Lincoln City, Depoe Bay, and Newport. Some homes include crab traps to get you started.</p>

  <h2>Golfing</h2>
  <p>Nearby courses include Lakeside Golf Course, Salishan Golf Course, and several 9-hole courses within 30 minutes, including Neskowin, Hawk Creek, and Agate Beach in Newport.</p>

  <h2>Surfing</h2>
  <p>Local surf shops rent boards and wetsuits and offer lessons for beginners, with easy beach access near Lincoln City and Depoe Bay.</p>

  <h2>Shopping</h2>
  <p>Lincoln City has factory outlets, antiques, and artisan shops; Depoe Bay offers ocean-view galleries and jewelry; Salishan has boutique shops with coastal decor.</p>

  <h2>Tide Pools</h2>
  <p>Explore marine life along the shoreline near Lincoln City — a favorite for families and nature lovers.</p>

  <h2>Dining</h2>
  <p>From casual seafood shacks to fine dining, Lincoln City, Depoe Bay, and Gleneden Beach have a strong local food scene. A restaurant guide is provided in each home.</p>

  <h2>Helpful Links</h2>
  <div class="link-grid">
    <a href="https://lcchamber.com/" target="_blank" rel="noopener">Lincoln City Chamber</a>
    <a href="https://discoverdepoebay.org/" target="_blank" rel="noopener">Depoe Bay Chamber</a>
    <a href="https://www.oregoncoast.org/" target="_blank" rel="noopener">Oregon Coast Visitors Bureau</a>
    <a href="https://weather.com/weather/tenday/l/97367" target="_blank" rel="noopener">Weather Forecast</a>
    <a href="https://tides4fishing.com/us/oregon/lincoln-city-siletz-bay" target="_blank" rel="noopener">Tide Tables</a>
    <a href="https://www.chinookwindscasino.com/" target="_blank" rel="noopener">Chinook Winds Casino</a>
    <a href="https://aquarium.org/" target="_blank" rel="noopener">Oregon Coast Aquarium</a>
    <a href="https://www.lincolncityglasscenter.com/" target="_blank" rel="noopener">Lincoln City Glass Center</a>
  </div>

  <p>Have questions about planning your visit? Call us at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
</div></section>
"""
write("recreation.html", page(
    "Recreation",
    "Things to do near Step Away Lodging's Oregon Coast vacation rentals.",
    body))

# ---- lodging-policies.html -------------------------------------------------
body = page_hero("Lodging Policies", "What to expect when you book a Step Away Lodging vacation home.")
body += f"""
<section class="page-content"><div class="container">
<dl class="faq">

  <dt>What are check-in and check-out times?</dt>
  <dd>Check-in is at 4:00 pm and check-out is at 11:00 am.</dd>

  <dt>How do I reserve a home?</dt>
  <dd>Vacation rentals require a 30% deposit at booking (Visa, MC, or Discover), with the remaining 70% due 31 days before arrival. Extended stay rentals require a 50% deposit, with the remaining 50% due 90 days before arrival plus a $500 security deposit. We accept up to two cards per reservation.</dd>

  <dt>How long should I stay?</dt>
  <dd>A weekend works for a quick escape, but we recommend at least five days to really settle into vacation mode — time for hikes, local food, shopping, and maybe finding a hidden glass float.</dd>

  <dt>What are your office hours?</dt>
  <dd>We're open all 365 days a year, and available for guest support around the clock during your stay.</dd>

  <dt>What is your cancellation policy?</dt>
  <dd>Cancel more than 31 days before arrival and you'll be refunded the rental charge minus a 10% cancellation fee and $75 reservation fee. Cancel within 31 days of arrival and the rental charge is non-refundable unless we can re-book the dates, in which case the same fees apply. Extended stay deposits are non-refundable once paid in full. No refunds for medical emergencies, late arrivals, or early departures.</dd>

  <dt>What are the house rules?</dt>
  <dd>Our homes are privately owned, so we don't allow smoking or unauthorized pets. Please keep noise to a reasonable level out of respect for neighbors. We reserve the right to refuse service, particularly to guests under 25.</dd>

  <dt>How much parking is available?</dt>
  <dd>Most homes have 2–5 parking spaces; ask about your specific property. Please use driveways rather than street parking to keep the neighborhood walkable and bike-friendly.</dd>

  <dt>How does housekeeping work?</dt>
  <dd>Homes are cleaned and prepared before every arrival. For stays over seven nights, ask us about arranging a mid-stay clean. A departure checklist is provided in each home to help make check-out smooth.</dd>

  <dt>Is there a security deposit?</dt>
  <dd>A $350 security deposit may be charged for smoking, pet, or occupancy-limit violations, or to cover incidental damage.</dd>

  <dt>What taxes and fees apply?</dt>
  <dd>Holiday/summer rates apply during major holidays with a three-night minimum. Lincoln County or Lincoln City lodging tax (12%) and Oregon state tax (1.5%) apply. A cleaning fee covers hot tub servicing and post-stay cleaning.</dd>

  <dt>Are pets allowed?</dt>
  <dd>Select homes are pet-friendly, dogs only, maximum one dog with a 50 lb. weight limit. An undisclosed pet results in the full $350 security deposit being charged. Dogs must be leashed outside the home and never left unattended.</dd>

  <dt>What amenities are included?</dt>
  <dd>Every home includes a Smart TV, high-speed internet, washer/dryer, dishwasher, coffee maker, linens, towels, cookware, and toiletries. All homes include hot tubs; some also offer game rooms, surround sound, bikes, and fire pits.</dd>

  <dt>What should I know about construction nearby?</dt>
  <dd>The Oregon Coast is still growing, so occasional nearby construction is possible, typically weekdays only. Ask us about your specific property if this is a concern.</dd>

  <dt>How do arrival instructions work?</dt>
  <dd>Your arrival confirmation, sent by email once paid in full, includes everything you need to find and access the home. Early check-in or late check-out requires prior approval.</dd>

  <dt>Are there security cameras?</dt>
  <dd>Exterior Ring cameras monitor driveways and entryways for security. There are no cameras inside the home or in any private areas.</dd>

  <dt>How do I get in touch?</dt>
  <dd>Call us anytime at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or reach out through our <a href="contact.html">contact page</a>.</dd>

</dl>
</div></section>
"""
write("lodging-policies.html", page(
    "Lodging Policies",
    "Check-in, cancellation, pet, and house policies for Step Away Lodging vacation rentals.",
    body))

# ---- list-with-us.html -------------------------------------------------
body = page_hero("List With Us", "Turn your Oregon Coast home into a well-cared-for, well-booked vacation rental.")
body += f"""
<section class="page-content"><div class="container">
  <h2>Why Homeowners Choose Step Away Lodging</h2>

  <h3>Local Knowledge, Lasting Results</h3>
  <p>Our team lives on the Oregon Coast, so we know what travelers are looking for, when demand peaks, and how to highlight what makes your home worth booking. Listings run across major platforms plus our own site, giving your property real visibility.</p>

  <h3>Marketing That Drives Bookings</h3>
  <p>We don't just post your home, we tell its story: professional photography, engaging descriptions, and targeted promotion, including social media and email marketing to guests who come back year after year.</p>

  <h3>Smart, Dynamic Pricing</h3>
  <p>We track local trends, seasonal demand, and nearby events to set rates that keep your calendar full and your earnings strong, without you having to manage it yourself.</p>

  <h3>Care That Builds Trust</h3>
  <p>From guest communication and housekeeping to maintenance and inspections, we treat your home like the investment it is, so every guest experience holds up to your standards.</p>

  <div class="callout">
    <p style="margin-bottom:0;">Ready to see what your home could earn? Request a free rental evaluation below and our team will follow up.</p>
  </div>

  <form onsubmit="event.preventDefault(); alert('Thanks — we will be in touch soon.');" style="max-width:500px;display:grid;gap:12px;margin-top:20px;">
    <input type="text" placeholder="Name" required>
    <input type="email" placeholder="Email" required>
    <input type="text" placeholder="Property location">
    <textarea placeholder="Tell us about your home" style="min-height:100px;padding:12px;border:1px solid #ddd;border-radius:4px;font-family:inherit;"></textarea>
    <button type="submit" style="background:var(--coral);color:#fff;border:none;padding:12px 24px;border-radius:4px;font-weight:700;text-transform:uppercase;cursor:pointer;justify-self:start;">Send</button>
  </form>
</div></section>
"""
write("list-with-us.html", page(
    "List With Us",
    "List your Oregon Coast property with Step Away Lodging for professional management and marketing.",
    body))

# ---- homes-for-sale.html -------------------------------------------------
body = page_hero("Homes For Sale", "A return to simpler times — own your own piece of the Oregon Coast.")
body += f"""
<section class="page-content"><div class="container">
  <p>Vacation homes are centers for innocent pleasures, retreats that soothe us after the pressure of workdays and the abrasions of city life. Whether you're searching for a full-time Oregon Coast residence, a weekend getaway, or a vacation rental investment, this stretch of coastline offers a rare mix of charm, privacy, and beach access.</p>

  <p>Occasionally, privately owned homes in Bella Beach, Olivia Beach, and the surrounding area come up for sale. If you'd like more information on what's currently available, give us a call at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or reach out through our <a href="contact.html">contact page</a>, and we'll connect you with a local real estate contact.</p>
</div></section>
"""
write("homes-for-sale.html", page(
    "Homes For Sale",
    "Learn about homes for sale in the Bella Beach and Olivia Beach communities on the Oregon Coast.",
    body))

# ---- contact.html -------------------------------------------------
body = page_hero("Contact Us", "Questions about a home, a reservation, or planning your trip? We're here to help.")
body += f"""
<section class="contact-form"><div class="container grid">
  <form onsubmit="event.preventDefault(); alert('Thanks for reaching out — we will respond soon.');">
    <div><label>Name</label><input type="text" required></div>
    <div><label>Phone</label><input type="tel"></div>
    <div><label>Email</label><input type="email" required></div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
      <div><label>Arrival Date</label><input type="date"></div>
      <div><label>Departure Date</label><input type="date"></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
      <div><label>Adults</label><input type="number" min="0"></div>
      <div><label>Children</label><input type="number" min="0"></div>
    </div>
    <div><label>Property Interested In</label>
      <select multiple size="4">
        {''.join(f'<option>{p["name"]}</option>' for p in PROPERTIES)}
      </select>
    </div>
    <div><label>Message</label><textarea></textarea></div>
    <button type="submit">Send</button>
  </form>
  <div class="contact-side">
    <h3>Step Away Lodging</h3>
    <p>Phone: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
    <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p>7 Fairway Lane, Suite 1164<br>Gleneden Beach, OR 97388</p>
    <p style="margin-top:24px;">Managed by Maxwell Ward.</p>
  </div>
</div></section>
"""
write("contact.html", page(
    "Contact",
    "Get in touch with Step Away Lodging about a reservation or vacation home question.",
    body))

# ---- individual property pages -------------------------------------------------
for p in PROPERTIES:
    extended_line = f"<p><strong>Extended stay:</strong> {p['extended']}</p>" if "extended" in p else ""
    excluded_line = "<p style=\"color:#888;font-size:13px;\">Not eligible for seasonal specials.</p>" if p["excluded"] else ""
    body = page_hero(p["name"], p["meta"])
    body += f"""
<section class="page-content"><div class="container">
  <img src="{p['img']}" alt="{p['name']}" style="border-radius:6px;max-width:700px;margin-bottom:24px;">
  <p>{p['desc']}</p>
  <p><strong>Accommodates:</strong> {p['sleeps']} | <strong>Bedrooms:</strong> {p['beds']} | <strong>Bathrooms:</strong> {p['baths']} | <strong>Pets:</strong> {"Yes" if p['pets'] else "No"}</p>
  <p><strong>Rate:</strong> Starts at {p['price']}</p>
  {extended_line}
  {excluded_line}
  <p style="margin-top:20px;"><a href="contact.html" class="btn-primary" style="display:inline-block;padding:14px 28px;border-radius:4px;background:var(--coral);color:#fff;font-weight:700;text-transform:uppercase;font-size:14px;">Inquire About This Home</a></p>
</div></section>
"""
    write(f"{p['slug']}.html", page(
        p["name"],
        f"{p['name']} — a Step Away Lodging vacation rental in {p['area']}.",
        body))

print("Done. Pages written:", len(PROPERTIES) + 15)
