import json

# tiers: top = most power/clout/control -> bottom = least
tiers = [
    {
        "label": "Tier 1 — County-Wide Elected Power",
        "note": "Sheriffs, Circuit Judges, and Circuit Clerks — the officials with the broadest institutional control over the record.",
        "people": [
            {"name": "Sheriff Joey \"Buddy\" East", "role": "Lafayette County Sheriff (elected 2020)", "status": "CONFIRMED",
             "blurb": "Self-investigating signatory in the $34,000 Metro Narcotics Unit shortage; blocked Reardon's car and barred him from the courthouse; sought two civil commitments in a two-week window right after Reardon requested LCLEOA financial records; testified jail parking-lot video is \"selectively preserved,\" directly contradicting his own earlier sworn claim that DUI-stop footage was \"gone forever.\""},
            {"name": "Circuit Judge Grady Tollison", "role": "Circuit Judge, 3rd Circuit Court District, MS", "status": "COURT-DOCUMENTED",
             "blurb": "Presided over the Nov 2022 probation revocation built on Deputy Beavers's disputed testimony (later vacated), then presided again over the July 2024 second revocation, sentencing Reardon to 2 more years in MDOC custody based on a toxicology result tied to a felony charge already dismissed weeks earlier — over Reardon's cited Williams v. State / Elkins v. State objection."},
            {"name": "Circuit Clerk Jeff Busby", "role": "Lafayette County Circuit Clerk (elected 2019)", "status": "COURT-DOCUMENTED",
             "blurb": "A March 2024 letter shows he told Galveston, TX prosecutors about Reardon's DUI appeal status. A November 2025 sworn federal affidavit has him swearing under oath he never did. Both documents exist. Also implicated in the Metro Narcotics records-tampering chain — a deputy clerk who found Reardon's altered DUI file called Busby before calling anyone else."},
            {"name": "Chief Deputy Scott Mills", "role": "Lafayette Co. Sheriff's Dept. Chief Deputy", "status": "ALLEGATION",
             "blurb": "Co-founder of LCLEOA alongside Sheriff East; one of the two officials who \"discovered\" the second $30,000 Metro Narcotics shortage in an internal review with an obvious conflict of interest. Refused to take Reardon's perjury complaint against Deputy Beavers over the phone in Aug 2023 — six days before the retaliatory Galveston arrest."},
        ],
    },
    {
        "label": "Tier 2 — Judicial & Institutional Authority",
        "note": "Other judges and department heads with direct control over Reardon's liberty, cases, or record.",
        "people": [
            {"name": "Judge Mickey Avent", "role": "Chancery/Justice Court Judge", "status": "ALLEGATION", "blurb": "Signed the initial 2017 temporary restraining order sought by Mona Pittman on Phyllis Crowder's behalf."},
            {"name": "Judge Kelly Luther", "role": "Circuit Court Judge", "status": "ALLEGATION", "blurb": "Denied Reardon's 2020 PCR motion without a hearing; assigned to the case after an alleged irregular judge swap from Kent Smith."},
            {"name": "Judge Carolyn Bell", "role": "Lafayette Co. Justice Court Judge", "status": "COURT-DOCUMENTED", "blurb": "Met privately with sheriff's investigators before Reardon's May 2017 initial appearance, then set a $150,000 bond and refused to look at the bill-of-sale evidence that made the underlying charge's timeline a physical impossibility."},
            {"name": "Sheriff Jimmy Edwards", "role": "Union County, MS Sheriff", "status": "ALLEGATION", "blurb": "Personally arrested Reardon June 1, 2026 for carrying a sign into the Justice Court and Courthouse; phone seized without a warrant."},
            {"name": "Police Chief D. Shumpert", "role": "Aberdeen, MS Police Chief", "status": "ALLEGATION", "blurb": "Arrested Reardon at the federal building in Aberdeen on security staff's word alone, while Reardon was trying to file a §1983 complaint; case was routed to municipal, not federal, court."},
            {"name": "Judge Juana Marine Lombard", "role": "New Orleans Magistrate Judge", "status": "ALLEGATION", "blurb": "Signed the warrant against Reardon the same afternoon of the Nov 12, 2025 Allied Universal guard incident in which Reardon himself was struck and injured; the guard who hit him was never charged."},
        ],
    },
    {
        "label": "Tier 3 — Prosecutors & Conflicted Counsel",
        "note": "Prosecutors and attorneys whose decisions shaped the charges and their outcomes.",
        "people": [
            {"name": "ADA Tiffany Kilpatrick", "role": "Assistant District Attorney", "status": "ALLEGATION", "blurb": "Petitioned to revoke Reardon's probation using Deputy Beavers's disputed testimony while campaigning for Lafayette County Judge — using the case, on Reardon's account, as campaign leverage."},
            {"name": "AUSA Bob Norman", "role": "Assistant U.S. Attorney, Oxford, MS", "status": "ALLEGATION", "blurb": "On-tape confrontation outside the Oxford U.S. Attorney's Office; an FBI-302 report tied to his office was later reported missing."},
            {"name": "Attorney Brennan Horan", "role": "Defense counsel, 2017", "status": "ALLEGATION", "blurb": "Advised Reardon in a jail consultation room that signing the Tannehill restraining order without contesting it would help secure release; that order became a load-bearing legal instrument in the 2022 case five years later."},
            {"name": "Attorney Rhea Tannehill", "role": "Attorney; husband of Oxford Mayor Robyn Tannehill", "status": "COURT-DOCUMENTED / ALLEGATION", "blurb": "The 2022 aggravated-stalking case's named victim's family; called the Metro Narcotics missing-money story \"old news\" to a reporter before it was ever publicly reported — a named-source, on-record claim of advance non-public knowledge."},
            {"name": "Attorney Mitchell Driskell", "role": "Attorney", "status": "ALLEGATION", "blurb": "Joined Rhea Tannehill's law firm in August 2022, shortly before the second stalking prosecution."},
            {"name": "Attorney Bela J. Chain III", "role": "Appellee's counsel, MS Court of Appeals", "status": "ALLEGATION", "blurb": "Represented the State's position in Reardon v. State, 2024-KM-00839-COA — reversed against the State in Feb 2026, directly contradicting Clerk Busby's own Nov 2025 federal affidavit."},
        ],
    },
    {
        "label": "Tier 4 — Officers, Deputies & Investigators",
        "note": "The officials who executed the stops, arrests, and testimony at the center of the record.",
        "people": [
            {"name": "Deputy Kandi Beavers", "role": "Lafayette Co. Sheriff's Deputy", "status": "ALLEGATION", "blurb": "Her Nov 2022 revocation testimony that she had no prior knowledge of Reardon's FBI visit is disputed by a recorded call showing she was told in advance. Also the officer in his Feb 2021 DUI stop."},
            {"name": "Officer William Osteen", "role": "Galveston, TX Police Officer", "status": "COURT-DOCUMENTED", "blurb": "A federal magistrate's own July 2026 report and recommendation states plainly: \"The record shows that Osteen lied to Judge Tollison. That is disturbing.\" His affidavit claimed dilated eyes/slurred speech; his own sworn testimony months later said pinpoint pupils and rapid speech. A forced blood draw showed 0.00 alcohol."},
            {"name": "Major Alan Wilburn", "role": "Lafayette Co. Sheriff's Dept.", "status": "ALLEGATION", "blurb": "One of four senior officers who arrested Reardon on the 2017 aggravated-stalking charge later disproven by a bill of sale."},
            {"name": "Lt. Jared/Jarrett Bundren", "role": "Lafayette Co. Sheriff's Dept. Investigator", "status": "ALLEGATION", "blurb": "Built the 2017 stalking case's probable-cause affidavit from Facebook screenshots five days after a public dispute; the case's core factual theory doesn't appear anywhere in his own initiating report."},
            {"name": "Board President CJ Bright", "role": "Union County, MS Board of Supervisors", "status": "ALLEGATION", "blurb": "Confronted Reardon on a public sidewalk during a First Amendment audit, admitting on camera he couldn't legally stop him — then the Board issued a preemptive profanity rule days later."},
            {"name": "Investigator Adam Fitz/Fitts", "role": "Union County Investigator", "status": "ALLEGATION", "blurb": "Named by Reardon in the June 2026 Aberdeen federal-courthouse arrest sequence."},
            {"name": "Captain \"SRQ\" Lee", "role": "Aberdeen, MS Police Dept.", "status": "ALLEGATION", "blurb": "Texted colleagues a link to Reardon's published report on his own arrest, captioned \"Watch the video with us in it. Lol.\""},
            {"name": "Officer Junious Grady", "role": "NOPD", "status": "ALLEGATION", "blurb": "Swore the affidavit against Reardon after the Nov 2025 Allied Universal guard incident, relying on the guard's coworkers as witnesses."},
            {"name": "Officer Victor Paz (#26091)", "role": "NOPD", "status": "ALLEGATION", "blurb": "Declared Reardon \"the aggressor\" in the same incident where Reardon was the one hospitalized."},
            {"name": "Officer McIver (#00625)", "role": "NOPD", "status": "ALLEGATION", "blurb": "Booked Reardon at the Jan 2026 retaliatory-arrest sequence, on a charge that was later dismissed under disposition code \"Refused — Law Enforcement Issue.\""},
        ],
    },
    {
        "label": "Tier 5 — Peripheral Actors",
        "note": "Lower-authority roles named in the record; included for completeness, not equivalence with the tiers above.",
        "people": [
            {"name": "Tana Scoby", "role": "New Orleans City Attorney's office staff", "status": "ALLEGATION", "blurb": "Claimed ignorance when a public-records request for footage of Reardon's own assault was denied."},
            {"name": "Jerome Ard", "role": "Allied Universal security guard", "status": "ALLEGATION", "blurb": "Struck Reardon with a metal flashlight, splitting his head open — never charged."},
            {"name": "Lt. Richins", "role": "Layton, UT Police Dept.", "status": "ALLEGATION", "blurb": "Named defendant in Reardon v. Layton City, filed District of Utah, March 2025."},
            {"name": "Mark Arrington", "role": "Layton, UT Police Dept.", "status": "ALLEGATION", "blurb": "Named defendant in the same Utah federal suit."},
            {"name": "Chad Mood", "role": "Role/incident unresolved", "status": "UNCORROBORATED", "blurb": "Named in connection with a courtroom incident; which specific event and year is still being confirmed."},
            {"name": "Timmy Pruitt", "role": "Referenced in multiple accounts", "status": "UNCORROBORATED", "blurb": "Hearsay allegations regarding evidence tampering are unconfirmed and included only as a flagged, uncorroborated claim."},
        ],
    },
]

with open('roster.json', 'w') as f:
    json.dump(tiers, f, indent=2)
print("wrote roster.json,", sum(len(t["people"]) for t in tiers), "people")
