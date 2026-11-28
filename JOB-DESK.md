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
2. Scan to look for leads. An old or unverified listing is not proof of an
   active vacancy.
3. Open a role and read its evidence. If only a summary is available, verify
   the listing and paste its full description before requesting a draft.
4. Process jobs, review the draft, edit it, and save. Your edits do not change
   the master résumé. The board does not apply for jobs or contact employers.
