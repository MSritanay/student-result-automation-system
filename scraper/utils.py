import os


def save_to_csv(dataframe, filename):

    dataframe.to_csv(
        filename,
        mode="a",
        header=not os.path.exists(filename),
        index=False
    )

    print(f"\nData saved to {filename} successfully!")