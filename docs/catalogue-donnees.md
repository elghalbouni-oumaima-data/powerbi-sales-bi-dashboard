# Catalogue des données

Document d’exploration des tables Product_data et Reseller_data dans Power Query. Les noms des tables et colonnes sont conservés comme dans le modèle Power BI.

## Product_data

| Élément | Description |
|---|---|
| Rôle | Décrire les produits du catalogue. |
| Granularité | Une ligne représente une fiche produit. |
| Lignes de données | 397 |
| Colonnes | 9 |
| Identifiant | ProductKey, entier et unique. |

| Colonne | Type | Signification |
|---|---|---|
| ProductKey | Nombre entier | Identifiant de la fiche produit. |
| SKU | Texte | Référence commerciale d’un article précis. |
| Product | Texte | Nom de l’article dans le catalogue. |
| Standard Cost | Nombre décimal | Coût standard d’une unité du produit. |
| Color | Texte | Couleur du produit. Le code NA indique qu’aucune couleur précise n’est donnée. |
| List Price | Nombre décimal | Prix catalogue d’une unité du produit. |
| Model | Texte | Modèle auquel appartient l’article. |
| Subcategory | Texte | Sous-catégorie du produit. |
| Category | Texte | Catégorie générale du produit. |

### Résultats des contrôles

- Profilage : 100 % de valeurs valides, 0 % d’erreurs et 0 % de cellules vides.
- ProductKey : 397 valeurs distinctes, chacune présente une fois.
- Category : 4 valeurs distinctes. Subcategory : 37 valeurs distinctes.
- Color : 56 valeurs NA sur 397 produits, environ 14 %. Le code a été conservé.
- Minimum observé de Standard Cost : 0,8565. Minimum observé de List Price : 2,29. Aucun nombre négatif observé dans ces deux colonnes.
- Le contrôle des doublons sur les neuf colonnes n’a trouvé aucune ligne entièrement dupliquée.
- Hiérarchie produit dans Power BI : Category → Subcategory → Product.

## Reseller_data

| Élément | Description |
|---|---|
| Rôle | Décrire les revendeurs, leur activité et leur localisation. |
| Granularité | Une ligne représente une fiche de revendeur, avec une ligne spéciale Not Applicable. |
| Lignes de données | 702 |
| Colonnes | 8 |
| Identifiant | ResellerKey, entier et unique. |

| Colonne | Type | Signification |
|---|---|---|
| ResellerKey | Nombre entier | Identifiant de la fiche revendeur. |
| Reseller ID | Texte | Référence commerciale attribuée au revendeur. |
| Business Type | Texte | Type d’activité commerciale. |
| Reseller | Texte | Nom du revendeur. |
| City | Texte | Ville du revendeur. |
| State-Province | Texte | État ou province du revendeur. |
| Country-Region | Texte | Pays ou région du revendeur. |
| Postal Code | Texte | Code postal de l’adresse du revendeur. |

### Résultats des contrôles

- Profilage : 100 % de valeurs valides, 0 % d’erreurs et 0 % de cellules vides.
- ResellerKey : 702 valeurs distinctes, chacune présente une fois.
- Business Type comprend Value Added Reseller, Warehouse, Specialty Bike Shop et le libellé Not Applicable.
- Une ligne porte la clé -1 et le libellé Not Applicable. Elle représente les ventes sans revendeur applicable et a été conservée.
- Le contrôle des doublons sur les huit colonnes n’a trouvé aucune ligne entièrement dupliquée.

## Relations avec les ventes

| Dimension | Clé de dimension | Clé dans fact_sales | Relation |
|---|---|---|---|
| dim_Product | ProductKey | ProductKey | Un produit vers plusieurs lignes de vente (1 à plusieurs). |
| dim_Reseller | ResellerKey | ResellerKey | Un revendeur vers plusieurs lignes de vente (1 à plusieurs). |

Les contrôles Left Anti avec fact_sales comme première table n’ont retourné aucune ligne. Les clés produit et revendeur utilisées dans les ventes ont donc une correspondance dans les dimensions examinées.

Les contrôles de quantités, prix facturés, coûts, montants et chronologie des dates sont à effectuer dans fact_sales et dim_date. Ils ne sont pas déduits des deux dimensions décrites ici. La date de commande est la relation active retenue dans le modèle. Les relations d’échéance et d’expédition servent aux analyses propres à ces dates.
