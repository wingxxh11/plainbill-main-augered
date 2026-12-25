TEXT = """PlainBill, which sells: Plain-English rewrites of invoice line items, with unclear lines flagged.
The job: Rewrite these 3 lines plainly and flag missing facts: 'R&R trap, test OK'; 'Auger main, cam chk'; 'Fit PRV, set 60'. Done well: no work or price added, each flag asks one fact.
The work: Trap removed and refitted; test result OK. Flag: which fixture or location was the trap on? / Main drain cleared with an auger;…
The Shift Lead, 74 out of 100: Line 2 says main drain, but the job only says main. Either drop drain or say in your note that you assumed it.
The work again: Trap removed and refitted; test result OK. Flag: which fixture or location was the trap on? / Main augered; camera check done. Flag: what did the camera check show? / Pressure-reducing valve (PRV) fitted and set to 60. Flag: is 60 psi, kPa, or another unit?…
The Shift Lead, 91 out of 100, good work: The drain is gone and each line now says only what the job says. Each flag asks one fact. You start on the next shift."""

assert 1 <= len(TEXT) <= 1000
assert "PlainBill" in TEXT
assert "91 out of 100" in TEXT
assert "74 out of 100" in TEXT
assert len(TEXT.splitlines()) == 6
assert "Main augered" in TEXT
assert "set to 60" in TEXT
assert not TEXT.endswith("\n")

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)