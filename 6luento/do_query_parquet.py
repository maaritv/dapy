import pyarrow.parquet as pq
import pyarrow.compute as pc
import pyarrow as pa
import os
import time
import duckdb

### Asenna viimeisin version DuckDB -paketista?
#pip3 install --upgrade duckdb

def filter_dataset_duck(file_name, name="", min_amount=0):
    
    # Yhdistä DuckDB
    con = duckdb.connect()

# Lue Parquet/ORC ja tee SQL-suodatus.
# Huom: älä anna käyttäjän syöttää tiedostonimeä. Tämä EI OLE 
# SQL-injektioturvallinen tapa lisätä tiedoston nimi kyselyyn! 
    query = f"""
    SELECT *
    FROM '{file_name}'
    WHERE NAME=?
    AND CAST(amount AS BIGINT) > ? ORDER BY CAST(amount as BIGINT) ASC
    """

    results = con.execute(query, [name, min_amount]).fetchall()
    return results


def print_results(results=[]):
    for row in results:
            print(row)

def main():
    results=[]
    file_path = "output.parquet"
    myName="Bob Brown"
    myAmount=500
    """
    Lukee Parquet-tiedoston ja suodattaa rivit, joiden etunimi on first_name
    ja amount on suurempi kuin min_amount.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Tiedostoa ei löydy: {file_path}")
    
    start_time = time.time()  # Suorituskykymittaus alkaa
    results = filter_dataset_duck(file_path, myName, myAmount)
    elapsed_time = (time.time() - start_time) * 1000  # ms
    print(f"Löydettiin {len(results)} riviä Parquet-tiedostosta, joissa etunimi {myName} ja amount > {myAmount}: Kesto: {elapsed_time}\n")
    print_results(results)

    #Selvitä skeema, jos sitä ei ole tiedossa:
    print(pq.read_schema(file_path))

    #Poimitaan rivejä. 
    number_of_rows=len(results)
    print(f"Rivejä yhteensä {number_of_rows}")

    biggest_amount_row=results[number_of_rows-1]

    #kenttien indeksit rivillä vakionimillä kutsuttuna
    ID=0
    NAME=1
    MONEY_AMOUNT=2

    biggest_sum=biggest_amount_row[MONEY_AMOUNT]
    print(f"Suurin summa on {biggest_amount_row[2]}")


if __name__ == "__main__":
    main()
