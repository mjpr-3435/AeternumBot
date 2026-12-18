\gold\boldBACKUPS REGIONALES\reset

Un backup regional guarda solo regiones elegidas: terreno, POI y entidades de Overworld, Nether y End. Cada región mide 512 × 512 bloques.

—————————————————————————————————
\aqua\boldSELECCIONAR Y CREAR\reset
—————————————————————————————————

\yellow!!rb add\reset
Añade la región donde estás parado.

\yellow!!rb pos1\reset y \yellow!!rb pos2\reset
Marca un rectángulo en la dimensión actual. Se añaden todas las regiones que lo crucen; no selecciona bloques exactos. El máximo total permitido por selección es de \yellow2,500 regiones\reset (50×50, aprox. 25.6k × 25.6k bloques).

\yellow!!rb list\reset
Muestra la selección numerada por dimensión.

\yellow!!rb remove\reset, \yellow!!rb del <número>\reset y \yellow!!rb clear\reset
Quita la región actual, una entrada concreta o toda tu selección.

\yellow!!rb mk-bkp <nombre>\reset
Crea <nombre>.zip con la selección. El servidor guarda el mundo antes de comprimirlo; solo se crea uno a la vez.

\yellow!!rb bkps\reset
Muestra backups regionales con fecha, autor y regiones incluidas.

\yellow!!rb update <nombre>\reset
Actualiza las mismas regiones que ya contenía ese backup. El creador puede actualizar el suyo; administración puede actualizar cualquiera.

—————————————————————————————————
\red\boldRESTAURAR Y BORRAR\reset
—————————————————————————————————

\yellow!!rb load-bkp <nombre>\reset y \yellow!!rb confirm\reset
Preparan y confirman restaurar un backup regional (o un rollback). El servidor avisa, espera 5 segundos, se reinicia, guarda un rollback automático de las regiones actuales y carga los archivos con seguridad.

\yellow!!rb del-bkp <nombre>\reset
Borra un backup. El creador puede borrar el suyo; administración puede borrar otros y rollbacks.

\yellow!!rb load-md\reset
Lista backups generales disponibles.

\yellow!!rb load-md <nombre>\reset y \yellow!!rb confirm-md\reset
Preparan y confirman importar solo las regiones de tu selección desde un backup general.

—————————————————————————————————
\aqua\boldROLLBACKS Y PERMISOS\reset
—————————————————————————————————

Cualquier jugador puede seleccionar regiones, crear backups propios, cargar backups regionales (\yellow!!rb load-bkp\reset + \yellow!!rb confirm\reset) y actualizar o borrar únicamente los backups que creó.

Cada vez que se carga un backup regional, el sistema guarda automáticamente un \yellowrollback\reset previo con el estado actual de esas mismas regiones (\yellow<jugador>-<fecha>.zip\reset) en la carpeta de rollbacks, por si hace falta revertir un error.

En \yellowSMP\reset, importar regiones desde backups generales (\yellow!!rb load-md\reset y \yellow!!rb confirm-md\reset), gestionar backups ajenos y administrar rollbacks está reservado a administración:

\yellow!!rb rollbacks\reset
Lista los rollbacks automáticos disponibles para cargarlos con \yellow!!rb load-bkp <nombre>\reset o eliminarlos con \yellow!!rb del-bkp <nombre>\reset.

En \yellowMMP, CMP y PMP\reset cualquier jugador puede también importar regiones desde backups generales si existen. Borrar o actualizar un backup ajeno sigue reservado a su creador o a administración.

\red\boldRestaurar reemplaza regiones completas. Revisa !!rb list y !!rb bkps antes de confirmar.\reset
