# Private mobile job board

The live board reads `applications/*/job-description.md` directly. Drafts are
saved in the matching packet as `resume.md`; pasted descriptions are saved as
`full-posting.txt`, without replacing the original research notes. Refreshing
or switching devices shows saved changes. Do not commit private drafts to a
public remote.

## Access

Deploy `tjrjobs.service` behind the exe.dev authentication proxy. Set
`BOARD_EMAILS` in `/etc/tjrjobs.env` to the comma-separated list of accounts
authorized to use this **single shared applicant workspace**. Users on that
list can see and edit all packets. Keep the VM web proxy private, share web
access only, and restart `tjrjobs` after changing the list. Do not expose the
backend port directly on a public network: the app trusts the proxy's
authenticated email header.

## On a phone

1. Open the private board while signed into the invited account.
2. **Search jobs** looks online for leads. **Process inbox** separately imports
   supported local job descriptions from `inbox/job-descriptions/`; it does
   not search online or read anyone's email. See `inbox/README.md` for formats.
3. Open a role and review its company, description, and fit notes. An old listing
   or a summary is not proof of an active vacancy. If there is no saved résumé
   yet, verify the listing and paste the full current posting to enable tailoring.
4. Select the roles you want and choose **Export**. The app uses saved résumés
   first, and tries to prepare missing drafts for those roles only. Edit and
   save a draft on the board, then export again to download the updated files.
5. Download Word (`.docx`) or PDF from each ready job, or a ZIP when a
   multi-job selection has both files ready. Exports never submit applications.

The service runs with system Python. Install `python3-docx` and
`python3-reportlab` on Ubuntu for document rendering; install `weasyprint` and `fonts-tlwg-garuda` for Thai PDF output. Keep generated
documents out of source control.
