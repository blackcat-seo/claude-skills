# claude-skills

[English](README.md)

Des skills SEO pour [Claude Code](https://code.claude.com/docs/en/overview), regroupés en marketplace de plugins. Chacun embarque ses données et ses scripts : pas de clé d'API, pas de compte, rien n'est envoyé ailleurs que vers les pages que vous lui demandez de lire.

| Plugin | Skills | Ce qu'il fait | Source |
|---|---|---|---|
| `seo-humanizer` | `humanize`, `humanize-fr` | Repère ce qui fait sonner un texte comme écrit par une machine (FR et EN), le note, le réécrit et vérifie que la réécriture garde le titre, les intertitres, les liens et les mots-clés. | [seo-humanizer](https://github.com/blackcat-seo/seo-humanizer) |
| `leak-audit` | `leak-audit` | Audite un site ou une page à la lumière de la fuite Google Content Warehouse de 2024 : 25 contrôles, 71 attributs vérifiés, la ligne de doc derrière chacun, et les mythes qu'elle ne confirme pas. | [leak-atlas](https://github.com/blackcat-seo/leak-atlas) |
| `seo-brief` | `seo-brief` | Rédige des briefs d'action SEO au format ouvert seo-md (une correction par fichier, avec preuves, valeurs exactes, étapes dans le CMS, contrôles d'acceptation et retour arrière) et les valide. | [seo-md-spec](https://github.com/prediict/seo-md-spec) |

## Installer

Dans Claude Code :

```
/plugin marketplace add blackcat-seo/claude-skills
/plugin install seo-humanizer@blackcat-seo
/plugin install leak-audit@blackcat-seo
/plugin install seo-brief@blackcat-seo
```

Ou depuis un terminal :

```bash
claude plugin marketplace add blackcat-seo/claude-skills
claude plugin install leak-audit@blackcat-seo
```

Pour mettre à jour : `/plugin marketplace update blackcat-seo`.

## Utiliser

Demandez en langage courant et Claude choisit le skill, ou appelez-le par son nom :

```
/leak-audit:leak-audit audite https://www.exemple.com/services/ avec la checklist du leak
/seo-brief:seo-brief rédige un brief pour corriger le titre de https://www.exemple.com/contact/
/seo-humanizer:humanize-fr réécris ce texte sans casser le SEO : ...
```

Les scripts tournent avec Python 3.8 ou plus récent, bibliothèque standard seulement.

## Ce que les skills refusent de faire

Trois règles valent pour tout le lot, parce que ce sont les erreurs qui coûtent du trafic aux clients :

- Pas de redirection, de noindex ni de suppression de page sans les données Search Console de cette URL précise et un 404 ou 410 vérifié. Un nom qui se ressemble n'est jamais une raison.
- Aucun chiffre, aucune date ni aucune source qui ne vienne de la page, des données de l'utilisateur ou d'un document lié.
- La fuite montre que des champs existent. Aucun de ces skills ne prétend savoir combien un champ pèse.

## Organisation

```
.claude-plugin/marketplace.json
plugins/<plugin>/.claude-plugin/plugin.json
plugins/<plugin>/skills/<skill>/SKILL.md
plugins/<plugin>/skills/<skill>/scripts/      outils embarqués
plugins/<plugin>/skills/<skill>/references/   données lues par le skill
tests/                                        tests lancés par la CI
```

Vérifier une modification en local :

```bash
claude plugin validate .
python3 -m unittest discover -s tests
```

## Contribuer

Les issues et les pull requests sont bienvenues, surtout les faux positifs du humanizer et les attributs du leak qui mériteraient un contrôle. Les corrections de données se font à la source, dans [leak-atlas](https://github.com/blackcat-seo/leak-atlas) ou [seo-humanizer](https://github.com/blackcat-seo/seo-humanizer), et sont recopiées ici à chaque version.

## Licence

Code et skills : [MIT](LICENSE). Les données de l'atlas dans `leak-audit` et la spécification seo-md dans `seo-brief` sont sous CC BY 4.0, depuis leurs dépôts d'origine.

Par [BlackCat SEO](https://blackcatseo.ca/), Montréal.
