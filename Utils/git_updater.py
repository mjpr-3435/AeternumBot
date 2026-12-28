from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path

from Classes.config import AeternumConfigError, load_aeternum_config
from dismanager.classes import DisManagerClient

ADDONS_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ADDONS_ROOT / 'config.yml'


@dataclass(frozen=True, slots=True)
class GitStatus:
    """Remote and local git summary for ``AeternumBot``."""

    branch: str
    remote_ref: str
    local_sha: str
    remote_sha: str
    author: str
    date_iso: str
    message: str
    pending_commits: int


@dataclass(frozen=True, slots=True)
class PullResult:
    """Result of pulling updates from origin and reloading DisManager addons."""

    branch: str
    remote_ref: str
    new_sha: str
    summary_line: str
    reloaded: int


async def run_git(*args: str, timeout: float = 30.0) -> str:
    """Run a ``git`` subcommand inside ``ADDONS_ROOT`` and return stripped stdout."""
    proc = await asyncio.create_subprocess_exec(
        'git',
        '-C',
        str(ADDONS_ROOT),
        *args,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        stdout_b, stderr_b = await asyncio.wait_for(proc.communicate(), timeout=timeout)
    except TimeoutError as exc:
        proc.kill()
        await proc.wait()
        raise RuntimeError(f'`git {args[0]}` excedió el tiempo límite ({int(timeout)}s).') from exc

    stdout = stdout_b.decode('utf-8', errors='replace').strip()
    stderr = stderr_b.decode('utf-8', errors='replace').strip()
    if proc.returncode != 0:
        detail = stderr or stdout or f'código {proc.returncode}'
        raise RuntimeError(f'`git {args[0]}` falló: {detail[:400]}')
    return stdout


def get_configured_branch() -> str:
    """Return ``GitHub.Branch`` from ``config.yml``, or an empty string if unavailable."""
    try:
        return load_aeternum_config(CONFIG_PATH).github.branch.strip()
    except AeternumConfigError:
        return ''


async def fetch_git_status(configured_branch: str = '') -> GitStatus:
    """Fetch ``origin/<branch>`` and return local vs remote commit status."""
    branch = configured_branch.strip() or get_configured_branch()
    if not branch:
        branch = await run_git('rev-parse', '--abbrev-ref', 'HEAD')

    await run_git('fetch', 'origin', branch, timeout=45.0)
    remote_ref = f'origin/{branch}'
    local_sha = await run_git('rev-parse', '--short', 'HEAD')
    log_raw = await run_git('log', '-1', '--format=%h%n%an%n%cI%n%s', remote_ref)
    lines = log_raw.splitlines()
    remote_sha = lines[0] if len(lines) > 0 else 'desconocido'
    author = lines[1] if len(lines) > 1 else 'desconocido'
    date_iso = lines[2] if len(lines) > 2 else ''
    message = lines[3] if len(lines) > 3 else '(sin mensaje)'
    pending_str = await run_git('rev-list', '--count', f'HEAD..{remote_ref}')
    pending = int(pending_str) if pending_str.isdigit() else 0

    return GitStatus(
        branch=branch,
        remote_ref=remote_ref,
        local_sha=local_sha,
        remote_sha=remote_sha,
        author=author,
        date_iso=date_iso,
        message=message,
        pending_commits=pending,
    )


async def pull_and_reload_addons(client: DisManagerClient, *, branch: str = '') -> PullResult:
    """Run ``git pull --ff-only`` for ``branch`` and reload all DisManager addons."""
    target_branch = branch.strip() or get_configured_branch()
    if not target_branch:
        target_branch = await run_git('rev-parse', '--abbrev-ref', 'HEAD')

    pull_output = await run_git('pull', '--ff-only', 'origin', target_branch, timeout=60.0)
    new_sha = await run_git('rev-parse', '--short', 'HEAD')
    reloaded = await client.reload_addons()
    summary_line = pull_output.splitlines()[-1] if pull_output else 'Actualizado.'

    return PullResult(
        branch=target_branch,
        remote_ref=f'origin/{target_branch}',
        new_sha=new_sha,
        summary_line=summary_line,
        reloaded=reloaded,
    )
