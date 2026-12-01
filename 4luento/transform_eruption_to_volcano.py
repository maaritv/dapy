
import pandas as pd

def transform_eruptions_to_volcanos(eruptions):
    volcanos = eruptions[
        ["volcanoNumber", "volcanoName", "Latitude", "Longitude"]
    ].copy()

    # Muutetaan koordinaatit numeroiksi
    volcanos["Latitude"] = volcanos["Latitude"].str.replace(",", ".").astype(float)
    volcanos["Longitude"] = volcanos["Longitude"].str.replace(",", ".").astype(float)

    # Poistetaan mahdolliset samat tulivuoret
    volcanos = volcanos.drop_duplicates()

    return volcanos


eruptions = pd.read_csv("eruptions.csv", sep=";")
volcanos = transform_eruptions_to_volcanos(eruptions)

print(volcanos)
