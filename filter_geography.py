import json

def filter_geography(input_file, output_file, filter_type, filter_value):
    """
    Filter geographic data from JSON by filter_type and filter_value.
    filter_type: "province", "district", "subdistrict", "postalCode"
    filter_value: str for names or int for postalCode
    """
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        if filter_type == "province":
            filtered = [
                entry for entry in data
                if entry.get("provinceNameEn") == filter_value or entry.get("provinceNameTh") == filter_value
            ]
        elif filter_type == "district":
            filtered = [
                entry for entry in data
                if entry.get("districtNameEn") == filter_value or entry.get("districtNameTh") == filter_value
            ]
        elif filter_type == "subdistrict":
            filtered = [
                entry for entry in data
                if entry.get("subdistrictNameEn") == filter_value or entry.get("subdistrictNameTh") == filter_value
            ]
        elif filter_type == "postalCode":
            filtered = [
                entry for entry in data
                if entry.get("postalCode") == filter_value
            ]
        else:
            print(f"Error: Unknown filter_type '{filter_type}'. Use province, district, subdistrict, or postalCode.")
            return

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(filtered, f, ensure_ascii=False, separators=(',', ':'))

        print(f"Filtered data saved to '{output_file}' ({len(filtered)} entries).")

    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
    except json.JSONDecodeError:
        print(f"Error: File '{input_file}' is not valid JSON.")

if __name__ == "__main__":
    # Example usage:
    # Filter province (default Bangkok)
    filter_geography("geography.json", "examples/bangkok.json", "province", "Bangkok")

    # Filter district
    filter_geography("geography.json", "examples/phra_nakhon.json", "district", "Phra Nakhon")

    # Filter subdistrict
    filter_geography("geography.json", "examples/phra_borom_maha_ratchawang.json", "subdistrict", "Phra Borom Maha Ratchawang")

    # Filter postal code
    filter_geography("geography.json", "examples/postal_10200.json", "postalCode", 10200)
