# Lab Device Service Counter

Haseeb Khalid · CS-117 Open-Ended Lab

## 1. Design

The service counter checklist asks for a reproducible issue. The inventory queries help choose a working desktop and find equipment by room.

## 2. Browser requests

Chrome returned 200 for the page and stylesheet. The deliberate request for `counter-hours.svg` returned 404. The server was up because it sent an HTTP response and served the other resources. [Screenshot](evidence/01-network.jpg)

## 3. Data cleaning and SQL

- Trim surrounding spaces. The raw D202 type contains spaces around desktop.
- Standardise the type and status to title case, including LAPTOP, desktop and active.
- Resolve the blank status on the second D203 using the matching complete row, which lists Repair.
- Keep one D203 record. Use device_id as the SQLite primary key to prevent another duplicate. [Screenshot](evidence/02-sqlite.jpg)

**How many devices are in each status?**

| status | device_count |
| --- | --- |
| Active | 4 |
| Repair | 2 |
| Spare | 2 |

**Which desktops can staff use now?**

| device_id | status | assigned_to |
| --- | --- | --- |
| D202 | Active | Sara |
| D208 | Spare | Lab B |

**Which devices are assigned to Lab A or Lab B?**

| assigned_to | device_id | device_type | status |
| --- | --- | --- | --- |
| Lab A | D203 | Printer | Repair |
| Lab B | D208 | Desktop | Spare |
| Lab B | D209 | Printer | Active |

## 4. Backup estimator

Low-space warning. [Screenshot](evidence/03-estimator.jpg)

| Case | Inputs in prompt order | Prediction | Observed output |
| --- | --- | --- | --- |
| Normal | 3, 300, 350, 300, 1, 40 | Total 950 MB. Time 190.00 seconds. Fits, with 74 MB remaining and a warning. | 950.00 MB / 190.00 seconds / The backup fits. / less than 10% |
| Invalid and retry | -1, 1, 1500, 1, 100 | Reject file count −1. The corrected 1,500 MB backup exceeds 1 GB and takes 120.00 seconds. | Enter a positive number. / 1500.00 MB / 120.00 seconds / The backup does not fit. |

## 5. Cloud and VM plan

Keep the active database on a managed lab workstation. Upload a verified weekly export to the approved storage service (SaaS). Use a local Ubuntu VM to try command-line SQLite and verify an imported export.

The local drill checked a named viewer on a fictional CSV. Reading succeeded, editing and unlisted access were denied, and removing the grant blocked later reads and edits. The approved cloud service was represented by offline roles. [Screenshot](evidence/05-sharing.jpg)

| Risk | Mitigation |
| --- | --- |
| Stolen account | Use MFA and keep the editing role limited to lab staff. |
| Quota | Check remaining storage before each weekly export. |
| Stale backup | Name exports by date and record the last verified copy. |

## 6. Problem, improvement and Git

A status count would split active and Active into separate groups. Trimming and standardising the text before import gave one Active group. Next improvement. Add a repeatable CSV import check that flags values outside Active, Repair and Spare.

The feature was developed on its own branch and merged locally for testing. GitHub publication, a pull request, a classmate’s comment and the GitHub merge are pending. [Screenshot](evidence/04-git.jpg)

## Optional network diagnosis

Check the same network and campus access rules. Then confirm the serving computer’s LAN IP. Check that its HTTP server is running and listening on the permitted interface and port. Finally inspect the response in Network. A 404 points to the requested path, while a timeout points to connectivity or the listener. Localhost refers to the machine where the browser runs.
