# Gardien Programme Avenir

Bloque Discord et les jeux tant que l'exo du jour du Programme Avenir n'est pas repondu.
Quand Fo corrige la reponse, l'app se met a jour et le PC se debloque tout seul (30 s max).

## Installation (une fois, 2 minutes)
1. Mets les 4 fichiers (gardien.py, install.bat, start-gardien.bat, locked_apps.json) dans un dossier, par exemple C:\\Users\\toi\\gardien
2. Double-clique sur **install.bat** : le gardien demarrera tout seul a chaque ouverture de session.
3. Pour le lancer tout de suite : double-clique sur **start-gardien.bat**.

## Comment ca marche
- Toutes les 30 s il lit l'app Programme Avenir en ligne.
- Exo du jour envoye + pas encore repondu = il ferme Discord, Steam, ETS2, etc.
- Tu reponds dans l'app, Fo corrige, le PC se debloque tout seul.
- Liste des programmes bloques : locked_apps.json (Fo peut la changer a distance).

## Securites
- Pas d'exo du jour = pas de blocage.
- Pas d'internet = pas de blocage pendant la coupure.
- Garde-fou : jamais bloque plus de 12 h d'affilee.
- Ce n'est pas une forteresse : tu pourrais le contourner. Le but, c'est que tu decides de ne pas le faire.
