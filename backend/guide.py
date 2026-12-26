"""Local reference retrieval for candidate and hiring workflow questions."""

import re

ARTICLES = [
    (
        "Application guide",
        "apply submit application reference receipt status progress track",
        "Choose Apply now, review your details, then confirm submission. Your application reference and latest recorded update appear in My applications.",
    ),
    (
        "Drive registration",
        "graduate campus drive register fresher nqt qualification eligibility",
        "Open Hiring drives, select a drive, and check its graduation year and qualification. Register first, then complete the separate drive application. A registration alone is not a submitted application.",
    ),
    (
        "Preparing your profile",
        "resume cv profile upload import edit skills",
        "Use My profile in the account menu. Import a fictional PDF, DOCX or text file under 2 MB or enter details manually. Check all suggestions before saving. Existing submissions keep their original snapshot.",
    ),
    (
        "Interview scheduling",
        "interview schedule reschedule appointment calendar booking",
        "Open your application during scheduling and select a local time. Once booked, download the calendar reminder. Rescheduling releases the original time.",
    ),
    (
        "Withdrawal",
        "withdraw withdrawal cancel application",
        "Open your application, select Withdraw and confirm. This ends only that application and releases any interview slot. Withdrawal cannot be undone.",
    ),
    (
        "Offers",
        "offer accept terms revise revision salary negotiation",
        "Open the issued version of the simulated offer. Request a revision before accepting if something needs to change. The revised draft requires a fresh approval.",
    ),
    (
        "Joining checklist",
        "joining onboarding day first checklist induction",
        "After verification, confirm contact details, review instructions and confirm attendance in your application. Save the checklist. HR completes its own tasks before joining is confirmed.",
    ),
    (
        "Support and accessibility",
        "support assistance disability accessibility accommodation help",
        "Open Help & support from the account menu and choose Accessibility or the relevant topic. Use sample data only. The support team can reply through the same panel.",
    ),
    (
        "Saved roles",
        "bookmark saved alerts searches notifications",
        "Bookmark roles on job cards. To create an alert, type a search and select Save search. You can turn off notifications in My profile.",
    ),
]


def guidance(text):
    words = set(re.findall("[a-z]+", text.lower()))
    if words & {"fraud", "deposit", "money", "payment", "scam", "fee", "fees", "pay"}:
        return {
            "mode": "Recruitment safety",
            "body": "Never pay to apply or attend an interview. Use official verification and avoid sharing personal documents.",
            "source": "Official TCS recruitment fraud guidance",
            "url": "https://www.tcs.com/careers/india/recruitment-fraud-alert",
        }
    matches = sorted(
        (
            (len(words & set(keys.split())), title, body)
            for title, keys, body in ARTICLES
        ),
        reverse=True,
    )
    if matches[0][0]:
        _, title, body = matches[0]
        return dict(mode="Local portal guide", source=title, body=body)
