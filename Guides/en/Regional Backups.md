\gold\boldREGIONAL BACKUPS\reset

A regional backup saves only chosen regions: terrain, POI and entities from Overworld, Nether and End. Each region measures 512 × 512 blocks.

—————————————————————————————————
\aqua\boldSELECT AND CREATE\reset
—————————————————————————————————

\yellow!!rb add\reset
Adds the region where you are standing.

\yellow!!rb pos1\reset and \yellow!!rb pos2\reset
Mark a rectangle in the current dimension. All regions it crosses are added; it does not select exact blocks. Selections are capped at \yellow2,500 regions\reset (50×50, approx. 25.6k × 25.6k blocks).

\yellow!!rb list\reset
Shows the numbered selection by dimension.

\yellow!!rb remove\reset, \yellow!!rb del <number>\reset and \yellow!!rb clear\reset
Remove the current region, a specific entry or your entire selection.

\yellow!!rb mk-bkp <name>\reset
Creates <name>.zip with the selection. The server saves the world before compressing it; only one is created at a time.

\yellow!!rb bkps\reset
Shows regional backups with date, author and included regions.

\yellow!!rb update <name>\reset
Updates the same regions that backup already contained. The creator can update their own; administration can update any.

—————————————————————————————————
\red\boldRESTORE AND DELETE\reset
—————————————————————————————————

\yellow!!rb load-bkp <name>\reset and \yellow!!rb confirm\reset
Prepare and confirm restoring a regional backup (or a rollback). The server warns, waits 5 seconds, restarts, saves an automatic rollback of the current regions and loads the files safely.

\yellow!!rb del-bkp <name>\reset
Deletes a backup. The creator can delete their own; administration can delete others and rollbacks.

\yellow!!rb load-md\reset
Lists available general backups.

\yellow!!rb load-md <name>\reset and \yellow!!rb confirm-md\reset
Prepare and confirm importing only the regions of your selection from a general backup.

—————————————————————————————————
\aqua\boldROLLBACKS AND PERMISSIONS\reset
—————————————————————————————————

Any player can select regions, create their own backups, load regional backups (\yellow!!rb load-bkp\reset + \yellow!!rb confirm\reset) and update or delete only the ones they created.

Whenever a regional backup is loaded, the system automatically saves a pre-load \yellowrollback\reset of those same regions (\yellow<player>-<timestamp>.zip\reset) in the rollbacks folder in case a mistake needs to be reverted.

In \yellowSMP\reset, importing regions from general backups (\yellow!!rb load-md\reset and \yellow!!rb confirm-md\reset), managing others' backups and managing rollbacks are reserved to administration:

\yellow!!rb rollbacks\reset
Lists available automatic rollbacks so admins can load them with \yellow!!rb load-bkp <name>\reset or delete them with \yellow!!rb del-bkp <name>\reset.

In \yellowMMP, CMP and PMP\reset any player can also import regions from general backups if available. Deleting or updating someone else's backup remains reserved to its creator or administration.

\red\boldRestoring replaces entire regions. Check !!rb list and !!rb bkps before confirming.\reset
