import pandas as pd


def load_csv_files():
    products = pd.read_csv("tuotteet.csv")
    departments = pd.read_csv("osastot.csv")
    manufacturers = pd.read_csv(
        "valmistajat.csv",
        dtype={"valmistajan_puhelin": "string"},
    )
    return products, departments, manufacturers


def join_required_departments(products, departments):
    result = products.merge(
        departments,
        left_on="osasto_id",
        right_on="osasto_id",
        how="left",
        validate="many_to_one",
        indicator=True,
    )

    print(result)
    missing_department = result["_merge"].eq("left_only")
    if missing_department.any():
        product_ids = result.loc[missing_department, "tuote_id"].tolist()
        raise ValueError(f"Missing department for products {product_ids}")

    result = result.drop(columns="_merge")
    return result


def join_optional_manufacturers(products, manufacturers):
    result = products.merge(
        manufacturers,
        on="valmistaja_id",
        how="left",
        validate="many_to_one",
        indicator=True,
    )

    print(result)
    result = result.drop(columns="_merge")
    return result


#TRANSFORMOIDAAN ALKUPERÄISTÄ DATAA JAKAMALLA PUHELINNUMERO 
#KAHTEEN KENTTÄÄN.
def split_country_code_and_format_phone(products):
    # The source data separates the country code and number with a space.
    phone_parts = products["valmistajan_puhelin"].str.extract(
        r"^(?P<country_code>\+\d{1,3})\s+(?P<number>\d[\d ]*)$"
    )

    print(products)
    print(phone_parts)

    transformed_products = products.assign(
        valmistajan_maakoodi=phone_parts["country_code"],
        valmistajan_puhelin="0" + phone_parts["number"].str.strip(),
    )
    return transformed_products

def add_department_name(products):
    # The source data separates the country code and number with a space.
    dep_names = products["osaston_nimi"]

    print(dep_names)
    return products.assign(OSASTO=dep_names)


def save_enriched_products(products):
    products.to_csv("taydennetyt_tuotteet.csv", index=False)

def format_product_for_transfer(products):
    products = products[[
    "tuotteen_nimi",
    "hinta",
    "osastonhoitajan_nimi",
    "valmistajan_nimi",
    "valmistajan_maakoodi",
    "valmistajan_puhelin",
    "OSASTO"
]]
    return products


products, departments, manufacturers = load_csv_files()
products = join_required_departments(products, departments)
products = join_optional_manufacturers(products, manufacturers)
products = split_country_code_and_format_phone(products)
products=add_department_name(products)
products = format_product_for_transfer(products)
save_enriched_products(products)

