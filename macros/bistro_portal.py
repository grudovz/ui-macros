"""Bistro Portal macros - for the Bistro Connect offer page shown inside the
Portal's ServiceCenter tab.

bistro_copy_link fills in the "Link kopieren" form - "test" as the
customer's surname, Zhey Grudov as the travel advisor - and copies the
offer link. The element names come from reading the Portal's UIA tree with
the form and the advisor dropdown open (2026-12-21).

Elements are found with automation.click_native/find_native: through
click_element, each step took ~4s on this page (21.5s for the whole macro
in a live test) - see find_native's docstring.

"Link kopieren" toggles the form: clicking it while the form is open closes
it. So step 1 is skipped when the form is already open.
"""

import automation

BISTRO_PORTAL_TITLE_RE = ".*Amadeus Bistro Portal.*"

LINK_KOPIEREN_CRITERIA = {"name": "Link kopieren", "control_type": "Button"}
# The form's four customer boxes share one class and have no auto_id, so the
# surname box is matched by its UIA Name.
NACHNAME_CRITERIA = {"name": "Nachname", "control_type": "Edit"}
# The dropdown's own name is whichever advisor it shows (" Name" while
# empty), so it's found as the only button in its group instead.
REISEBERATER_DROPDOWN_CRITERIA = [{"auto_id": "travel-agent-select"}, {"control_type": "Button"}]
# First in the list; matched by name, so a change in the list's order
# doesn't matter.
REISEBERATER_CRITERIA = {"name": "Zhey Grudov", "control_type": "ListItem"}
JETZT_LINK_KOPIEREN_CRITERIA = {"name": "Jetzt Link kopieren", "control_type": "Button"}

CUSTOMER_SURNAME = "test"


def bistro_copy_link():
    """Open the Link kopieren form (unless it's already open), type "test"
    into Nachname*, choose Zhey Grudov as Reiseberater*, then click Jetzt
    Link kopieren."""
    window = automation.focus_window(BISTRO_PORTAL_TITLE_RE).wrapper_object()
    # Step 1: Link kopieren
    if automation.find_native(window, NACHNAME_CRITERIA, timeout=0) is None:
        automation.click_native(window, LINK_KOPIEREN_CRITERIA)
    # Step 2: the Nachname* box
    automation.click_native(window, NACHNAME_CRITERIA)
    # Step 3: "test", replacing anything already in the box
    automation.send_hotkey("ctrl", "a")
    automation.paste_text(CUSTOMER_SURNAME)
    # Step 4: the Reiseberater* dropdown
    automation.click_native(window, REISEBERATER_DROPDOWN_CRITERIA)
    # Step 5: Zhey Grudov
    automation.click_native(window, REISEBERATER_CRITERIA)
    # Step 6: Jetzt Link kopieren - greyed out until both required fields
    # are filled in; click_native waits for it to be enabled.
    automation.click_native(window, JETZT_LINK_KOPIEREN_CRITERIA)
