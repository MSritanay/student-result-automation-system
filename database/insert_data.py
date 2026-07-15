# from database.db_connection import engine
from db_connection import engine


# -----------------------------------
# INSERT DATAFRAME INTO DATABASE
# -----------------------------------

def insert_dataframe(dataframe, table_name):

    try:

        # Insert data into PostgreSQL table
        dataframe.to_sql(

            table_name,

            engine,

            if_exists="append",

            index=False

        )

        print(f"Data inserted into {table_name} successfully!")

    except Exception as e:

        print("Database insertion error")

        print(e)