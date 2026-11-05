VERIFY: RESOLVED
P0-1 RESOLVED configs/dryad_10_5061_dryad_2z34tmpmt.json (snapshot 62b2aab6bb) exclude_regex `Data_5\.csv$`, subjects_expected 4 with md5 evidence; bids participants.tsv sub-p001..sub-p004 (4 subjects, gate subjects 4); README line 58 known gap (Data_5 = byte copy of Data_4).
P1-2 RESOLVED participants_note in config -> README line 33 (each subject = one client-therapist pair) and known_gaps README line 60 (pair not split); channels 1-20 / 21-40 two probe sets stated.
P1-3 RESOLVED (documented, interim fix per review) events_note -> README line 54: events are Mark codes, labelled Event column not converted. Labelled-event conversion remains NEEDS_CODE (not blocking per review's "until then").
P1-4 RESOLVED sub-p001_task-sandplay_nirs.json NIRSSourceOptodeCount 16 / NIRSDetectorOptodeCount 16 / ChannelCount 40; channels.tsv uses header pairs (S4_D2, S2_D2, ... S12_D10); README lines 38/44 "source/detector pairs from the export header pair list (40 pairs)".
Gate: STATE last = gated_ok (2026-11-05T04:34:50Z); GATE_OK, roundtrip 4/4 data_exact, events 20/20, validator 0 errors, privacy 0 findings. (roundtrip mne_ok 0/4: processed Hb dataType 99999, not a P0/P1 item.)
Non-blocking leftover: README line 23 still lists {'csv': 5} as "not converted" (review P2-5).
Labels: sub-p001..p004 (generated pair index), not name-like.
