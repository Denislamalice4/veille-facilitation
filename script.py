
import pandas as pd

# Simulated data representing results from an academic search
results = [
    {
        "title": "L’innovation pédagogique en milieu universitaire",
        "author": "Durand, J.",
        "year": 2023,
        "journal": "Revue française de pédagogie",
        "volume": "202",
        "issue": "3",
        "pages": "45–62",
        "doi": "10.1234/rfp.v202i3.5678",
        "url": "https://doi.org/10.1234/rfp.v202i3.5678"
    },
    {
        "title": "L’intelligence artificielle dans l’éducation",
        "author": "Martin, L. & Petit, A.",
        "year": 2022,
        "journal": "Éducation & numérique",
        "volume": "15",
        "issue": "2",
        "pages": "12–29",
        "doi": "10.5678/en.v15i2.1234",
        "url": "https://doi.org/10.5678/en.v15i2.1234"
    }
]

# Convert to APA-style references
def format_apa(entry):
    return f"{entry['author']} ({entry['year']}). {entry['title']}. {entry['journal']}, {entry['volume']}({entry['issue']}), {entry['pages']}. https://doi.org/{entry['doi'].split('/')[-1]}"

# Create DataFrame
df = pd.DataFrame(results)
df['APA_Reference'] = df.apply(format_apa, axis=1)

# Export to Excel
output_file = "veille_academique.xlsx"
df.to_excel(output_file, index=False)

print(f"Fichier généré : {output_file}")
