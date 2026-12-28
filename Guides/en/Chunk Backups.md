\gold\boldCHUNK BACKUPS\reset

A chunk backup saves only chosen chunks: terrain, POI and entities from Overworld, Nether and End. Each chunk measures 16 × 16 blocks.

—————————————————————————————————
\aqua\boldSELECT AND CREATE\reset
—————————————————————————————————

\yellow!!cb add\reset
Adds the chunk where you are standing.

\yellow!!cb pos1\reset and \yellow!!cb pos2\reset
Mark a rectangle in the current dimension and add all chunks it crosses. Selections are capped at \yellow65,536 chunks\reset (256×256, approx. 4,096 × 4,096 blocks).

\yellow!!cb list\reset
Shows your numbered selection by dimension.

\yellow!!cb remove\reset, \yellow!!cb del <number>\reset and \yellow!!cb clear\reset
Remove the current chunk, a specific entry or your entire selection.

\yellow!!cb mk-bkp <name>\reset
Creates <name>.zip with the selection. The server saves the world before compressing it; only one is created at a time.

\yellow!!cb bkps\reset
Shows chunk backups with date, author and included chunks.

\yellow!!cb update <name>\reset
Updates the same chunks that backup already contained. The creator can update their own; administration can update any.

—————————————————————————————————
\red\boldRESTORE AND DELETE\reset
—————————————————————————————————

\yellow!!cb load-bkp <name>\reset and \yellow!!cb confirm\reset
Prepare and confirm restoring a chunk backup (or a rollback). The server warns, waits 5 seconds, restarts, saves an automatic rollback of the current chunks and merges the files safely.

\yellow!!cb del-bkp <name>\reset
Deletes a backup. The creator can delete their own; administration can delete others and rollbacks.

\yellow!!cb load-md\reset
Lists available general backups.

\yellow!!cb load-md <name>\reset and \yellow!!cb confirm-md\reset
Prepare and confirm importing only the chunks of your selection from a general backup.

—————————————————————————————————
\aqua\boldROLLBACKS AND PERMISSIONS\reset
—————————————————————————————————

Any player can select chunks, create their own backups, load chunk backups (\yellow!!cb load-bkp\reset + \yellow!!cb confirm\reset) and update or delete only the ones they created.

Whenever a chunk backup is loaded, the system automatically saves a pre-load \yellowrollback\reset of those same chunks (\yellow<player>-<timestamp>.zip\reset) in the rollbacks folder in case a mistake needs to be reverted.

In \yellowSMP\reset, importing chunks from general backups (\yellow!!cb load-md\reset and \yellow!!cb confirm-md\reset), managing others' backups and managing rollbacks are reserved to administration:

\yellow!!cb rollbacks\reset
Lists available automatic rollbacks so admins can load them with \yellow!!cb load-bkp <name>\reset or delete them with \yellow!!cb del-bkp <name>\reset.

In \yellowMMP, CMP and PMP\reset any player can also import chunks from general backups if available. Deleting or updating someone else's backup remains reserved to its creator or administration.

\red\boldRestoring replaces the chunks included in the backup. Check !!cb list and !!cb bkps before confirming.\reset