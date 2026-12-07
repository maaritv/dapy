import pyarrow.parquet as pq
import pyarrow.compute as pc
import pyarrow as pa
import os
import time
import duckdb

### Asenna viimeisin version DuckDB -paketista?
#pip3 install --upgrade duckdb

def filter_dataset_duck(file_name, name="", value=0):
    
    # Yhdistä DuckDB
    con = duckdb.connect()

# Lue Parquet/ORC ja tee SQL-suodatus.

    query = f"""
    SELECT *
    FROM '{file_name}'
    WHERE NAME=?
    AND CAST(amount AS BIGINT) > ?
    ORDER BY CAST(amount as BIGINT) ASC
    """

    #Huom. älä yhdistä where-ehdon parametreja suoraan kyselyyn, vaan anna ne 
    #kyselyn parametreina, jotta vältytään SQL-injektiolta.
    results = con.execute(query, [name, value]).fetchall()
    return results


def print_results(results=[]):
    for row in results:
            print(row)

def validate_name(my_name):
    if not isinstance(my_name, str):
        return False

    name = my_name.strip()
    for char in name:
        if (char.isalpha()==False and char!=" " and char!="-"):
            raise ValueError("Nimessä ei saa olla erikoismerkkejä")    

    
def validate_amount(value, minimum, maximum):
    if type(value) is int:
        number = value
    elif isinstance(value, str):
        try:
            number = int(value)
        except ValueError:
            raise ValueError("Anna kokonaisluku") from None
    else:
        raise ValueError("Anna kokonaisluku")

    if not minimum <= number <= maximum:
        raise ValueError(f"Anna luku väliltä {minimum}–{maximum}")

    return number


def main():
    results=[]
    file_path = "output.parquet"
    min_amount=0
    max_amount=1000

    #testaa: Bob Brown ja 500

    my_name=input("Anna asiakkaan nimi")
    validate_name(my_name)
    my_amount=input(f"Anna summa, joka on väliltä {min_amount}-{max_amount}")
    validate_amount(my_amount, min_amount, max_amount)
    my_amount=int(my_amount)
    """
    Lukee Parquet-tiedoston ja suodattaa rivit, joiden etunimi on first_name
    ja amount on suurempi kuin min_amount.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Tiedostoa ei löydy: {file_path}")
    
    start_time = time.time()  # Suorituskykymittaus alkaa
    results = filter_dataset_duck(file_path, my_name, my_amount)
    elapsed_time = (time.time() - start_time) * 1000  # ms
    print(f"Löydettiin {len(results)} riviä Parquet-tiedostosta, joissa etunimi {my_name} ja amount > {my_amount}: Kesto: {elapsed_time}\n")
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
    print(f"Suurin summa on {biggest_sum}")


if __name__ == "__main__":
    main()
