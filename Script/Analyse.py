import pandas as pd
import unicodedata
import re

# Fonctions utilitaires

def clean_col(col):
    """Nettoie les noms de colonnes"""
    col = col.strip()
    col = col.replace('\n','')
    col = col.replace('  ',' ')
    col = unicodedata.normalize('NFKD', col).encode('ascii','ignore').decode('ascii')
    return col

def clean_number(s):
    """Transforme une chaîne en float en supprimant tous les caractères non numériques sauf le point"""
    if pd.isna(s):
        return 0.0
    s = str(s)
    s = re.sub(r'[^0-9.]', '', s)
    try:
        return float(s)
    except:
        return 0.0

def clean_region_name(s):
    """Normalise le nom d'une région pour comparer les DataFrames"""
    if pd.isna(s):
        return ""
    s = str(s)
    s = s.strip()
    s = s.replace('-', ' ')          # remplacer tirets par espaces
    s = s.lower()                    # tout en minuscules
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode('ascii')
    return s

def find_year_column(df, year):
    """Cherche automatiquement la colonne correspondant à l'année"""
    year_str = str(year)
    for col in df.columns:
        if year_str in col:
            return col
    return None

# Charger les données
df_data = pd.read_excel("/Data/Dataset.xlsx", sheet_name="Data")
df_pop = pd.read_excel("/Data/Dataset.xlsx", sheet_name="Population")

# Nettoyer les noms de colonnes
df_data.columns = [clean_col(c) for c in df_data.columns]
df_pop.columns = [clean_col(c) for c in df_pop.columns]

# Normaliser les noms de régions
col_region = "Region"
df_data[col_region] = df_data[col_region].apply(clean_region_name)
df_pop[col_region] = df_pop[col_region].apply(clean_region_name)

# Colonnes utiles
col_annee = "Annees"
col_mois = "Mois"
col_cas = "Palu_Cas du paludisme confirmes (PV+PF+Mixtes)"  # adapter si nécessaire

# Liste des régions et mois
regions = df_data[col_region].unique()
mois_list = df_data[col_mois].unique()

resultats = []

# Boucle principale
for region in regions:
    df_region = df_data[df_data[col_region]==region]
    
    for mois_name in mois_list:
        df_mois = df_region[df_region[col_mois]==mois_name]
        
        # Moyenne et écart type sur les 5 années
        df_mois_cas = df_mois[col_cas].apply(clean_number)
        moyenne = df_mois_cas.mean()
        ecart_type = df_mois_cas.std()
        seuil_alerte = moyenne + ecart_type
        seuil_epi = moyenne + 2*ecart_type
        
        for idx, row in df_mois.iterrows():
            annee = row[col_annee]
            
            # Recherche dynamique colonne population
            pop_col_name = find_year_column(df_pop, annee)
            if pop_col_name is None:
                print(f"Colonne population non trouvée pour l'année {annee}")
                pop = 0
            else:
                df_region_pop = df_pop[df_pop[col_region] == region]
                if df_region_pop.empty:
                    print(f"Région non trouvée dans Population : {region}")
                    pop = 0
                else:
                    pop = df_region_pop[pop_col_name].values[0]
                    pop = clean_number(pop)
            
            # Cas confirmés
            cas = clean_number(row[col_cas])
            
            # Calcul incidence par 1000 habitants
            incidence = cas / pop * 1000 if pop != 0 else 0
            
            # Ajouter au résultat
            resultats.append([
                region,
                mois_name,
                annee,
                cas,
                pop,
                incidence,
                moyenne,
                ecart_type,
                seuil_alerte,
                seuil_epi
            ])

# DataFrame final et export
df_result = pd.DataFrame(resultats, columns=[
    "Region",
    "Mois",
    "Annee",
    "Cas confirmes",
    "Population",
    "Incidence/1000",
    "Moyenne mensuelle",
    "Ecart-type",
    "Seuil alerte",
    "Seuil epidemiologique"
])

df_result.to_excel("analyse_paludisme_incidence_final.xlsx", index=False)
print("Fichier Excel généré : analyse_paludisme_incidence_final.xlsx")
