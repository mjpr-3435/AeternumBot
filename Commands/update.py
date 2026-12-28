from __future__ import annotations

from datetime import datetime

import discord
from discord import app_commands
from discord.ext import commands
from dismanager.classes import DisManagerClient
from Utils.discord_helpers import is_admin
from Utils.git_updater import GitStatus, fetch_git_status, get_configured_branch, pull_and_reload_addons

_ACCENT_COLOUR = 0x2F3136


def _format_commit_date(date_iso: str) -> str:
    text = date_iso.strip()
    if not text:
        return '*Desconocida*'
    try:
        unix = int(datetime.fromisoformat(text).timestamp())
    except ValueError:
        return f'`{text}`'
    return f'<t:{unix}:f> (<t:{unix}:R>)'


class _ApplyUpdateButton(discord.ui.Button['UpdateAddonsView']):
    def __init__(self, *, pending: int) -> None:
        label = 'Actualizar y recargar' if pending > 0 else 'Recargar addons'
        super().__init__(
            label=label,
            style=discord.ButtonStyle.success if pending > 0 else discord.ButtonStyle.secondary,
        )

    async def callback(self, interaction: discord.Interaction) -> None:
        assert self.view is not None
        view = self.view
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            result = await pull_and_reload_addons(view.client, branch=view.status.branch)
        except Exception as exc:
            await interaction.followup.send(
                f'✖ Error al actualizar: {exc}',
                ephemeral=True,
            )
            return

        await interaction.followup.send(
            f'✔ `{result.remote_ref}` (`{result.new_sha}`) · **{result.reloaded}** addon(s) recargado(s).\n'
            f'> `{result.summary_line}`',
            ephemeral=True,
        )


class UpdateAddonsView(discord.ui.LayoutView):
    """Confirmation banner showing git status before running ``git pull`` and reloading."""

    def __init__(self, client: DisManagerClient, *, status: GitStatus) -> None:
        super().__init__(timeout=180)
        self.client = client
        self.status = status

        pending_label = (
            f'**{status.pending_commits}** commit(s) pendiente(s)'
            if status.pending_commits > 0
            else 'Al día (sin cambios pendientes)'
        )
        body = (
            f'## Actualizar Addons (`git pull`)\n'
            f'- **Rama:** `{status.branch}` (`{status.remote_ref}`)\n'
            f'- **Local:** `{status.local_sha}` → **Remoto:** `{status.remote_sha}` ({pending_label})\n'
            f'- **Autor:** {status.author}\n'
            f'- **Fecha:** {_format_commit_date(status.date_iso)}\n'
            f'- **Mensaje:** {status.message}\n\n'
            f'> `config.yml` y archivos ignorados en `.gitignore` se mantienen intactos.'
        )
        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay(body),
                discord.ui.Separator(),
                discord.ui.ActionRow(_ApplyUpdateButton(pending=status.pending_commits)),
                accent_colour=_ACCENT_COLOUR,
            )
        )


class UpdateCommandCog(commands.Cog):
    """Admin-only ``/update addons`` command to pull updates via git and reload addons."""

    update_group = app_commands.Group(
        name='update',
        description='Actualiza componentes del bot desde git.',
        default_permissions=discord.Permissions(administrator=True),
        guild_only=True,
    )

    def __init__(self, client: DisManagerClient) -> None:
        self.client = client

    @update_group.command(name='addons', description='Hace git fetch/pull de AeternumBot y recarga los addons.')
    async def update_addons(self, interaction: discord.Interaction) -> None:
        if not isinstance(interaction.user, discord.Member) or not is_admin(interaction.user):
            await interaction.response.send_message(
                '✖ Solo administradores pueden usar `/update addons`.',
                ephemeral=True,
            )
            return

        branch = get_configured_branch()

        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            status = await fetch_git_status(branch)
        except Exception as exc:
            await interaction.followup.send(f'✖ No se pudo consultar git: {exc}', ephemeral=True)
            return

        view = UpdateAddonsView(self.client, status=status)
        await interaction.followup.send(view=view, ephemeral=True)


async def setup(client: DisManagerClient) -> None:
    """Register the UpdateCommandCog on ``client``."""
    await client.add_cog(UpdateCommandCog(client))
