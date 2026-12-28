\gold\boldBACKUPS DE CHUNKS\reset

Un backup de chunks guarda solo chunks elegidos: terreno, POI y entidades de Overworld, Nether y End. Cada chunk mide 16 × 16 bloques.

—————————————————————————————————
\aqua\boldSELECCIONAR Y CREAR\reset
—————————————————————————————————

\yellow!!cb add\reset
Añade el chunk donde estás parado.

\yellow!!cb pos1\reset y \yellow!!cb pos2\reset
Marca un rectángulo en la dimensión actual y añade todos los chunks que lo cruzan. El máximo total permitido por selección es de \yellow65,536 chunks\reset (256×256, aprox. 4,096 × 4,096 bloques).

\yellow!!cb list\reset
Muestra tu selección numerada por dimensión.

\yellow!!cb remove\reset, \yellow!!cb del <número>\reset y \yellow!!cb clear\reset
Quita el chunk actual, una entrada concreta o toda tu selección.

\yellow!!cb mk-bkp <nombre>\reset
Crea <nombre>.zip con la selección. El servidor guarda el mundo antes de comprimirlo; solo se crea uno a la vez.

\yellow!!cb bkps\reset
Muestra backups de chunks con fecha, autor y chunks incluidos.

\yellow!!cb update <nombre>\reset
Actualiza los mismos chunks que ya contenía ese backup. El creador puede actualizar el suyo; administración puede actualizar cualquiera.

—————————————————————————————————
\red\boldRESTAURAR Y BORRAR\reset
—————————————————————————————————

\yellow!!cb load-bkp <nombre>\reset y \yellow!!cb confirm\reset
Preparan y confirman restaurar un backup de chunks (o un rollback). El servidor avisa, espera 5 segundos, se reinicia, guarda un rollback automático de los chunks actuales y fusiona los archivos con seguridad.

\yellow!!cb del-bkp <nombre>\reset
Borra un backup. El creador puede borrar el suyo; administración puede borrar otros y rollbacks.

\yellow!!cb load-md\reset
Lista backups generales disponibles.

\yellow!!cb load-md <nombre>\reset y \yellow!!cb confirm-md\reset
Preparan y confirman importar solo los chunks de tu selección desde un backup general.

—————————————————————————————————
\aqua\boldROLLBACKS Y PERMISOS\reset
—————————————————————————————————

Cualquier jugador puede seleccionar chunks, crear backups propios, cargar backups de chunks (\yellow!!cb load-bkp\reset + \yellow!!cb confirm\reset) y actualizar o borrar únicamente los backups que creó.

Cada vez que se carga un backup de chunks, el sistema guarda automáticamente un \yellowrollback\reset previo con el estado actual de esos mismos chunks (\yellow<jugador>-<fecha>.zip\reset) en la carpeta de rollbacks, por si hace falta revertir un error.

En \yellowSMP\reset, importar chunks desde backups generales (\yellow!!cb load-md\reset y \yellow!!cb confirm-md\reset), gestionar backups ajenos y administrar rollbacks está reservado a administración:

\yellow!!cb rollbacks\reset
Lista los rollbacks automáticos disponibles para cargarlos con \yellow!!cb load-bkp <nombre>\reset o eliminarlos con \yellow!!cb del-bkp <nombre>\reset.

En \yellowMMP, CMP y PMP\reset cualquier jugador puede también importar chunks desde backups generales si existen. Borrar o actualizar un backup ajeno sigue reservado a su creador o a administración.

\red\boldRestaurar reemplaza los chunks incluidos en el backup. Revisa !!cb list y !!cb bkps antes de confirmar.\reset