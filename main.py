import os
from supabase import create_client


def main():
    url = os.environ["SUPABASE_URL"]
    key = os.environ["SUPABASE_KEY"]

    supabase = create_client(url, key)

    respuesta = (
        supabase
        .table("COTIZACIONES")
        .select("id", count="exact")
        .limit(1)
        .execute()
    )

    print("Conexión con Supabase correcta")
    print("Cotizaciones registradas:", respuesta.count)


if __name__ == "__main__":
    main()
