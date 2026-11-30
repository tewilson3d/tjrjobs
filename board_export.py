"""Local, selected-only résumé exports for the private board."""

import hashlib
from html import escape
import os
from pathlib import Path
import stat
import tempfile

import board_worker

ROOT = Path(__file__).resolve().parent
SUPPORTED = ('docx', 'pdf')
MAX_RESUME = 512_000
GARUDA = Path('/usr/share/fonts/truetype/tlwg/Garuda.ttf')


class ExportError(Exception):
    pass


def _packet(folder):
    base = ROOT / 'applications'
    path = Path(folder)
    if path.parent == Path('.'):
        path = base / path
    if (path.parent != base or path.name in ('applied', 'archive') or base.is_symlink()
            or path.is_symlink() or not path.is_dir()):
        raise ExportError('Job folder is unavailable.')
    return path


def _snapshot(packet):
    """Read the exact bytes to render and key the download lookup."""
    path = packet / 'resume.md'
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as handle:
        before = os.fstat(handle.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise ExportError('The saved résumé is not a regular file.')
        raw = handle.read(MAX_RESUME + 1)
        after = os.fstat(handle.fileno())
    if before.st_mtime_ns != after.st_mtime_ns or before.st_size != after.st_size:
        raise ExportError('The résumé changed during export; try again.')
    if len(raw) > MAX_RESUME:
        raise ExportError('The saved résumé is too large to export.')
    if not raw.strip():
        raise ExportError('The saved résumé is empty; edit it before exporting.')
    return raw, hashlib.sha256(raw).hexdigest()


def _cache(packet, digest, create=False):
    # Keep separate from hand exports in submitted/ and never follow symlinked storage.
    parent = packet
    for part in ('submitted', '.board-exports', digest):
        parent = parent / part
        if create:
            parent.mkdir(mode=0o700, exist_ok=True)
        if parent.is_symlink() or not parent.is_dir():
            raise ExportError('Board export storage is unavailable.')
    return parent


def _available(directory, fmt):
    path = directory / f'resume.{fmt}'
    if path.is_symlink() or not path.is_file() or not path.stat().st_size:
        return None
    return path


def file_path(folder, fmt) -> Path | None:
    """Return only a fresh board export for a currently saved résumé."""
    if fmt not in SUPPORTED:
        return None
    try:
        packet = _packet(folder)
        _, digest = _snapshot(packet)
        return _available(_cache(packet, digest), fmt)
    except (ExportError, OSError, ValueError, TypeError):
        return None


def formats(folder) -> list[str]:
    """List successfully rendered formats for the current Markdown version."""
    try:
        packet = _packet(folder)
        _, digest = _snapshot(packet)
        cache = _cache(packet, digest)
        return [fmt for fmt in SUPPORTED if _available(cache, fmt)]
    except (ExportError, OSError, ValueError, TypeError):
        return []


def _pdf_renderer(exporter, blocks):
    visible = ''.join(chunk for kind, text in blocks
                      for chunk, _, _ in exporter.inline_spans(text.upper() if kind == 'h2' else text))
    try:
        visible.encode('cp1252')
        return exporter.render_pdf, 'Helvetica'
    except UnicodeEncodeError:
        # Only Thai has been provisioned and tested in the local Unicode fallback.
        without_thai = ''.join(ch for ch in visible if not 0x0E01 <= ord(ch) <= 0x0E5B)
        try:
            without_thai.encode('cp1252')
        except UnicodeEncodeError:
            raise ExportError('PDF cannot safely render some characters in this résumé; use DOCX.') from None
    return _render_thai_pdf, 'Garuda'


def _render_thai_pdf(blocks, out, font, size, margin, applicant):
    try:
        from weasyprint import HTML
    except (ImportError, OSError):
        raise ExportError('Thai PDF requires local WeasyPrint and Garuda fonts; use DOCX.') from None
    if not GARUDA.is_file():
        raise ExportError('Thai PDF requires local Garuda fonts; use DOCX.')
    from scripts.export_doc import inline_spans

    def text_html(text):
        parts = []
        for value, bold, italic in inline_spans(text):
            value = escape(value)
            if bold:
                value = f'<strong>{value}</strong>'
            if italic:
                value = f'<em>{value}</em>'
            parts.append(value)
        return ''.join(parts)

    def deny_fetch(url, *args, **kwargs):
        raise ValueError('External resources are not allowed in generated résumé PDFs.')

    tags = {'h1': 'h1', 'h2': 'h2', 'h3': 'h3', 'para': 'p', 'sub': 'p', 'bullet': 'li'}
    body, in_list = [], False
    for kind, text in blocks:
        if kind == 'bullet' and not in_list:
            body.append('<ul>')
            in_list = True
        elif kind != 'bullet' and in_list:
            body.append('</ul>')
            in_list = False
        tag = tags[kind]
        body.append(f'<{tag} class="{kind}">{text_html(text.upper() if kind == "h2" else text)}</{tag}>')
    if in_list:
        body.append('</ul>')
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Résumé</title><meta name="author" content="{escape(applicant)}">
<style>
@page {{ size: Letter; margin: {margin}in; }}
body {{ font-family: Garuda, sans-serif; font-size: {size}pt; line-height: 1.35; }}
h1, .sub {{ text-align: center; }}
h1 {{ font-size: 20pt; margin: 0 0 2pt; }}
h2, h3 {{ break-after: avoid; }}
h2 {{ font-size: 12pt; margin: 10pt 0 3pt; }}
h3 {{ font-size: 11pt; margin: 8pt 0 1pt; }}
p, ul {{ margin: 0 0 4pt; }}
ul {{ padding-left: 15pt; }}
li {{ margin: 0 0 2pt; }}
</style></head><body>{''.join(body)}</body></html>'''
    HTML(string=html, url_fetcher=deny_fetch).write_pdf(str(out))


def _render_one(exporter, blocks, directory, fmt, applicant):
    if fmt == 'docx':
        renderer, font = exporter.render_docx, 'Calibri'
    else:
        renderer, font = _pdf_renderer(exporter, blocks)
    with tempfile.TemporaryDirectory(prefix='.render-', dir=directory) as scratch:
        out = Path(scratch) / f'resume.{fmt}'
        renderer(blocks, out, font, 10.5, .6, applicant)
        if not out.is_file() or not out.stat().st_size:
            raise ExportError(f'{fmt.upper()} renderer produced no file.')
        os.replace(out, directory / out.name)


def _export(packet):
    draft_error = None
    if not os.path.lexists(packet / 'resume.md'):
        try:
            board_worker.prepare_selected(packet.name)
        except board_worker.WorkerError as exc:
            draft_error = str(exc)
        except (OSError, UnicodeError, ValueError):
            draft_error = 'The job materials could not be read or the draft could not be saved.'
    try:
        raw, digest = _snapshot(packet)
    except FileNotFoundError:
        raise ExportError(draft_error or 'There is no saved résumé to export.') from None

    # Import lazily so format lookup and the board itself remain up without dependencies.
    try:
        from scripts import export_doc as exporter
    except (ImportError, SystemExit):
        raise ExportError('The export renderer is not installed (requires python-docx).') from None
    try:
        blocks = exporter.parse(raw.decode('utf-8-sig'))
        applicant = exporter.resolve_applicant_name(master_path=ROOT / 'resume-master.md')
    except SystemExit:
        raise ExportError('The résumé has editorial markers; remove them or put notes in a Markdown blockquote before exporting.') from None
    except UnicodeDecodeError:
        raise ExportError('The saved résumé must be readable UTF-8 text.') from None
    except ValueError:
        raise ExportError('The résumé master does not contain a usable applicant heading.') from None
    if not blocks:
        raise ExportError('There is no publishable résumé text to export.')
    cache = _cache(packet, digest, create=True)
    made, issues = [], []
    for fmt in SUPPORTED:
        if _available(cache, fmt):
            made.append(fmt)
            continue
        try:
            _render_one(exporter, blocks, cache, fmt, applicant)
            made.append(fmt)
        except ExportError as exc:
            issues.append(str(exc))
        except ImportError:
            issues.append(f'{fmt.upper()} renderer is not installed (check python-docx and ReportLab).')
        except (Exception, SystemExit):  # Rendering errors are isolated; preserve other formats/items.
            issues.append(f'{fmt.upper()} could not be rendered. Check the résumé text and try again, or use DOCX.')
    if _snapshot(packet)[1] != digest:
        raise ExportError('The résumé changed during export; try again on the latest version.')
    return made, issues


def export_selected(ids) -> str:
    """Export only the jobs selected by the operator, without truncating the selection."""
    count, statuses = 0, []
    for item in dict.fromkeys(ids):
        try:
            packet = _packet(item)
            ready, issues = _export(packet)
        except ExportError as exc:
            ready, issues = [], [str(exc)]
        except (OSError, ValueError, TypeError):
            ready, issues = [], ['The résumé or export storage is unavailable.']
        if ready:
            count += 1
        details = ('Ready: ' + ', '.join(f.upper() for f in ready) + '.') if ready else 'No files ready.'
        statuses.append(f'{item}: {details}' + (f' {" ".join(issues)}' if issues else ''))
    if not statuses:
        return 'Select at least one job to export.'
    return (f'{count} of {len(statuses)} selected jobs have downloadable résumé files. Nothing submitted.\n'
            + '\n'.join(statuses))
