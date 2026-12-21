from pathlib import Path
import pyodbc

class PropertyUtil:

    @staticmethod
    def get_properties():

        file_path = (
            Path(__file__).resolve().parent.parent
            / "config"
            / "db.properties"
        )

        properties = {}

        with open(file_path, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                if "=" in line:

                    key, value = line.split("=", 1)

                    properties[key.strip()] = value.strip()

        return properties

    @staticmethod
    def get_connection_string():

        properties = PropertyUtil.get_properties()

        password = properties["password"].replace("}", "}}")

        connection_string = (
            f"DRIVER={{{properties['driver']}}};"
            f"SERVER={properties['hostname']},"
            f"{properties['port']};"
            f"DATABASE={properties['database']};"
            f"UID={properties['username']};"
            f"PWD={{{password}}};"
            f"Encrypt={properties['encrypt']};"
            f"TrustServerCertificate="
            f"{properties['trust_server_certificate']};"
        )

        return connection_string